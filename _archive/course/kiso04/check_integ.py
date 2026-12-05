# 統合の機械的チェック：問題と解答の対応、★一覧、front が参照するラベルの実在
import re
rd=lambda f:open(f,encoding='utf-8').read()
A,B,SA,SB,F,BK=[rd(f) for f in ['partA.tex','partB.tex','solA.tex','solB.tex','front.tex','back.tex']]
probs=re.findall(r'\\begin\{probl\}\{([^}]*)\}\{([^}]*)\}',A+B)
sols=re.findall(r'\\begin\{soll\}\{([^}]*)\}',SA+SB)
keys=[k for _,k in probs]
print('問題',len(keys),' 解答',len(sols),' 順序一致',keys==sols)
stars=[k for lv,k in probs if lv.startswith('★')]
print('★',len(stars),stars)
print('発展',[k for lv,k in probs if '発展' in lv])
m=re.search(r'次の 11 問である.*?\\par\}',F,re.S)
flist=re.findall(r'pr:([A-Za-z_0-9]+)',m.group(0))
print('front ★一覧',len(flist),' 集合一致',set(flist)==set(stars),' 順序一致',flist==stars)
labels=set(re.findall(r'\\label\{([^}]*)\}',A+B+SA+SB+F+BK))|{'pr:'+k for k in keys}
refs=set(re.findall(r'\\(?:eq)?ref\{([^}]*)\}',A+B+SA+SB+F+BK))
print('未定義の参照',sorted(refs-labels))
# 節ごとの問題数
sec=0;cnt={}
for line in (A+B).splitlines():
    s=re.match(r'\\section\{',line)
    if s: sec+=1
    p=re.search(r'\\begin\{probl\}\{([^}]*)\}',line)
    if p:
        c=cnt.setdefault(sec,[0,0]); c[0]+=1; c[1]+=p.group(1).startswith('★')
print('節ごと（問題、★）',cnt)
print('REF-A 残り',(B+SB+BK).count('REF-A'))
