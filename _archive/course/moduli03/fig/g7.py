from common3 import *
from g3 import pil,checker,PI
def cub(x,y): return y*y-(x**3-1.6*x+.35)
def contour(F,val,ext,n=500):
    from skimage.measure import find_contours
    gx=np.linspace(ext[0],ext[1],n);gy=np.linspace(ext[2],ext[3],n);X,Y=np.meshgrid(gx,gy,indexing='ij');return [np.stack([ext[0]+c[:,0]*(ext[1]-ext[0])/(n-1),ext[2]+c[:,1]*(ext[3]-ext[2])/(n-1)],-1) for c in find_contours(F(X,Y),val)]
def restrict():
    f=Flat(1.);n=500;R=2.05;g=np.linspace(-R,R,n);X,Y=np.meshgrid(g,g);s=np.abs(cub(X,Y))/(1+X*X+Y*Y)**1.5;t=np.clip(s/.9,0,1)**.55
    c=np.ones((n,n,4));c[...,:3]=1+(rgb('#3d6fd0')-1)*(t[...,None]*.62);c[...,3]=(X*X+Y*Y<R*R);png(c[::-1],'cp2.png');img(f,0,0,'cp2.png',4.1)
    f.raw(r'\draw[black!50] (0,0) circle(2.05);\begin{scope}\clip (0,0) circle(2.05);')
    for q in contour(cub,0,(-R,R,-R,R)): f.path(q,'levl,line width=1.4pt')
    f.raw(r'\end{scope}\node[text=lev] at (.55,1.35){$D$};\node[kp] at (0,-2.65){$\CP^2$（実数の部分）。\\青の濃さは $\sigma$ の大きさ};\draw[ar,black!60] (2.35,0)--(3.5,0) node[midway,above,kp]{$D$ に制限};')
    from g6 import torS
    put(f,torS(3.1,2.5,.82,'#f0c08f','#C8600A'),'rst',5.2,.05);f.raw(r'\node[kp] at (5.2,-2.45){3 次曲線 $D$ はトーラス。\\$E|_D=M\oplus M^{-1}$};\draw[ar,black!60] (6.9,0)--(7.9,0);')
    s=Scene(3.4,3.3,az=28,el=20,scale=.6);s.surf(pil,(0,2*PI),(0,PI),PALE,colf=lambda u,v,x,y,z:checker(u,v),amb=.5)
    for a,b in ((0,0),(PI,0),(0,PI),(PI,PI)): s.dot(pil(a,b),'circle,fill=bad,inner sep=1.4pt')
    put(f,s,'rsp',9.7,0);f.raw(r'\node[kp] at (9.7,-2.45){$\pm M$ の全体は\\$D/\{\pm1\}$（§\ref{E:ss:torus} の球面）};');f.save('restrict')
def leaves():
    f=Flat(1.);f.raw(r'\draw[quol,line width=1.3pt] (-4.4,-1.7)--(4.4,-1.7);\node[right,kp] at (4.5,-1.7){$D/\{\pm1\}$};\draw[ar,black!60] (5.3,.7)--(5.3,-1.3) node[midway,right,kp]{$E\mapsto E|_D$};')
    f.raw(r'\draw[black!45,rounded corners=6pt] (-4.6,-.9) rectangle (4.6,2.3);\node[right,font=\small] at (4.75,1.9){$\mathcal M$};')
    X=[-3.9,-3.1,-2.3,-1.4,-.5,.5,1.4,2.3,3.1,3.9];sp=(-3.1,-.5,.5,3.1)
    for x in X:
        col='bad' if x in sp else 'orb'
        f.raw(r'\draw[draw=%s,fill=%s!10,line width=.7pt] (%.2f,-.7) .. controls (%.2f,0) and (%.2f,.6) .. (%.2f,1.5)--(%.2f,2.1) .. controls (%.2f,1.2) and (%.2f,.6) .. (%.2f,-.1)--cycle;\draw[%s!60,densely dotted] (%.2f,-.9)--(%.2f,-1.7);\fill[%s] (%.2f,-1.7) circle(1.7pt);'%(col,col,x-.15,x-.3,x+.1,x-.1,x+.25,x+.4,x+.05,x+.2,col,x,x,col,x))
        if x in sp: f.raw(r'\fill[bad] (%.2f,.75) circle(2pt);'%(x+.05))
    f.raw(r'\node[kp,text=orb] at (-2.9,2.65){葉：$E|_D$ が一定};\node[kp,text=bad] at (2.0,2.65){赤い点：$E|_D=M\oplus M$（$M^2=\cO$）};');f.save('leaves')
