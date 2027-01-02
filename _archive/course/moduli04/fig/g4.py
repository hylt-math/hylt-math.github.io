from common4 import *
from scipy.integrate import cumulative_trapezoid as CT
# 2 次曲線 xy=εz²：u(z)=[z²:ε:z]、z=e^{s+iθ}。φ=log(e^{4s}+ε²+e^{2s})、ρ²=φ''/4
def rho2(s,e):
    a=np.array([4.*s,np.full_like(s,2*np.log(e)),2.*s]);w=np.exp(a-a.max(0));w/=w.sum(0);return (16*w[0]*w[1]+4*w[0]*w[2]+4*w[1]*w[2])/4
def rev(e):
    mid=.5*np.log(e);L=9+abs(mid);s=np.linspace(mid-L,mid+L,6001);r=np.sqrt(rho2(s,e));d=np.gradient(r,s);h=np.sqrt(np.maximum(r*r-d*d,0));H=CT(h,s,initial=0);return s,r,H-H[-1]/2,(d/r)
def necks():
    f=Flat(1.);E=(.5,.1,.02,.002,.0001);y=0
    for k,e in enumerate(E):
        s,r,H,q=rev(e);assert abs(q[2:-2]).max()<1+1e-4,(e,abs(q).max())
        # 弧長で等間隔に取り直す
        al=CT(r,s,initial=0);g=np.linspace(0,al[-1],900);R,Z=np.interp(g,al,r),np.interp(g,al,H);t=np.linspace(0,1,900)
        S=Scene(2.9,4.6,az=20,el=12,scale=2.05)
        ss=np.interp(g,al,s);lv=[np.interp(a,ss,t) for a in np.log(np.array([.2,.5,1,2,5]))]+[np.interp(a+np.log(e),ss,t) for a in np.log(np.array([.2,.5,1,2,5]))]
        ring=np.clip(np.interp(t,t,np.minimum(R/.5,1)),0,1)
        S.surf(lambda u,v:(np.interp(u,t,R)*np.cos(v),np.interp(u,t,R)*np.sin(v),np.interp(u,t,Z)),(1e-4,1-1e-4),(0,2*np.pi),'#b9cff2',amb=.5,colf=lambda u,v,X,Y,ZZ:np.where((np.interp(u,t,ss)>.5*np.log(e))[...,None],rgb('#9dbcf0'),rgb('#f2b373')),lines=(np.linspace(0,1,15)[1:-1],np.linspace(0,2*np.pi,17),.013,'#4a5262'))
        put(f,S,'neck%d'%k,-6.3+3.15*k,0);kp(f,-6.3+3.15*k,-2.55,[r'$\varepsilon=0.5$',r'$\varepsilon=0.1$',r'$\varepsilon=0.02$',r'$\varepsilon=0.002$',r'$\varepsilon=0.0001$'][k])
    kp(f,-6.3,-3.0,r'まるい球面');kp(f,6.3,-3.0,r'球面 2 つに近い');f.save('necks')
def triangle():
    f=Flat(1.);V=np.array([[3.3,0],[0,2.9],[0,0]])*1.25  # 頂点：x, y, z
    V=np.array([[3.9,0],[1.95,3.38],[0,0]])
    f.raw(r'\begin{scope}[shift={(-7.0,-1.5)}]\filldraw[fill=quo!7,draw=black!70,line width=.8pt] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;'%tuple(V.ravel()))
    s=np.linspace(-14,14,1500)
    for e,c in ((.5,'orb!45'),(.1,'orb!65'),(.02,'orb!85'),(.002,'orb')):
        a=np.array([4*s,np.full_like(s,2*np.log(e)),2*s]);w=np.exp(a-a.max(0));w/=w.sum(0);f.path(w.T@V,'draw=%s,line width=1pt'%c,eps=.03)
    f.path([V[0],V[2],V[1]],'draw=bad,line width=1.6pt')
    f.raw(r'\node[below] at (%.2f,%.2f){$[1:0:0]$};\node[above] at (%.2f,%.2f){$[0:1:0]$};\node[below] at (0,0){$[0:0:1]$};\node[text=bad,below] at (1.95,0){$y=0$};\node[text=bad,left] at (.95,1.75){$x=0$};\node[text=orb,right] at (1.75,1.5){\small$\varepsilon=0.5$};\end{scope}'%(*V[0],*V[1]))
    kp(f,-5.05,-2.55,r'モーメント写像の三角形の中の影')
    # 右：円周の長さ
    f.raw(r'\begin{scope}[shift={(-.7,-1.5)}]\draw[->,black!70] (-.2,0)--(8.3,0) node[below]{$s=\log|z|$};\draw[->,black!70] (0,-.1)--(0,3.4);')
    sx=lambda s:(s+12)*.5;s=np.linspace(-12,4,700)
    for e,c in ((.5,'black!35'),(.02,'orb!60'),(.0001,'orb')): f.path(np.stack([sx(s),5.2*rho2(s,e)**.5],-1),'draw=%s,line width=1.1pt'%c)
    for a,l in ((0,r'$0$'),(np.log(.0001),r'$\log\varepsilon$')): f.raw(r'\draw[black!40,dashed] (%.2f,0)--(%.2f,2.9);\node[below] at (%.2f,0){\small%s};'%(sx(a),sx(a),sx(a),l))
    f.raw(r'\draw[bad,<->,line width=.8pt] (%.2f,-.72)--(%.2f,-.72) node[midway,fill=white,inner sep=1.5pt,kp,text=bad]{首：長さ約 $\log\frac1\varepsilon$};\node[text=orb] at (1.4,3.15){\small$\varepsilon=0.0001$};\node[text=orb!70] at (4.0,2.85){\small$\varepsilon=0.02$};\node[text=black!55] at (7.25,3.15){\small$\varepsilon=0.5$};\end{scope}'%(sx(np.log(.0001)),sx(0)))
    kp(f,3.2,-2.95,r'円周 $|z|=e^s$ の像の長さ $2\pi\rho(s)$ のグラフ');f.save('triangle')
