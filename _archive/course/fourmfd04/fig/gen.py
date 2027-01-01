# 4次元多様体 第4巻の図を作る。python3 gen.py
import math
import numpy as np
from numpy.polynomial import chebyshev as Ch
from fractions import Fraction as Fr
def out(n,L): open(n+'.tex','w').write('% gen.py が作る\n'+'\n'.join(L)+'\n')
def pl(pts,st): return r'\draw[%s] '%st+'--'.join('(%.3f,%.3f)'%p for p in pts)+';'
def P(m,y): return Ch.chebval(y,[0]*m+[1])
def rts(m): return sorted(math.cos((2*k+1)*math.pi/(2*m)) for k in range(m))
# --- P_m のグラフと根
def cheb(m,sx=2.6,sy=1.0,name=None):
    L=[]; ym=1.0
    hi=math.cosh(math.acosh(1.5)/m)
    ys=np.linspace(-hi,hi,181)
    L.append(r'\draw[gray!60,line width=0.4pt] (%.3f,0)--(%.3f,0);'%(-1.14*sx,1.14*sx))
    for u in (1,-1):
        c='alc' if (u==1)==(m%2==1) else 'bec'   # 奇数番が赤、偶数番が青
        L.append(r'\draw[%s,densely dashed,line width=0.5pt] (%.3f,%.3f)--(%.3f,%.3f) node[right,labs]{$u=%s$};'%(c,-1.14*sx,u*sy,1.14*sx,u*sy,('1' if u==1 else '-1')))
    L.append(pl([(y*sx,P(m,y)*sy) for y in ys],'line width=0.9pt'))
    r=rts(m)
    for i,y in enumerate(r,1):
        L.append(r'\node[gen] at (%.3f,0){};\node[labs,below=2pt,fill=white,inner sep=0.8pt] at (%.3f,0){$y_{%d}$};'%(y*sx,y*sx,i))
    for i in range(m-1):
        s=P(m,(r[i]+r[i+1])/2); c='alc' if i%2==0 else 'bec'; yc=math.cos((m-1-i)*math.pi/m)
        L.append(r'\node[circle,fill=%s,inner sep=1.3pt] at (%.3f,%.3f){};'%(c,yc*sx,(1 if s>0 else -1)*sy))
        L.append(r'\node[labs,%s,%s=1pt] at (%.3f,%.3f){$c_{%d}$};'%(c,'above' if s>0 else 'below',yc*sx,(1 if s>0 else -1)*sy,i+1))
    out(name or 'cheb%d'%m,L)
for m in (3,4,5,6): cheb(m)
# --- 実の曲線 P_m(y)=x^N
def realc(m,N,sx=1.9,sy=1.9,X=1.24):
    L=[]
    xs=np.concatenate([np.linspace(-X,X,241)])
    th=lambda u: None
    # y を枝ごとに：u=x^N。u<=1 では cos 表示、u>1 では cosh の枝だけ
    K=[]
    for k in range(m+1): pass
    # パラメータ y で描く： x=±P(y)^{1/N}（N 偶数なら P>=0 のところ）
    hi=math.cosh(math.acosh(X**N)/m)
    ys=np.linspace(-hi,hi,1601)
    for sgn in ((1,-1) if N%2==0 else (1,)):
        seg=[]
        for y in ys:
            p=P(m,y)
            if N%2==0 and p<0:
                if len(seg)>1: L.append(pl(seg[::4]+[seg[-1]],'line width=0.9pt'))
                seg=[]; continue
            x=sgn*(abs(p)**(1/N))*(1 if p>=0 else -1)
            if not seg and N%2==0 : seg.append((0,y*sy))
            seg.append((x*sx,y*sy))
        if len(seg)>1: L.append(pl(seg[::4]+[seg[-1]],'line width=0.9pt'))
    return L
def roots_at(m,u):
    c=Ch.cheb2poly([0]*m+[1]).astype(complex); c[0]-=u
    return np.roots(c[::-1])