def redn():
    f=Flat(1.)
    f.raw(r'\draw[rounded corners=6pt,black!45] (-2.4,-1.8) rectangle (2.4,1.8);')
    for x in np.arange(-2,2.1,.66):
        for y in np.arange(-1.4,1.5,.56): f.raw(r'\draw[orb!55,line width=.5pt] (%.2f,%.2f)--+(.22,0)--+(.28,.14)--+(.06,.14)--cycle;'%(x-.14,y-.07))
    f.raw(r'\draw[levl,line width=1.3pt,fill=lev!14,fill opacity=.55] (-2.0,-1.1) .. controls (-.8,-.2) and (.5,-1.3) .. (1.9,-.5)--(2.1,.9) .. controls (.8,.2) and (-.5,1.3) .. (-1.8,.5)--cycle;')
    for k in np.linspace(.12,.88,5): f.raw(r'\draw[draw=pur,line width=.8pt] (%.2f,%.2f) .. controls +(.1,.5) .. +(.18,1.35);'%(-2.0+3.9*k,-1.0+.55*np.sin(3.1*k)*(1-k)*.6+.35*k-.0))
    f.raw(r'\node[kp] at (0,2.1){$\cA^{0,1}$：定数の双ベクトル};\node[text=lev,font=\small,fill=white,inner sep=1pt] at (1.5,1.1){$F^{0,2}=0$};\draw[ar,black!60] (2.7,0)--(3.8,0) node[midway,above,kp]{割る};')
    f.raw(r'\draw[quol,fill=quo!8] (5.6,0) ellipse(1.5 and .95);')
    for a,b,w in ((-.75,.1,.12),(-.2,.45,.2),(-.2,-.4,.17),(.45,.05,.27),(.95,.25,.1)): f.raw(r'\draw[orb,line width=.5pt,fill=orb!20] (%.2f,%.2f)--+(%.2f,0)--+(%.2f,%.2f)--+(%.2f,%.2f)--cycle;'%(5.6+a,b,w,w*1.3,w*.7,w*.3,w*.7))
    f.raw(r'\node[kp] at (5.6,-1.4){$\mathcal M$：場所で変わる双ベクトル};\node[kp] at (0,-2.15){\textcolor{pur}{紫}：同型の軌道};');f.save('redn')
def conics():
    f=Flat(1.);a,b=1.25,.8
    f.raw(r'\draw[black!45] (0,0) circle(2.1);\begin{scope}\clip (0,0) circle(2.1);')
    for t in np.arange(0,2*PI,PI/9):
        p=np.array((a*np.cos(t),b*np.sin(t)));d=np.array((-a*np.sin(t),b*np.cos(t)));d/=np.linalg.norm(d);f.raw(r'\draw[bad!65,line width=.5pt] (%.3f,%.3f)--(%.3f,%.3f);'%(*(p-4*d),*(p+4*d)))
    f.raw(r'\draw[line width=1.2pt] (0,0) ellipse(%.2f and %.2f);\draw[quol] (-2.2,-.9)--(2.2,.35);\end{scope}\node[kp] at (0,-2.5){平面 $\CP^2$ の 2 次曲線と、その接線};'%(a,b))
    f.raw(r'\node[kp,right,align=left,text=bad] at (2.6,1.0){接線 $\ell$ の上：\\$E|_\ell\cong\cO(1)\oplus\cO(-1)$};\node[kp,right,align=left,text=quo] at (2.6,-.6){ほかの直線の上：\\$E|_\ell\cong\cO\oplus\cO$};\draw[smallar,bad] (2.55,1.0)--(1.75,.95);\draw[smallar,quo] (2.55,-.5)--(1.75,.15);');f.save('conics')
def spoints():
    f=Flat(1.);P1=np.array([.35,-1.1,-.25,.55])
    pol=lambda c,x:sum(a*x**k for k,a in enumerate(c));t=np.linspace(-1.75,1.75,120)
    cs=[np.array([.1,-1.0,.1,.55]),np.array([-.55,-.55,.15,.42]),np.array([.75,-1.35,-.05,.62])];x0=[-1.45,-.55,.5,1.3]
    f.raw(r'\begin{scope}[x=1.25cm,y=.95cm]\draw[->,black!50] (-1.9,-1.8)--(1.95,-1.8) node[right]{\small$x$};\draw[->,black!50] (-1.9,-1.8)--(-1.9,1.9) node[above]{\small$y$};\end{scope}')
    def pc(c,st,dx=0): q=np.stack([dx+1.25*t,.95*pol(c,t)],-1);q=q[np.abs(q[:,1])<1.75];f.path(q,st)
    pc(cs[0],'levl,line width=1.2pt')
    for x in x0:
        f.raw(r'\fill[orb] (%.3f,%.3f) circle(2.1pt);'%(1.25*x,.95*pol(cs[0],x)))
        h=.24;q=np.linspace(x+.07,x+h,10);f.path(np.stack([1.25*q,.95*pol(cs[0],q)+.0],-1),'orb,line width=1.1pt,-{Stealth[length=1.6mm,width=1.3mm]}')
    f.raw(r'\node[kp] at (0,-2.2){$n=4$。係数 $c_k$ を止めると、\\点は 1 本の曲線の上を動くだけ};')
    f.raw(r'\begin{scope}[shift={(6.2,0)},x=1.25cm,y=.95cm]\draw[->,black!50] (-1.9,-1.8)--(1.95,-1.8) node[right]{\small$x$};\draw[->,black!50] (-1.9,-1.8)--(-1.9,1.9) node[above]{\small$y$};\end{scope}')
    for c in cs: pc(c,'levl,opacity=%s'%('1' if c is cs[0] else '.5'),6.2)
    for c,X in zip(cs,(x0,(-1.3,-.3,.8,1.6),(-1.6,-.9,.2,1.0))):
        for x in X: f.raw(r'\fill[orb] (%.3f,%.3f) circle(1.7pt);'%(6.2+1.25*x,.95*pol(c,x)))
    f.raw(r'\node[kp] at (6.2,-2.2){4 点の全体（8 次元）を、\\曲線（4 つの係数）で分ける};');f.save('spoints')
if __name__=='__main__': run(globals())
