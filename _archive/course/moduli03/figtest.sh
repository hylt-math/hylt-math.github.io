#!/bin/bash
# bash figtest.sh name... : 図だけを組んで png にする（ft/p-*.png、余白を切る）
cd /home/user/w/moduli03; rm -rf ft; mkdir -p ft
{ echo '\input{pre_moduli03.tex}\begin{document}\thispagestyle{empty}\pagestyle{empty}'; for f in "$@"; do echo "\\noindent\\texttt{$f}\\par\\noindent\\fig{$f}\\par\\medskip"; done; echo '\end{document}'; } > ft/ft.tex
xelatex -interaction=nonstopmode -halt-on-error -output-directory=ft -jobname=ft ft/ft.tex > ft/log.txt 2>&1 || { grep -A6 '^!' ft/log.txt | head -30; exit 1; }
pdftoppm -r ${R:-80} -png ft/ft.pdf ft/p; python3 - <<'P'
import glob
from PIL import Image,ImageChops
fs=sorted(glob.glob('ft/p-*.png'));o=[]
for f in fs:
    m=Image.open(f).convert('RGB');b=ImageChops.difference(m,Image.new('RGB',m.size,'white')).getbbox();o.append(m.crop((40,b[1]-4,m.size[0]-40,b[3]+6)))
W=sum(m.size[0] for m in o);H=max(m.size[1] for m in o);a=Image.new('RGB',(W,H),'white');x=0
for m in o: a.paste(m,(x,0));x+=m.size[0]
a.save('ft/all.png');print(a.size)
P
