from common3 import *
def transport():
    f=Flat(1.)
    s=Scene(5.6,5.2,az=38,el=24,scale=2.35);s.surf(sphere(1),(0,np.pi),(0,2*np.pi),PALE,amb=.55)
    a,b,c=(1,0,0),(0,1,0),(0,0,1);R=1.004
    # 三角形を塗る
    def tri(u,v):
        u=np.clip(u,0,1);p=np.stack([np.sin(u*np.pi/2)*np.cos(v),np.sin(u*np.pi/2)*np.sin(v),np.cos(u*np.pi/2)],-1)*R;return p[...,0],p[...,1],p[...,2]
    s.surf(tri,(0,1),(0,np.pi/2),'#f6c99c',amb=.6)
    for p,q in((a,b),(b,c),(c,a)): s.curve(slerp(p,q)*1.006,'draw=black!70,line width=.8pt')
    def arr(p,v,st='draw=lev,line width=1.1pt'):
        p=np.array(p,float)*1.01;v=np.array(v,float);s.curve(np.stack([p+t*v*.36 for t in np.linspace(0,1,12)]),st,tip='-{Stealth[length=2mm,width=1.5mm]}',bias=.6)
    for t in (0,.33,.67,1): p=slerp(a,b,100)[int(99*t)];arr(p,(0,0,1))
    for t in (.33,.67,1): p=slerp(b,c,100)[int(99*t)];T=slerp(b,c,100);d=T[min(99,int(99*t))]-T[max(0,int(99*t)-1)];arr(p,d/np.linalg.norm(d))
    for t in (.33,.67): arr(slerp(c,a,100)[int(99*t)],(0,-1,0))
    arr(a,(0,-1,0),'draw=bad,line width=1.3pt');s.dot(a)
    s.label(a,'$p$','below left=1pt');put(f,s,'transport',0,0)
    f.raw(r'\node[kp,text=bad] at (-1.55,-2.55){1 周して戻った矢印は、$90^\circ$ 回っている};')
    # 円錐
    dl=np.pi/2;L=1.;ca=(2*np.pi-dl)/(2*np.pi);h=np.sqrt(1-ca**2)
    s=Scene(4.6,4.2,az=20,el=33,scale=2.05,center=(0,0,-.35))
    s.surf(lambda r,t:(r*ca*np.cos(t),r*ca*np.sin(t),-r*h),(0.001,1),(0,2*np.pi),PALE,amb=.55)
    r0=.72;cone=lambda r,t:np.stack(np.broadcast_arrays(r*ca*np.cos(t),r*ca*np.sin(t),-r*h+0*t),-1)
    th=np.linspace(0,2*np.pi,200)+np.pi*.0;s.curve(cone(r0,th)*1.006,'draw=black!70,line width=.8pt')
    def ar(t,col):
        # 展開図の角度 φ=ca t、向き一定のベクトル（φ=0 で動径方向）
        ph=ca*t;er=np.array([ca*np.cos(t),ca*np.sin(t),-h]);et=np.array([-np.sin(t),np.cos(t),0]);v=np.cos(ph)*er-np.sin(ph)*et;p=cone(r0,np.array(t))
        s.curve(np.stack([p+k*v*.25+.012*np.array([0,0,1]) for k in np.linspace(0,1,8)]),'draw=%s,line width=1.1pt'%col,tip='-{Stealth[length=1.8mm,width=1.4mm]}',bias=.35)
    for k in range(0,8): ar(2*np.pi*k/8,'lev')
    ar(2*np.pi-1e-6,'bad');s.dot((0,0,0));put(f,s,'transcone',5.6,.15)
    # 展開図
    f.raw(r'\begin{scope}[shift={(10.6,.1)}]');R=1.95
    f.raw(r'\fill[blue!6] (0,0)--(%.3f,0) arc[start angle=0,end angle=270,radius=%.2f]--cycle;\draw[black!60] (0,0)--(%.2f,0) arc[start angle=0,end angle=270,radius=%.2f]--cycle;'%(R,R,R,R))
    f.raw(r'\draw[black!70,line width=.8pt] (%.3f,0) arc[start angle=0,end angle=270,radius=%.3f];'%(R*r0,R*r0))
    for k in range(8):
        a=np.radians(270*k/8);f.raw(r'\draw[draw=lev,line width=1.1pt,-{Stealth[length=1.8mm,width=1.4mm]}] (%.3f,%.3f)--+(.5,0);'%(R*r0*np.cos(a),R*r0*np.sin(a)))
    f.raw(r'\draw[draw=bad,line width=1.1pt,-{Stealth[length=1.8mm,width=1.4mm]}] (0,%.3f)--+(.5,0);\fill (0,0) circle(1.3pt);\draw[<->,black!55] (.5,-.5)++(0:0) node[kp]{貼る};'%(-R*r0))
    f.raw(r'\draw[smallar,black!55] (1.25,-.12) to[bend left=28] (.14,-1.25);\end{scope}')
    f.raw(r'\node[kp] at (5.6,-2.55){円錐。頂点のほかは平ら};\node[kp] at (10.6,-2.55){切り開いた円錐。矢印は平行};')
    f.save('transport')
