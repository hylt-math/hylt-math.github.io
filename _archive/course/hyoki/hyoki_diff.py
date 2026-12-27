#!/usr/bin/env python3
"""直した所を「前→後」の形にまとめて数える（git の HEAD または指定の版と比べる）。使い方: hyoki_diff.py [--all] [--rev REV] フォルダ..."""
import sys,subprocess,re,difflib,collections,glob,os
a=sys.argv[1:]; ALL='--all' in a; rev='HEAD'
if '--rev' in a: i=a.index('--rev'); rev=a[i+1]; del a[i:i+2]
a=[x for x in a if x!='--all']
tok=re.compile(r'\\[a-zA-Z]+|[a-zA-Z0-9]+|[ァ-ヶー]+|.',re.S)
cnt=collections.OrderedDict()
for d in a:
    for f in sorted(glob.glob(d+'/*.tex')):
        r=subprocess.run(['git','show',rev+':./'+f],capture_output=True)
        if r.returncode: continue
        A=r.stdout.decode().split('\n'); B=open(f,encoding='utf8').read().split('\n')
        if A==B: continue
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
            if op=='equal': continue
            x=tok.findall('\n'.join(A[i1:i2])); y=tok.findall('\n'.join(B[j1:j2]))
            for o,p1,p2,q1,q2 in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
                if o=='equal': continue
                k=(''.join(x[p1:p2]),''.join(y[q1:q2]))
                ctx=os.path.basename(d)+'/'+os.path.basename(f)+':'+str(j1+1)+' '+''.join(x[max(0,p1-8):p1])+'⟦'+k[0]+'→'+k[1]+'⟧'+''.join(x[p2:p2+10])
                cnt.setdefault(k,[]).append(ctx.replace('\n','⏎'))
for k,v in sorted(cnt.items(),key=lambda z:-len(z[1])):
    print(len(v),repr(k[0]),'→',repr(k[1]))
    for c in (v if ALL else v[:3]): print('     ',c)
