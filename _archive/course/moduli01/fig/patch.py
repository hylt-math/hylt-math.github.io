# 図を作ったあとに、ラベルの位置を直す（1 回だけ当たる置きかえ）
import os
D=os.path.dirname(os.path.abspath(__file__))
def P(f,*rs):
    p=f'{D}/{f}.tex';s=open(p).read()
    if '%patched' in s:return
    for a,b in rs:
        assert a in s,(f,a);s=s.replace(a,b)
    open(p,'w').write(s+'\n%patched\n')
P('roadmap',(r'\node[draw=black!35,rounded corners=4pt,fill=white,minimum width=2.50cm,minimum height=2.45cm] (ellmini)',r'\pgfsetxvec{\pgfpoint{.935cm}{0cm}}\node[draw=black!35,rounded corners=4pt,fill=white,minimum width=2.50cm,minimum height=2.45cm] (ellmini)'),('minimum width=2.50cm','minimum width=2.62cm'),(r'\textbf{§3} モーメント写像' if r'\textbf{§3} モーメント写像' in open(f'{D}/roadmap.tex').read() else '(archi)',r'\scriptsize\textbf{§3} モーメント写像' if r'\textbf{§3} モーメント写像' in open(f'{D}/roadmap.tex').read() else '(archi)'))
P('polys',(r'を 1 点でブローアップ',r'を 1 点で\\ブローアップ'),(r'を 3 点でブローアップ',r'を 3 点で\\ブローアップ'))
P('dh',(r'anchor=south east] at (2.11,1.41)',r'anchor=south] at (3.2,2.1)'),(r'anchor=south west] at (7.46,1.41)',r'anchor=south] at (6.4,2.1)'))
P('blow',('(0.00,3.09)','(0.00,3.3)'));P('blownode',('(0.00,3.09)','(0.00,3.3)'))
P('quad',(r'{$\pm1$ で割ると：平面}',r'{$\pm1$ で割ると\\平面}'),('で割ると：頂点の',r'で割ると\\頂点の'),('で割ると：平面を 1 点で',r'で割ると\\平面を 1 点で'),('-2.3)','-2.65)'))
P('hopf3',(r'\node[bad,kp,anchor=west] at (.12,.02){',r'\draw[bad,line width=.5pt] (.08,0)--(2.35,0);\node[bad,kp,anchor=west] at (2.35,0){'))
if '爆発' in open(f'{D}/rp2.tex').read(): P('rp2',('4 点で爆発','4 点でブローアップ'))
P('vpent',(r'at (2.15,.5){$\CP^2$ を 4 点でブローアップ}',r'at (2.1,.75){$\CP^2$ を 4 点で\\ブローアップ}'))
P('z2',('-1.9){','-2.1){'));P('spindle',('-2.25){重み','-2.5){重み'))
P('penta',('(2.00,3.4)--(2.70,3.4)','(2.00,2.6)--(2.70,2.6)'),('(5.10,3.4)--(5.80,3.4)','(5.10,2.9)--(5.80,2.9)'),('(8.20,3.4)--(8.90,3.4)','(8.20,2.9)--(8.90,2.9)'),('(11.30,3.4)--(12.00,3.4)','(11.30,2.9)--(12.00,2.9)'),('node[left]{$d_2$}','node[above]{$d_2$}'))
P('stab4',('at (4.70,0.86)','at (5.15,1.15)'),('at (8.90,0.86)','at (9.35,1.15)'))
def box(x,y,t):return rf'\node[draw=orb,rounded corners=3pt,inner sep=4pt] at ({x},{y}){{$({t})$}};'
s=''
for x0,r,k in ((0,'(1,1,1,2.5)',1),(7.6,'(1,2,2,2)',2)):
    s+=box(x0,1.3,'+,+')+box(x0+3,1.3,'-,+')+box(x0+3,-.7,'-,-')+box(x0,-.7,'+,-')
    if k==1:
        s+=rf'''\draw[levl] ({x0+.6},1.3)--({x0+2.4},1.3) node[midway,above,kp]{{最大}};\draw[levl] ({x0+.6},-.7)--({x0+2.4},-.7) node[midway,below,kp]{{最大}};\draw[levl] ({x0},.96)--({x0},-.36) node[midway,left,kp]{{最小}};\draw[levl] ({x0+3},.96)--({x0+3},-.36) node[midway,right,kp]{{最小}};'''
    else:
        for y in (1.3,-.7): s+=rf'''\draw[levl] ({x0+.6},{y+.12}) to[bend left=22] node[midway,above,kp]{{最大}} ({x0+2.4},{y+.12});\draw[levl] ({x0+.6},{y-.12}) to[bend right=22] node[midway,below,kp]{{最小}} ({x0+2.4},{y-.12});'''
    s+=rf'\node[kp] at ({x0+1.5},-1.9){{$r={r}$：円周 {k} 本}};'+'\n'
open(f'{D}/signs.tex','w').write(s)