def density():
    f=Flat(1.)
    for k,e in enumerate((.5,.1,.02,.002)):
        s=Scene(3.7,3.7,az=35,el=38,scale=1.55)
        def cf(u,v,X,Y,Z,e=e):
            t=np.tan(np.clip(u,1e-5,np.pi-1e-5)/2);S=np.log(t);return heat(.24*np.log1p(6*rho2(S.ravel(),e).reshape(S.shape)/np.sin(np.clip(u,1e-5,np.pi-1e-5))**2/1.))
        s.surf(sphere(1),(0,np.pi),(0,2*np.pi),PALE,amb=.72,spec=.08,colf=cf)
        put(f,s,'dens%d'%k,-5.6+3.75*k,0);kp(f,-5.6+3.75*k,-2.0,[r'$\varepsilon=0.5$',r'$\varepsilon=0.1$',r'$\varepsilon=0.02$',r'$\varepsilon=0.002$'][k])
    f.save('density')
def zoom():
    f=Flat(1.);d=.004;F=lambda z:z+d/z;n=420
    def pan(k,L,x,cap):
        g=np.linspace(-L,L,n);X,Y=np.meshgrid(g,g);z=X+1j*Y;png(phasecol(F(z))[::-1],'zoom%d.png'%k);img(f,x,0,'zoom%d.png'%k,3.9);f.raw(r'\draw[black!50] (%.2f,-1.95) rectangle (%.2f,1.95);'%(x-1.95,x+1.95));kp(f,x,-2.5,cap)
    pan(0,1.6,-5.3,r'ふつうの倍率：$u(z)\fallingdotseq z$\\原点に、しみが残る');pan(1,.19,0,r'境目：$|z|\fallingdotseq\sqrt\delta$\\値は $0$ の近くだけ');pan(2,.007,5.3,r'$1/\delta$ 倍：$z=\delta w$\\$u\fallingdotseq\frac1w$ が見える')
    for x,r in ((-5.3,.19/1.6*1.95),(0,.007/.19*1.95)):
        f.raw(r'\draw[black,line width=.9pt] (%.3f,%.3f) rectangle (%.3f,%.3f);\draw[black!45] (%.3f,%.3f)--(%.3f,1.95) (%.3f,%.3f)--(%.3f,-1.95);'%(x-r,-r,x+r,r,x+r,r,x+5.3-1.95,x+r,-r,x+5.3-1.95))
    f.save('zoom')