def tile(al,be,n=150,warp=None,lo=0.):
    g=(np.arange(n)+.5)/n;X,Y=np.meshgrid(g,g);p=al*X+be*Y
    if warp is not None: p=p+warp(X,Y)
    return cyc(p+lo)[::-1]
def phasemap():
    f=Flat(1.);m=7;S=6.9;v=np.linspace(-np.pi,np.pi,m);w=S/m;cm=w*.80
    A=np.ones((m*150,m*150,3))
    for i,a in enumerate(v):
        for j,b in enumerate(v):
            t=tile(a,b,120,lo=-(a+b)/2);y=(m-1-j)*150+15;x=i*150+15;A[y:y+120,x:x+120]=t
    png(A,'phasemap.png');img(f,0,0,'phasemap.png',S)
    f.raw(r'\draw[quol] (%.2f,%.2f) rectangle (%.2f,%.2f);'%(-S/2,-S/2,S/2,S/2))
    for y in (-S/2,S/2): f.raw(r'\draw[quol,-{Stealth[length=2.4mm]}] (-.1,%.2f)--(.14,%.2f);'%(y,y))
    for x in (-S/2,S/2): f.raw(r'\draw[quol,-{Stealth[length=2.4mm]}] (%.2f,-.02)--(%.2f,.06);\draw[quol,-{Stealth[length=2.4mm]}] (%.2f,.14)--(%.2f,.22);'%(x,x,x,x))
    f.raw(r'\node[below=3pt] at (%.2f,%.2f){$\alpha=-\pi$};\node[below=3pt] at (0,%.2f){$0$};\node[below=3pt] at (%.2f,%.2f){$\pi$};\node[left=3pt] at (%.2f,%.2f){$\beta=-\pi$};\node[left=3pt] at (%.2f,0){$0$};\node[left=3pt] at (%.2f,%.2f){$\pi$};'%(-S/2+w/2,-S/2,-S/2,S/2-w/2,-S/2,-S/2,-S/2+w/2,-S/2,-S/2,S/2-w/2))
    # 1 枚を拡大
    a,b=v[5],v[4];png(tile(a,b,300,lo=-(a+b)/2),'phaseone.png');x0=5.95;img(f,x0,1.7,'phaseone.png',2.6)
    f.raw(r'\draw[black!60] (%.2f,.4) rectangle (%.2f,3.0);\draw[black!40] (%.2f,%.2f) rectangle (%.2f,%.2f);\draw[black!40] (%.2f,%.2f)--(%.2f,3.0) (%.2f,%.2f)--(%.2f,.4);'%(x0-1.3,x0+1.3,-S/2+5*w+.1*w,-S/2+4*w+.1*w,-S/2+6*w-.1*w,-S/2+5*w-.1*w,-S/2+6*w-.1*w,-S/2+5*w-.1*w,x0-1.3,-S/2+6*w-.1*w,-S/2+4*w+.1*w,x0-1.3))
    f.raw(r'\node[kp] at (%.2f,3.42){$\alpha=\frac{2\pi}3$、$\beta=\frac\pi3$};\node[kp,right] at (%.2f,1.7){右の縁は\\左の縁より\\$\alpha$ 進む};\node[kp] at (%.2f,-.02){上の縁は、下の縁より $\beta$ 進む};'%(x0,x0+1.32,x0+.25))
    # 色の輪
    n=400;yy,xx=np.mgrid[0:n,0:n];r=np.hypot(xx-n/2+.5,yy-n/2+.5)/(n/2);t=np.arctan2(-(yy-n/2),xx-n/2);im=np.ones((n,n,4));im[...,:3]=cyc(t);im[...,3]=((r<.98)&(r>.6));png(im,'wheel.png');img(f,5.5,-1.75,'wheel.png',1.7)
    f.raw(r'\node[kp] at (5.5,-1.75){位相};\node[right] at (6.35,-1.75){$1$};\node[above] at (5.5,-.95){\small$i$};\node[left] at (4.65,-1.75){\small$-1$};\node[below] at (5.5,-2.6){\small$-i$};')
    f.save('phasemap')
