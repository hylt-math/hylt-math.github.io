# 統合の機械的チェック：問題と解答の対応、★一覧、全ラベル参照の実在、節ごとの問題数、REF コメントの残り
import re
rd=lambda f:open(f,encoding='utf-8').read()
P=''.join(rd(f) for f in ['partA.tex','partB.tex','partC.tex','partD.tex'])
S=''.join(rd(f) for f in ['solA.tex','solB.tex','solC.tex','solD.tex'])
F,BK=rd('front.tex'),rd('back.tex')
probs=re.findall(r'\\begin\{probl\}\{([^}]*)\}\{([^}]*)\}',P)
sols=re.findall(r'\\begin\{soll\}\{([^}]*)\}',S)
keys=[k for _,k in probs]
print('問題',len(keys),' 解答',len(sols),' 順序一致',keys==sols)
print('問題の順',keys)
stars=[k for lv,k in probs if lv.startswith('★')]
print('★',len(stars),stars)
print('発展',[k for lv,k in probs if '発展' in lv])
m=re.search(r'次の問題である.*?\\par\}',F,re.S)
flist=re.findall(r'pr:([A-Za-z_0-9]+)',m.group(0))
print('front ★一覧',len(flist),' 集合一致',set(flist)==set(stars),' 順序一致',flist==stars)
allt=P+S+F+BK
labels=re.findall(r'\\label\{([^}]*)\}',allt)+['pr:'+k for k in keys]
dup=sorted({l for l in labels if labels.count(l)>1})
print('重複ラベル',dup)
refs=set(re.findall(r'\\(?:eq)?ref\{([^}]*)\}',allt))
print('未定義の参照',sorted(refs-set(labels)))
print('参照されないラベル（参考）',sorted(l for l in set(labels)-refs if not l.startswith('pr:'))[:200])
sec=0;cnt={}
for line in P.splitlines():
    if re.match(r'\\section\{',line): sec+=1
    p=re.search(r'\\begin\{probl\}\{([^}]*)\}',line)
    if p:
        c=cnt.setdefault(sec,[0,0]); c[0]+=1; c[1]+=p.group(1).startswith('★')
print('節ごと（問題、★）',cnt)
print('REF コメント残り',len(re.findall(r'REF-[A-D]',allt)))
print('図',len(re.findall(r'\\begin\{figure',allt)),' 表',len(re.findall(r'\\begin\{table',allt)))
