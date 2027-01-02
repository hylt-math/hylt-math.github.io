from common4 import *
def deform():
    f=Flat(1.)
    # 左：直線を点のまわりに回す
    f.raw(r'\begin{scope}[shift={(-5.2,0)}]\clip (-2.3,-1.9) rectangle (2.3,1.9);')
    p=np.array([.45,.2]);d0=np.array([1,.25]);d0/=np.linalg.norm(d0);nn=np.array([-d0[1],d0[0]])
    d1=d0+.28*nn;f.path([p-4*d1,p+4*d1],'draw=orb!60,line width=.9pt')
    f.path([p-4*d0,p+4*d0],'draw=orb,line width=1.4pt')
    for t in np.linspace(-2.4,1.8,11):
        if abs(t)>.15: q=p+t*d0;f.raw(r'\draw[draw=lev,line width=.8pt,-{Stealth[length=1.5mm,width=1.2mm]}] (%.3f,%.3f)--+(%.3f,%.3f);'%(*q,*(.27*t*nn)))
    f.raw(r'\end{scope}');f.dot((-5.2+p[0],p[1]),'circle,fill=bad,inner sep=1.8pt');kp(f,-5.2,-2.35,r'直線：切断の零点は 1 個')
    # 右：2 次曲線
    f.raw(r'\begin{scope}[shift={(.6,0)}]');t=np.linspace(0,2*np.pi,240);A,B=2.25,1.2
    C=lambda t:np.array([A*np.cos(t),B*np.sin(t)])
    s=lambda t:.36*np.cos(2*t+.5)
    N=lambda t:np.array([np.cos(t)/A,np.sin(t)/B])/np.hypot(np.cos(t)/A,np.sin(t)/B)
    f.path(np.array([C(a)+s(a)*N(a) for a in t]),'draw=orb!60,line width=.9pt');f.path(np.array([C(a) for a in t]),'draw=orb,line width=1.4pt')
    for a in np.linspace(0,2*np.pi,37)[:-1]:
        if abs(s(a))>.06: f.raw(r'\draw[draw=lev,line width=.8pt,-{Stealth[length=1.4mm,width=1.1mm]}] (%.3f,%.3f)--+(%.3f,%.3f);'%(*C(a),*(s(a)*N(a))))
    for k in range(4): a=(np.pi/2+k*np.pi-.5)/2;f.dot(C(a),'circle,fill=bad,inner sep=1.8pt')
    f.raw(r'\end{scope}');kp(f,.6,-2.35,r'2 次曲線：法方向の切断の零点は 4 個')
    # 零点の置き場所
    F=lambda z:(z-.55)*(z-.5*np.exp(1.9j))*(z-.6*np.exp(-2.2j))*(z-2.2*np.exp(.9j))/(1+abs(z)**2)**2
    sphase('defz',F,f,6.1,.05,R=1.5,el=62,az=20);kp(f,6.1,-2.35,r'$\cO(4)$ の切断。4 つの零点で\\定数倍を除いて決まる','anchor=north,yshift=7pt');f.save('deform')
def bars():
    f=Flat(1.);f.raw(r'\pgfsetyvec{\pgfpoint{0cm}{.62cm}}');
    for k in range(-5,5):
        x=1.15*k;a=max(0,k+1);b=max(0,-k-1)
        for i in range(a): f.raw(r'\filldraw[fill=quo!35,draw=quo] (%.2f,%.2f) rectangle +(.72,.8);'%(x-.36,i+.12))
        for i in range(b): f.raw(r'\filldraw[fill=bad!25,draw=bad] (%.2f,%.2f) rectangle +(.72,.8);'%(x-.36,-i-.92))
        f.raw(r'\node[font=\small] at (%.2f,-5.05){$%d$};'%(x,k))
        if k==-1: f.raw(r'\node[kp] at (%.2f,.35){$0$};'%x)
    f.raw(r'\draw[black!70] (-6.5,0)--(5.4,0);\node[right,text=quo] at (-6.5,3.6){核 $H^0(\cO(k))$：$k+1$ 次元};\node[right,text=bad] at (-6.5,2.5){余核 $H^1(\cO(k))$：$-k-1$ 次元};\node[left] at (-6.3,-5.05){$k$};')
    f.raw(r'\draw[draw=lev,line width=1pt,rounded corners=3pt] (-1.69,-.7) rectangle (5.3,5.5);\node[text=lev,kp,anchor=south] at (1.8,5.55){$k\ge-1$：余核がない。少し動かしても解が残る};');f.save('bars')