def recipe():
    f=Flat(1.);f.raw(r'\pgfsetxvec{\pgfpoint{.9cm}{0cm}}')
    rng=np.random.default_rng(4)
    def wob(k,am):
        c=rng.normal(size=(4,3));q=[(1,0),(0,1),(1,1),(1,-1)]
        return lambda X,Y:am*sum(c[i,0]*np.cos(2*np.pi*(a*X+b*Y)+c[i,1]*3) for i,(a,b) in enumerate(q))
    from matplotlib import colormaps as cm
    def curv(k):
        n=150;g=(np.arange(n)+.5)/n;X,Y=np.meshgrid(g,g);z=wob(k,1)(X,Y);z=z/np.abs(z).max();c=np.where(z[...,None]>0,1-(1-rgb('#e0862c'))*z[...,None],1+(1-rgb('#6a53b8'))*z[...,None]);return c
    bx=[(0,2.15),(5.6,2.15),(11.35,2.05)]
    f.raw(r'\draw[rounded corners=8pt,black!45] (-2.15,-1.65) rectangle (2.15,1.65);\draw[rounded corners=8pt,draw=lev] (3.45,-1.65) rectangle (7.75,1.65);\draw[rounded corners=8pt,draw=quo,fill=quo!6] (9.3,-1.65) rectangle (13.3,1.65);')
    for k,(x,y) in enumerate(((-1.2,.8),(.1,.8),(1.4,.8),(-1.2,-.75),(.1,-.75),(1.4,-.75))):
        png(curv(k),'cv%d.png'%k);img(f,x,y,'cv%d.png'%k,1.06)
        f.raw(r'\draw[black!40] (%.3f,%.3f) +(-.589,-.53) rectangle +(.589,.53);'%(x,y))
    AB=[(2.2,.8),(-1.6,2.4)]
    for r,(a,b) in enumerate(AB):
        for k in range(3):
            png(tile(a,b,150,None if k==0 else wob(k,.55)),'fl%d%d.png'%(r,k));img(f,4.3+1.3*k,.8-1.55*r,'fl%d%d.png'%(r,k),1.06)
            if k: f.raw(r'\draw[orbl,smallar] (%.2f,%.2f) to[bend left=35] (%.2f,%.2f);'%(3.1+1.3*k+.05,1.42-1.55*r,4.3+1.3*k-.05,1.42-1.55*r))
    n=40;s=Scene(3.5,2.5,az=-70,el=38,scale=.86);s.surf(lambda u,v:((1.25+.5*np.cos(v))*np.cos(u),(1.25+.5*np.cos(v))*np.sin(u),.5*np.sin(v)),(0,2*np.pi),(0,2*np.pi),'#8fd0b8',lines=(np.arange(0,2*np.pi,np.pi/6),np.arange(0,2*np.pi,np.pi/3),.012,'#15795F'))
    pt=lambda u,v:((1.25+.5*np.cos(v))*np.cos(u),(1.25+.5*np.cos(v))*np.sin(u),.5*np.sin(v))
    s.dot(pt(-1.9,1.0),'circle,fill=quo!60!black,inner sep=1.5pt');s.dot(pt(-.6,1.2),'circle,fill=quo!60!black,inner sep=1.5pt')
    put(f,s,'dualt',11.3,0.05)
    f.raw(r'\draw[levl,ar] (2.25,0)--(3.35,0) node[midway,above,kp,text=lev]{方程式} node[midway,below,kp,text=lev]{$F_A=0$};\draw[orbl,ar] (7.85,0)--(9.2,0) node[midway,above,kp,text=orb]{対称性} node[midway,below,kp,text=orb]{$\cG$};')
    f.raw(r'\node[kp] at (0,-2.0){接続の全体（色は曲率）};\node[kp] at (5.6,-2.0){平坦接続（色は平行な切断の位相）};\node[kp] at (11.3,-2.0){モジュライ空間};');f.save('recipe')

def faces():
    f=Flat(1.)
    f.raw(r'\tikzset{fb/.style={draw,rounded corners=5pt,align=center,inner sep=6pt,line width=.9pt,minimum height=1.5cm,minimum width=4.2cm}}')
    f.raw(r'\node[fb,draw=lev,fill=lev!6] (a) at (0,2.5){\sffamily\bfseries 方程式の解\\[1pt]$F_A=0$ の接続\\{\footnotesize ゲージ変換で割る}};')
    f.raw(r'\node[fb,draw=quo,fill=quo!6] (b) at (-4.6,-.55){\sffamily\bfseries 行列の組\\[1pt]$\rho:\pi_1(\Sigma)\to\SU(n)$\\{\footnotesize 共役で割る}};')
    f.raw(r'\node[fb,draw=orb,fill=orb!6] (c) at (4.6,-.55){\sffamily\bfseries 正則ベクトル束\\[1pt]安定な $E\to X$、$\det E\cong\cO$\\{\footnotesize 同型で割る}};')
    f.raw(r'\draw[<->,line width=.9pt] (a)--(b) node[midway,left=7pt,kp]{1 周して戻る行列\\（§3）};\draw[<->,line width=.9pt] (a)--(c) node[midway,right=7pt,kp]{曲率を平らにならす\\（§5）};\draw[<->,line width=.9pt] (b)--(c) node[midway,below=3pt,kp]{Narasimhan--Seshadri の定理};')
    f.raw(r'\node[kp] at (-4.6,-1.75){形だけで決まる。計算しやすい};\node[kp] at (4.6,-1.75){複素構造が見える};\node[kp] at (0,3.6){大きさと、シンプレクティック形式が見える};')
    f.save('faces')
if __name__=='__main__': run(globals())