def realcurve(m,N,name,sx=1.9,sy=1.9,X=1.2):
    # 実の根を x ごとに求めて、番号順につなぐ
    L=[]; L.append(r'\draw[gray!55,line width=0.4pt] (%.3f,%.3f)--(%.3f,%.3f);'%(0,-1.25*sy,0,1.25*sy))
    L.append(r'\node[labs,whc,above] at (0,%.3f){$x=0$};'%(1.25*sy))
    for s in (1,-1):
        x1=s*1.0
        # 0..1 の間：m 本の枝 y=cos((2k pi ± acos u)/m)
        ts=1-np.linspace(1,0,61)**2
        for k in range(m):
            pts=[]
            for t in ts:
                u=(s*t)**N; a=math.acos(max(-1,min(1,u)))
                # 枝 k：角 = (pi*k + (a if k even else pi-a))/m
                ang=(math.pi*k+(a if k%2==0 else math.pi-a))/m
                pts.append((s*t*sx,math.cos(ang)*sy))
            L.append(pl(pts,'line width=0.9pt'))
        u=(s*1.0)**N
        xs=np.linspace(1,X,25)
        if s**N>0:
            L.append(pl([(s*x*sx,math.cosh(math.acosh(x**N)/m)*sy) for x in xs],'line width=0.9pt'))
            if m%2==0: L.append(pl([(s*x*sx,-math.cosh(math.acosh(x**N)/m)*sy) for x in xs],'line width=0.9pt'))
        elif m%2==1: L.append(pl([(s*x*sx,-math.cosh(math.acosh(x**N)/m)*sy) for x in xs],'line width=0.9pt'))
        col='alc' if (s**N>0)==(m%2==1) else 'bec'
        L.append(r'\draw[%s,densely dashed,line width=0.5pt] (%.3f,%.3f)--(%.3f,%.3f) node[above,labs]{$x=%s$};'%(col,s*sx,-1.1*sy,s*sx,1.1*sy,'1' if s>0 else '-1'))
        for k in range(1,m):
            v=(-1)**k
            if v==s**N: L.append(r'\node[circle,fill=%s,inner sep=1.3pt] at (%.3f,%.3f){};'%(col,s*sx,math.cos(k*math.pi/m)*sy))
    for y in rts(m): L.append(r'\node[gen] at (0,%.3f){};'%(y*sy))
    out(name,L)
realcurve(3,6,'real36'); realcurve(4,4,'real44'); realcurve(6,6,'real66'); realcurve(5,10,'real510')
# --- 底の円板と放射線
def rays(N,name,R=1.55,lab=True,odd=True):
    L=[r'\fill[gray!8] (0,0) circle (%.3f);\draw[gray!60,line width=0.4pt] (0,0) circle (%.3f);'%(R*1.25,R*1.25)]
    for k in range(2*N):
        a=math.pi*k/N; c='alc' if (k%2==0)==odd else 'bec'; X='A' if (k%2==0)==odd else 'B'
        L.append(r'\draw[%s,line width=0.7pt] (0,0)--(%.3f,%.3f) node[circle,fill=%s,inner sep=1.4pt]{};'%(c,R*math.cos(a),R*math.sin(a),c))
        if lab: L.append(r'\node[labs,%s] at (%.3f,%.3f){$%s$};'%(c,R*1.45*math.cos(a),R*1.45*math.sin(a),X))
    L.append(r'\node[gen] at (0,0){};')
    r=0.42
    L.append(r'\draw[->,>=tikzcd to,line width=0.6pt] (%.3f,%.3f) arc[start angle=8,end angle=%d,radius=%.3f];'%(r*math.cos(0.14),r*math.sin(0.14),150,r))
    out(name,L)