def minus2():
    f=Flat(1.)
    s=Scene(4.7,4.6,az=32,el=18,scale=1.75)
    s.surf(sphere(1),(0,np.pi),(0,2*np.pi),'#d6dbe4',amb=.55)
    s.curve(sp(np.full(200,np.pi/2),np.linspace(0,2*np.pi,200),1.004),'draw=black!50,line width=.5pt')
    for z,l,p in ((1,'$I$','above=2pt'),(-1,'$-I$','below=2pt')): s.dot((0,0,z),'circle,fill=bad,inner sep=2.2pt');s.label((0,0,z),l,p)
    for v,l,p in ((0,'$J$','below=1pt'),(np.pi/2,'$K$','right=1pt')): q=sp(np.pi/2,np.array(v),1.);s.dot(q,'circle,fill=black,inner sep=1.3pt');s.label(q,l,p)
    put(f,s,'hk',-4.9,0);kp(f,-4.9,-2.65,r'複素構造 $aI+bJ+cK$ の球面。\\赤い 2 点だけで、球面が正則になる')
    # 右：-1 と -2 の径数つき空間
    f.raw(r'\begin{scope}[shift={(-.6,-1.5)}]\draw[->,black!70] (-.1,0)--(3.5,0) node[right]{$J$};\draw[quol,line width=1.6pt] plot[smooth,tension=.7] coordinates{(.1,1.2)(1,1.55)(2,1.35)(3.3,1.75)};\node[kp] at (1.7,2.75){自己交点数 $-1$：\\$J$ を少し動かしても残る};\node at (0,-.5){};\end{scope}')
    f.raw(r'\begin{scope}[shift={(4.2,-1.5)}]\draw[->,black!70] (-.1,0)--(3.5,0) node[right]{$J$};\fill[bad] (1.7,1.45) circle(2.3pt);\draw[bad,densely dotted] (1.7,0)--(1.7,1.4);\node[kp] at (1.7,2.75){自己交点数 $-2$：\\特別な $J$ にだけある};\end{scope}')
    kp(f,3.5,-2.65,r'横軸は概複素構造、縦は、その上の正則な球面');f.save('minus2')