def remove():
    f=Flat(1.)
    f.raw(r'\begin{scope}[shift={(-5.2,0)}]\filldraw[fill=orb!9,draw=orb,line width=.8pt] (0,0) circle(1.85);');
    for r in (1.35,.8,.42,.2): f.raw(r'\draw[bad,line width=.9pt] (0,0) circle(%.2f);'%r)
    f.raw(r'\filldraw[fill=white,draw=black,line width=.8pt] (0,0) circle(1.8pt);\node[kp,text=bad,right] at (1.25,1.45){$\gamma_1,\gamma_2,\dots$};\end{scope}');kp(f,-5.2,-2.4,r'穴あき円板 $D\setminus\{0\}$')
    arrow(f,(-2.9,0),(-1.9,0),lab='$u$',ls=r'above,font=\small')
    s=Scene(5.0,4.3,az=30,el=26,scale=1.35)
    G=lambda u,v:(u*np.cos(v)*1.5,u*np.sin(v)*1.2,.9*np.exp(-1.2*u)-.55+.12*u*np.cos(3*v))
    s.surf(G,(.02,1.05),(0,2*np.pi),'#b9cff2',amb=.5,lines=([],np.linspace(0,2*np.pi,19),.012,'#5c76ad'))
    for r in (.72,.44,.23,.1): a=np.linspace(0,2*np.pi,160);s.curve(np.stack(G(np.full(160,r),a),-1)*1.004,'draw=bad,line width=1pt')
    s.dot((0,0,.35),'circle,fill=white,draw=black,line width=.8pt,inner sep=1.4pt');put(f,s,'rem',.7,0);kp(f,.7,-2.4,r'短い円周 $u(\gamma_k)$')
    # 右：とげは許されない
    f.raw(r'\begin{scope}[shift={(5.6,-.3)}]\draw[bad,line width=1pt] (-.75,0) ellipse(.17 and .42) (.95,0) ellipse(.12 and .3);\draw[orb,line width=1pt] (-.75,.42) .. controls (-.5,.42) and (-.35,.5) .. (-.2,1.5) .. controls (-.1,2.05) and (.05,2.05) .. (.12,1.5) .. controls (.25,.4) and (.5,.3) .. (.95,.3) (-.75,-.42) .. controls (-.2,-.35) and (.4,-.3) .. (.95,-.3);\draw[black!55,dashed] (-.03,1.25) circle(.72);\fill (-.03,1.9) circle(1.5pt);\node[kp,right] at (.75,1.55){遠くへ出ると、\\面積が $c\,\delta^2$ 以上};\end{scope}')
    kp(f,5.8,-2.4,r'短い円周の間の面積は小さいので、\\とげは出ない','anchor=north,yshift=7pt');f.save('remove')
def decay():
    f=Flat(1.)
    s=Scene(8.6,3.0,az=-90,el=12,scale=.9,center=(0,0,0))
    r=lambda u:.10+.9*np.exp(-1.05*(u+4.3))+.9*np.exp(-1.05*(4.3-u))
    def cf(u,v,X,Y,Z): return heat(.78*np.clip((r(u)-.1),0,1)**.8)
    s.surf(lambda u,v:(u,r(u)*np.cos(v),r(u)*np.sin(v)),(-4.3,4.3),(0,2*np.pi),PALE,amb=.6,colf=cf,lines=(np.linspace(-4.3,4.3,18),[],.013,'#555b68'))
    put(f,s,'decay',-3.4,0);kp(f,-3.4,-1.9,r'首（長い円柱）。真ん中ほど細い')
    f.raw(r'\begin{scope}[shift={(2.2,-1.35)}]\draw[->,black!70] (0,0)--(5.6,0) node[below]{$\sigma$};\draw[->,black!70] (0,0)--(0,2.8);')
    t=np.linspace(0,1,60);f.path(np.stack([5.2*t,2.4*np.exp(-4.2*t)],-1),'draw=lev,line width=1.2pt');f.raw(r'\node[text=lev,right] at (1.1,1.35){$E(\sigma)\le e^{-c(\sigma-1)}E(0)$};\end{scope}');kp(f,4.9,-1.9,r'両端から $\sigma$ だけ内側の部分の面積');f.save('decay')
def tree():
    f=Flat(1.)
    B=[((0,0,0),1.0,'#9dbcf0'),((1.28,.35,.72),.5,'#f2b373'),((-.95,.9,.85),.55,'#f2b373'),((1.95,.35,1.05),.26,'#f3d27c'),((1.15,.95,1.35),.3,'#f3d27c')]
    s=Scene(6.6,5.0,az=-75,el=14,scale=1.45,center=(.45,.3,.45))
    def unit(a): a=np.array(a,float);return a/np.linalg.norm(a)
    c0=np.zeros(3);d=[unit((1,.15,.55)),unit((-.8,.1,.75))];c1=d[0]*(1+.5);c2=d[1]*(1+.55);e=[unit((1,0,.35)),unit((-.1,0,1))];c3=c1+e[0]*(.5+.27);c4=c1+e[1]*(.5+.33)
    for c,r,col in ((c0,1.,'#9dbcf0'),(c1,.5,'#f2b373'),(c2,.55,'#f2b373'),(c3,.27,'#f3d27c'),(c4,.33,'#f3d27c')): s.ball(c,r,col,occl=True,amb=.5)
    for p in (d[0],d[1],c1+.5*e[0],c1+.5*e[1]): s.dot(p,'circle,fill=bad,inner sep=1.7pt')
    put(f,s,'tree',-4.0,0);kp(f,-4.0,-2.6,r'球面の木。赤い点でつながる')
    f.raw(r'\begin{scope}[shift={(3.3,-1.2)}]\node[circle,draw=orb,fill=orb!15,line width=.9pt,inner sep=3pt] (a) at (0,0){\small$A_0$};\node[circle,draw=lev,fill=lev!15,line width=.9pt,inner sep=3pt] (b) at (1.7,1.1){\small$A_1$};\node[circle,draw=lev,fill=lev!15,line width=.9pt,inner sep=3pt] (c) at (-1.6,1.2){\small$A_2$};\node[circle,draw=lev,fill=lev!15,line width=.9pt,inner sep=3pt] (d) at (3.4,1.0){\small$A_3$};\node[circle,draw=lev,fill=lev!15,line width=.9pt,inner sep=3pt] (e) at (1.5,2.7){\small$A_4$};\draw[bad,line width=1pt] (a)--(b) (a)--(c) (b)--(d) (b)--(e);\end{scope}')
    kp(f,4.0,-2.6,r'グラフで表す。$A=A_0+A_1+\cdots+A_4$');f.save('tree')