rays(4,'rays4',odd=False); rays(6,'rays6'); rays(10,'rays10'); rays(6,'rays66',odd=False)
# --- 格子点：i/N+j/m<1/2
def dots(m,N,name,sx=0.52,sy=0.62,half=True,full=False):
    L=[]
    IM=N-1 if full else (N+1)//2
    jm=m-1
    L.append(r'\draw[->,>=tikzcd to,line width=0.4pt] (0,0)--(%.3f,0) node[right,labs]{$i$};'%((IM+0.7)*sx))
    L.append(r'\draw[->,>=tikzcd to,line width=0.4pt] (0,0)--(0,%.3f) node[above,labs]{$j$};'%((m if full else m/2+0.9)*sy))
    # 直線 i/N+j/m=1/2
    L.append(r'\draw[smc,line width=0.8pt] (0,%.3f)--(%.3f,0);'%(m/2*sy,N/2*sx))
    if full: L.append(r'\draw[smc,line width=0.8pt] (%.3f,%.3f)--(%.3f,%.3f);'%(N/2*sx,m*sy,N*sx,m/2*sy))
    for j in range(1,(m if full else m//2+1)):
        for i in range(1,IM+1):
            s=Fr(i,N)+Fr(j,m)
            if s<Fr(1,2) or s>Fr(3,2): st='fill=alc,draw=alc'
            elif s in (Fr(1,2),Fr(3,2)): st='fill=white,draw=black'
            else: st='fill=gray!45,draw=gray!45'
            L.append(r'\node[circle,%s,inner sep=1.5pt] at (%.3f,%.3f){};'%(st,i*sx,j*sy))
    for j in range(1,(m if full else m//2+1)): L.append(r'\node[labs,whc,left] at (0,%.3f){$%d$};'%(j*sy,j))
    tick=range(1,IM+1) if IM<=9 else [i for i in range(1,IM+1) if i%5==0 or i==1]
    for i in tick: L.append(r'\node[labs,whc,below] at (%.3f,0){$%d$};'%(i*sx,i))
    out(name,L)
dots(3,18,'dots318'); dots(5,10,'dots510'); dots(6,6,'dots66'); dots(3,12,'dots312'); dots(4,4,'dots44')
dots(7,14,'dots714'); dots(6,12,'dots612',sx=0.5)
dots(3,5,'mil35',full=True,sx=0.7,sy=0.7); dots(3,7,'mil37',full=True,sx=0.7,sy=0.7)
# --- 球面の格子
def grid(m,N,name,s=1.15,labels=True):
    L=[]
    for i in range(1,m):
        for j in range(1,N):
            x,y=(j-1)*s*1.25,-(i-1)*s
            if j<N-1: L.append(r'\draw[line width=0.7pt] (%.3f,%.3f)--(%.3f,%.3f);'%(x,y,x+1.25*s,y))
            if i<m-1: L.append(r'\draw[line width=0.7pt] (%.3f,%.3f)--(%.3f,%.3f);'%(x,y,x,y-s))
            if i<m-1 and j>1: L.append(r'\draw[line width=0.7pt,densely dashed,smc] (%.3f,%.3f)--(%.3f,%.3f);'%(x,y,x-1.25*s,y-s))
    for i in range(1,m):
        for j in range(1,N):
            x,y=(j-1)*s*1.25,-(i-1)*s
            t=(r'$S_{%d,%d}$'%(i,j)) if labels else ''
            L.append(r'\node[circle,draw,fill=white,inner sep=%s,font=\scriptsize] at (%.3f,%.3f){%s};'%('0.6pt' if labels else '2.2pt',x,y,t))
    out(name,L)
grid(3,5,'grid35'); grid(5,3,'grid53',s=0.95); grid(3,3,'grid33'); grid(4,4,'grid44',s=1.0)
# --- 2次曲線のペンシル：(±1,±1) を通る  s(x^2-1)+t(y^2-1)=0
L=[]; S=1.25; W=2.0
def clipc(a,b,st):
    # a x^2 + b y^2 = a+b
    pts=[]; res=[]
    for k in range(0,361):
        t=2*math.pi*k/360
        c=a*math.cos(t)**2+b*math.sin(t)**2; v=(a+b)/c if abs(c)>1e-9 else -1
        if v>0:
            r=math.sqrt(v); x,y=r*math.cos(t),r*math.sin(t)
            if abs(x)<=W and abs(y)<=W: pts.append((x*S,y*S)); continue
        if len(pts)>1: res.append(pl(pts,st))
        pts=[]
    if len(pts)>1: res.append(pl(pts,st))
    return res
for a,b in ((1,1),(1,2.6),(2.6,1),(1,-0.45),(-0.45,1),(1,-2.2),(-2.2,1)): L+=clipc(a,b,'gray!75,line width=0.6pt')
for c,seg in (('alc',[((-1,-W),(-1,W)),((1,-W),(1,W))]),('bec',[((-W,-1),(W,-1)),((-W,1),(W,1))]),('khgreen',[((-W,-W),(W,W)),((-W,W),(W,-W))])):
    for p,q in seg: L.append(r'\draw[%s,line width=1pt] (%.3f,%.3f)--(%.3f,%.3f);'%(c,p[0]*S,p[1]*S,q[0]*S,q[1]*S))
for x in (-1,1):
    for y in (-1,1): L.append(r'\node[gen,inner sep=1.9pt] at (%.3f,%.3f){};'%(x*S,y*S))
out('conics',L)
# --- 地図：横 chi_h=1+p_g、縦 K^2
sx,sy=0.95,0.2
L=[r'\draw[->,>=tikzcd to,line width=0.5pt] (0,0)--(%.3f,0) node[right,labs]{$1+p_g$};'%(8.7*sx), r'\draw[->,>=tikzcd to,line width=0.5pt] (0,0)--(0,%.3f) node[above,labs]{$K^2$};'%(27*sy)]
for i in range(1,9): L.append(r'\draw[gray!60,line width=0.3pt] (%.3f,-0.05)--(%.3f,0.05);\node[labs,whc,below] at (%.3f,-0.05){$%d$};'%(i*sx,i*sx,i*sx,i))
for k in range(5,26,5): L.append(r'\draw[gray!60,line width=0.3pt] (-0.05,%.3f)--(0.05,%.3f);\node[labs,whc,left] at (-0.05,%.3f){$%d$};'%(k*sy,k*sy,k*sy,k))
L.append(r'\draw[gray!70,densely dashed,line width=0.6pt] (0,0)--(%.3f,%.3f) node[above,labs]{$K^2=9(1+p_g)$};'%(2.9*sx,26.1*sy))
L.append(r'\draw[gray!70,densely dashed,line width=0.6pt] (%.3f,0)--(%.3f,%.3f) node[right,labs]{$K^2=2(1+p_g)-6$};'%(3*sx,8.3*sx,10.6*sy))
pts=[(1,9,r'\CP^2','right','bec'),(1,8,r'\SxS','below right','bec'),(2,0,r'\mathrm{K3}','above','black'),(3,0,r'E(3)','below=8pt','black'),(4,0,r'E(4)','below=8pt','black'),(5,0,r'E(5)','below=8pt','black'),(3,1,r'Y','above','alc'),(5,5,r'S_5','above','alc'),(4,2,r'D_8','above','alc'),(7,8,r'D_{10},\ X(5,20)','above left','alc')]
for a,b,t,pos,c in pts: L.append(r'\node[circle,fill=%s,inner sep=1.5pt] at (%.3f,%.3f){};\node[labs,%s,%s] at (%.3f,%.3f){$%s$};'%(c,a*sx,b*sy,c,pos,a*sx,b*sy,t))
out('geog',L)