def trans():
    f=Flat(1.)
    # 左：折れた面（普遍的な解の空間）と J の直線への射影
    s=Scene(6.4,5.6,az=-62,el=24,scale=.98,center=(0,0,.25))
    G=lambda u,v:(u**3-1.1*u+.35*v,1.5*v,1.15*u+.9)
    s.surf(G,(-1.42,1.42),(-1,1),'#8fcdb6',amb=.5,lines=(np.linspace(-1.42,1.42,11),np.linspace(-1,1,6),.014,'#2c8064'))
    P=lambda u,v:(3.1*u,1.5*v,0*u-1.5);s.surf(P,(-.62,.62),(-1,1),'#dfe3ea',amb=.7)
    uf=np.sqrt(1.1/3);v=np.linspace(-1,1,40)
    for e in (1,-1): s.curve(np.stack([e*(uf**3-1.1*uf)+.35*v,1.5*v,0*v-1.49],-1),'draw=bad,line width=1pt')
    put(f,s,'fold',-4.6,.3);f.raw(r'\node[kp,text=quo] at (-4.6,3.0){$(J,u)$ の全体（滑らか）};\node[kp] at (-4.6,-2.65){$J$ の全体。赤：射影の折れ目の下。\\赤を避ければ、上の解はきれいに並ぶ};')
    # 右：1 径数の族
    f.raw(r'\begin{scope}[shift={(.3,-1.6)}]\draw[->,black!70] (0,0)--(6.6,0) node[right]{$t$};\draw[black!35] (.4,0)--(.4,3.5) (6.1,0)--(6.1,3.5);')
    a=np.linspace(.4,6.1,60);f.path(np.stack([a,2.75+.25*np.sin(1.3*a)],-1),'draw=quo,line width=1.4pt')
    th=np.linspace(-1,1,60);f.path(np.stack([2.4+3.7*th**2,1.25+.72*th],-1),'draw=quo,line width=1.4pt')
    f.raw(r'\fill (2.4,1.25) circle(1.8pt);\node[kp,anchor=west] at (3.85,1.25){$+1$ と $-1$ が\\組で生まれる};')
    for x,y,l in ((.4,2.75+.25*np.sin(.52),'+1'),(6.1,2.75+.25*np.sin(1.3*6.1),'+1'),(6.1,1.97,'+1'),(6.1,.53,'-1')): f.raw(r'\fill[%s] (%.2f,%.2f) circle(2.1pt);\node[%s] at (%.2f,%.2f){\small$%s$};'%('quo' if l=='+1' else 'bad',x,y,'left' if x<1 else 'right',x,y,l))
    f.raw(r'\node[below] at (.4,0){\small$J_0$};\node[below] at (6.1,0){\small$J_1$};\end{scope}');kp(f,3.6,-2.65,r'両端の個数は、符号をつければ等しい');f.save('trans')
def cover():
    f=Flat(1.)
    for k,(F,t) in enumerate(((lambda z:z,r'$z$'),(lambda z:z**2,r'$z^2$'))):
        s=Scene(3.6,3.6,az=35,el=36,scale=1.45)
        def cf(u,v,X,Y,Z,F=F):
            w=F(stereo(u,v));a=np.floor(np.angle(w)/(np.pi/6)).astype(int);b=np.floor(np.arctan(abs(w))*2/(np.pi/7)).astype(int);q=((a+b)%2)[...,None];base=np.where(np.angle(w)[...,None]>0,rgb('#e9a25a'),rgb('#8fb2ea'));return np.where(q>0,base,.55*base+.45)
        s.surf(sphere(1),(0,np.pi),(0,2*np.pi),PALE,amb=.6,colf=cf)
        if k: s.dot((0,0,1),'circle,fill=bad,inner sep=2pt')
        put(f,s,'cov%d'%k,[-1.0,-6.2][k],0)
    arrow(f,(-4.4,0),(-2.8,0),lab=r'$z\mapsto z^2$',ls='above,font=\\small'.replace('\\\\','\\'));kp(f,-6.2,-2.05,r'2 重にかぶさる。赤：分岐点');kp(f,-1.0,-2.05,r'像の球面 $v$')
    arrow(f,(.8,0),(2.2,0),lab=r'$v$',ls=r'above,font=\small')
    s=Scene(4.6,3.4,az=35,el=26,scale=1.2);h=lambda u,v:(1.25*np.sin(u)*np.cos(v)*(1+.3*np.cos(u)),1.0*np.sin(u)*np.sin(v),.95*np.cos(u)+.3*np.sin(u)*np.cos(v)**2)
    s.surf(h,(0,np.pi),(0,2*np.pi),'#b7c9ec',amb=.5,lines=(np.linspace(0,np.pi,9)[1:-1],np.linspace(0,2*np.pi,13),.014,'#5c76ad'));put(f,s,'covm',4.6,0);kp(f,4.6,-2.05,r'$M$ の中の球面')
    f.save('cover')
if __name__=='__main__': run(globals())