def deg2():
    f=Flat(1.);E=(.0,.0)
    def box(x,y,t,d): f.raw(r'\draw[rounded corners=5pt,black!45,fill=white] (%.2f,%.2f) rectangle (%.2f,%.2f);'%(x-1.7,y-1.05,x+1.7,y+1.05));kp(f,x,y-1.37,t);f.raw(r'\node[text=quo,font=\small] at (%.2f,%.2f){%s};'%(x+1.38,y+.8,d))
    box(-5.4,0,'なめらかな 2 次曲線','$5$');f.raw(r'\draw[orb,line width=1.2pt] (-5.4,0) ellipse (1.15 and .6);')
    box(0,1.65,'2 本の直線','$4$');f.raw(r'\draw[orb,line width=1.2pt] (-1.2,.95)--(1.2,2.2);\draw[orb,line width=1.2pt] (-1.2,2.25)--(1.2,1.1);\fill[bad] (.02,1.6) circle(2pt);')
    box(0,-1.65,'直線の 2 重被覆','$4$');f.raw(r'\draw[orb,line width=1.2pt] (-.75,-1.65) .. controls (-.75,-1.45) and (-.5,-1.52) .. (0,-1.52) .. controls (.5,-1.52) and (.75,-1.45) .. (.75,-1.65) .. controls (.75,-1.85) and (.5,-1.78) .. (0,-1.78) .. controls (-.5,-1.78) and (-.75,-1.85) .. (-.75,-1.65);\draw[black!35] (-1.45,-1.65)--(1.35,-1.65);\fill[black] (-.75,-1.65) circle(1.7pt) (.75,-1.65) circle(1.7pt);\node[kp] at (0,-2.3){\scriptsize 分岐点 2 つ};')
    box(5.4,0,'重なった 2 直線','$3$');f.raw(r'\draw[orb,line width=1.2pt] (4.1,-.13)--(6.7,.17) (4.1,.17)--(6.7,-.13);\draw[black!35] (4.05,.02)--(6.75,.02);\fill[bad] (5.4,.02) circle(2pt);')
    for a,b in (((-3.6,.5),(-1.8,1.4)),((-3.6,-.5),(-1.8,-1.4)),((1.8,1.4),(3.6,.5)),((1.8,-1.4),(3.6,-.5))): arrow(f,a,b)
    f.save('deg2')
def codim():
    f=Flat(1.)
    f.raw(r'\filldraw[fill=quo!9,draw=black!40,rounded corners=6pt] (-6.9,-1.5) rectangle (-.6,1.5);\filldraw[fill=quo!9,draw=black!40,rounded corners=6pt] (.9,-1.5) rectangle (7.2,1.5);')
    f.raw(r'\draw[bad,line width=1.2pt] (-4.0,-1.5) .. controls (-3.3,-.5) and (-4.1,.5) .. (-3.3,1.5);')
    f.raw(r'\draw[orb,line width=1.2pt] (-6.3,-.6) .. controls (-5,.9) and (-3,-1.0) .. (-1.2,.7);\fill (-6.3,-.6) circle(1.8pt) (-1.2,.7) circle(1.8pt);')
    f.raw(r'\fill[bad] (3.0,.35) circle(2.4pt) (4.6,-.45) circle(2.4pt) (5.7,.6) circle(2.4pt);\draw[orb,line width=1.2pt] (1.4,-.6) .. controls (2.5,.95) and (3.4,-.9) .. (4.3,.25) .. controls (4.9,1.1) and (5.5,-.3) .. (6.7,.5);\fill (1.4,-.6) circle(1.8pt) (6.7,.5) circle(1.8pt);')
    kp(f,-3.75,-1.95,r'余次元 1 の壁：道は、避けて通れない');kp(f,4.05,-1.95,r'余次元 2 の点：道は、少しずらせば避けられる');f.save('codim')
if __name__=='__main__': run(globals())
