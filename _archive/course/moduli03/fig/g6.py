from common3 import *
from g3 import pil,checker,PI
def hkflat():
    f=Flat(1.);n=300;g=(np.arange(n)+.5)/n;X,Y=np.meshgrid(g,g);al,be=1.9,.8
    for k,(p,q) in enumerate(((0,0),(.9,.0),(1.3,-1.1))):
        c=cyc(al*X+be*Y-(al+be)/2);m=-(p*X+q*Y);m=m-m.max();c=c*(np.exp(m*.62)[...,None]);png(c[::-1],'hk%d.png'%k);img(f,-6.1+2.3*k,0,'hk%d.png'%k,1.95);f.raw(r'\draw[black!50] (%.3f,-.975) rectangle +(1.95,1.95);\node[kp] at (%.2f,-1.3){%s};'%(-6.1+2.3*k-.975,-6.1+2.3*k,[r'$\Psi=0$',r'$\Psi=p\,\dd x$',r'$\Psi=p\,\dd x+q\,\dd y$'][k]))
    f.raw(r'\begin{scope}[shift={(2.6,0)}]')
    for r in (.25,.5,.75,1.0): f.raw(r'\draw[orb!60] (0,0) circle(%.2f) (2.75,0) circle(%.2f);'%(r,r))
    for a in range(0,360,30): f.raw(r'\draw[lev!45] (%d:.12)--(%d:1.1) (2.75,0)+(%d:.12)--+(%d:1.1);'%(a,a,a,a))
    f.raw(r'\draw[fill=white,draw=bad] (0,0) circle(2pt) (2.75,0) circle(2pt);\node at (1.38,0){$\times$};\node[kp] at (0,-1.4){$\lambda=e^{i\alpha-p}$};\node[kp] at (2.75,-1.4){$\mu=e^{i\beta-q}$};\end{scope}');f.save('hkflat')
def faces6():
    f=Flat(1.);f.raw(r'\tikzset{fb/.style={draw,rounded corners=5pt,align=center,inner sep=6pt,line width=.9pt,minimum height=1.6cm,minimum width=4.6cm}}')
    f.raw(r'\node[fb,draw=lev,fill=lev!6] (a) at (0,2.5){\sffamily\bfseries Hitchin 方程式の解\\[1pt]$F_A+[\varphi,\varphi^*]=0$、$\dbar_A\varphi=0$\\{\footnotesize ゲージ変換で割る}};\node[fb,draw=quo,fill=quo!6] (b) at (-4.6,-.6){\sffamily\bfseries 行列の組\\[1pt]$\rho:\pi_1(\Sigma)\to\SL_n(\C)$\\{\footnotesize 共役で割る（複素構造 $J$）}};\node[fb,draw=orb,fill=orb!6] (c) at (4.6,-.6){\sffamily\bfseries 安定な Higgs 束\\[1pt]$(E,\varphi)$、$\varphi:E\to E\otimes K_X$\\{\footnotesize 同型で割る（複素構造 $I$）}};')
    f.raw(r'\draw[<->,line width=.9pt] (a)--(b) node[midway,left=7pt,kp]{平坦接続 $\dd_A+\varphi+\varphi^*$\\（Donaldson、Corlette）};\draw[<->,line width=.9pt] (a)--(c) node[midway,right=7pt,kp]{計量を選ぶ\\（Hitchin、Simpson）};\draw[<->,line width=.9pt,densely dashed] (b)--(c) node[midway,below=3pt,kp]{複素構造は違う};');f.save('faces6')
def push():
    f=Flat(1.)
    for k,(x,q,t) in enumerate(((0,1.0,r'$\varphi=0$：引き寄せるものがない'),(5.4,1.0,r'$\varphi$ が $L$ を $Q\otimes K_X$ へ動かす'),(10.8,0.,r'釣り合う（Hitchin 方程式の解）'))):
        f.raw(r'\draw[black!45,densely dashed] (%.2f,0)--(%.2f,0);\draw[bad,line width=5pt] (%.2f,%.2f)--(%.2f,%.2f);\draw[orb,line width=5pt] (%.2f,%.2f)--(%.2f,%.2f);\node[above=4pt,text=bad] at (%.2f,%.2f){\small$L$};\node[below=4pt,text=orb] at (%.2f,%.2f){\small$Q$};'%(x-1.45,x+1.45,x-1.15,q,x-.15,q,x+.15,-q,x+1.15,-q,x-.65,q,x+.65,-q))
        if k==1: f.raw(r'\draw[levl,ar] (%.2f,.85) to[out=-60,in=120] node[pos=.28,right=3pt]{\small$\varphi$} (%.2f,-.85);\draw[smallar,lev] (%.2f,.88)--+(0,-.35);\draw[smallar,lev] (%.2f,-.88)--+(0,.35);'%(x-.5,x+.5,x-1.0,x+1.0))
        f.raw(r'\node[kp] at (%.2f,-2.05){%s};'%(x,t))
    f.save('push')
def spectral():
    f=Flat(1.);s=Scene(6.6,5.3,az=-60,el=24,scale=1.5,center=(0,0,-.35));R=1.72
    for sg in (1,-1):
        def y(u,v): z=u+1j*v;return sg*np.sqrt(z)*np.sqrt(z-1)*np.sqrt(z+1)
        s.surf(lambda u,v:(u,v,.36*y(u,v).real),(-R,R),(-R,R),PALE,mask=lambda U,V,a,b,c:(U*U+V*V<R*R)&(np.abs(V)>2e-3),colf=lambda U,V,a,b,c:cyc(np.angle(y(U,V))),amb=.62,occl=False)
    for x in (-1,0,1): s.dot((x,0,0),'circle,fill=bad,inner sep=1.5pt')
    t=np.linspace(0,2*PI,100);z0=-1.65;s.curve(np.stack([R*np.cos(t),R*np.sin(t),z0+0*t],-1),'draw=black!55,line width=.7pt',bias=9)
    for x in (-1,0,1): s.raw(r'\draw[bad!60,densely dotted] (%.3f,%.3f)--(%.3f,%.3f);'%(*s.proj(np.array((x,0,0.)))[0],*s.proj(np.array((x,0,z0)))[0]));s.dot((x,0,z0),'circle,fill=bad,inner sep=1.3pt')
    s.label((R,0,z0),'$X$ の一部','right=3pt',st='font=\\small');s.label((R,.2,.75),'$S$','right=8pt');put(f,s,'spectral',0,0);f.save('spectral')
def torS(w,h,sc,col='#9db9ea',lc='#2456B8'):
    s=Scene(w,h,az=-70,el=38,scale=sc);R=(1.15,.45);s.surf(lambda u,v:((R[0]+R[1]*np.cos(v))*np.cos(u),(R[0]+R[1]*np.cos(v))*np.sin(u),R[1]*np.sin(v)),(0,2*PI),(0,2*PI),col,lines=(np.arange(0,2*PI,PI/6),np.arange(0,2*PI,PI/3),.012,lc));return s
def fib():
    f=Flat(1.);f.raw(r'\draw[draw=black!50,fill=black!4] (0,-1.55) ellipse(6.0 and 1.0);\node[kp] at (4.6,-2.75){底：$b=m^2\in\C$};\fill[bad] (0,-1.55) circle(2pt) node[below=2pt]{$0$};')
    for k,(x,y) in enumerate(((-4.3,-1.5),(-2.5,-1.15),(2.5,-1.15),(4.3,-1.5))):
        f.raw(r'\fill[orb] (%.2f,%.2f) circle(1.6pt);\draw[black!40,densely dotted] (%.2f,%.2f)--(%.2f,%.2f);'%(x,y,x,y,x,y+1.0));put(f,torS(2.3,1.9,.6),'fb%d'%k,x,y+1.75)
    s=Scene(2.9,2.9,az=28,el=20,scale=.45);s.surf(pil,(0,2*PI),(0,PI),PALE,colf=lambda u,v,x,y,z:checker(u,v),amb=.5)
    for a,b in ((0,0),(PI,0),(0,PI),(PI,PI)): s.dot(pil(a,b),'circle,fill=bad,inner sep=1.3pt')
    f.raw(r'\draw[black!40,densely dotted] (0,-1.55)--(0,-.9);');put(f,s,'fbp',0,.55);f.raw(r'\node[kp] at (0,2.3){$b=0$：枕 $X/\{\pm1\}$};\node[kp] at (4.3,1.55){ほかは、どれも $X$};');f.save('fib')
def d4():
    f=Flat(1.)
    s=Scene(3.6,3.6,az=28,el=20,scale=.68);s.surf(pil,(0,2*PI),(0,PI),PALE,colf=lambda u,v,x,y,z:checker(u,v),amb=.5)
    for a,b in ((0,0),(PI,0),(0,PI),(PI,PI)): s.dot(pil(a,b),'circle,fill=bad,inner sep=1.4pt')
    put(f,s,'d4a',0,0);f.raw(r'\draw[ar,black!60] (2.0,0)--(3.0,0) node[midway,above,kp]{角を解消};')
    s=Scene(4.4,4.0,az=25,el=22,scale=1.05);s.surf(sphere(.95),(0,PI),(0,2*PI),'#8fd0b8',amb=.5);v=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])/np.sqrt(3)
    for k,p in enumerate(v): s.surf(sphere(.42,tuple(p*1.37)),(0,PI),(0,2*PI),'#dc8fa0',amb=.5)
    put(f,s,'d4b',5.4,0)
    f.raw(r'\begin{scope}[shift={(10.1,0)}]\foreach \a in {45,135,225,315}{\draw[line width=.8pt] (0,0)--(\a:1.35);\draw[draw=bad,fill=bad!12] (\a:1.35) circle(.3);\node at (\a:1.35){\small$1$};}\draw[draw=quo,fill=quo!15] (0,0) circle(.34);\node at (0,0){\small$2$};\end{scope}\node[kp] at (0,-2.2){$b=0$ のファイバー};\node[kp] at (5.4,-2.2){5 つの球面。どれも自己交点数 $-2$};\node[kp] at (10.1,-2.2){交わり方（$\tilde D_4$）。数は重複度};');f.save('d4')
def prof(t,R=3.,N=3000):
    from scipy.integrate import solve_bvp
    F=lambda r,y:np.vstack([y[1],-y[1]/r+4*(np.exp(2*y[0])-t*t*r*r*np.exp(-2*y[0]))]);r=np.linspace(1e-4,R,N)
    g=np.vstack([.5*np.log(t*np.sqrt(r*r+.3*t**(-2/3))),.5*r/(r*r+.3*t**(-2/3))]);s=solve_bvp(F,lambda a,b:np.array([a[1],b[0]-.5*np.log(t*R)]),r,g,tol=1e-6,max_nodes=40000);assert s.success,s.message;return s.sol
def energy():
    f=Flat(1.);R=1.6;T=(1,6,36);M=None
    for i,t in enumerate(T):
        u=prof(t);d=lambda r:np.exp(2*u(r)[0])-t*t*r*r*np.exp(-2*u(r)[0]);M=d(1e-3)
        s=Scene(4.6,3.0,az=-60,el=26,scale=1.2,center=(0,0,.35));hh=lambda a:np.minimum(d(np.clip(a,1e-3,2.9)),60);sc=.155
        s.surf(lambda a,b:(a*np.cos(b),a*np.sin(b),sc*hh(a)),(0.001,R),(0,2*PI),PALE,colf=lambda U,V,x,y,z:rgb('#eef0f4')+(rgb('#e0862c')-rgb('#eef0f4'))*np.clip(z/.8,0,1)[...,None],lines=(np.arange(.2,1.6,.2),np.arange(0,2*PI,PI/8),.008,'#aaaaaa'),amb=.55)
        put(f,s,'en%d'%i,4.8*i,0);f.raw(r'\node[kp] at (%.2f,-1.6){$t=%d$};'%(4.8*i,t))
        from scipy.integrate import quad;print('t',t,'peak',M,'flux',quad(lambda r:d(r)*r,1e-3,2.9)[0]*2*PI,PI/4)
    f.save('energy')
def bowl():
    f=Flat(1.);f.raw(r'\draw[->,black!60] (-5.0,-.6)--(-5.0,3.6) node[above,kp]{$\int|\varphi|^2$};')
    f.raw(r'\draw[black!45,fill=black!3] (-3.9,3.4) .. controls (-3.4,-.9) and (-1.8,-.9) .. (0,-.9) .. controls (1.8,-.9) and (3.4,-.9) .. (3.9,3.4);\draw[black!45,fill=black!6] (0,3.4) ellipse(3.9 and .5);')
    f.raw(r'\draw[draw=quo,fill=quo!18,line width=.9pt] (0,-.3) ellipse(1.7 and .32);\node at (0,-.3){\small$\cN$};\draw[draw=lev,fill=lev!15,line width=.9pt] (0,1.5) ellipse(1.1 and .24);\node at (0,1.5){\small$\tilde\Sigma$};\draw[ar,bad] (-.45,1.22)--(-.45,.08) node[midway,left,font=\small]{実 $4$ 次元};')
    f.raw(r'\draw[smallar,orb,line width=.8pt] (2.35,1.0) arc[start angle=-30,end angle=200,x radius=.5,y radius=.16];\node[kp,right,align=left,text=orb] at (4.2,.6){$S^1$ の作用\\$\varphi\mapsto e^{i\theta}\varphi$};\draw[smallar,orb!70] (4.15,.7)--(2.9,1.05);\node[kp,right,align=left,text=quo] at (4.2,-.4){$\varphi=0$：第 §5 節の $\cN$};\draw[smallar,quo] (4.15,-.35)--(1.8,-.3);\node[kp,right,align=left,text=lev] at (4.2,1.75){$E=L\oplus Q$、$\varphi:L\to Q\otimes K_X$};\draw[smallar,lev] (4.15,1.72)--(1.2,1.52);'.replace('第 §5 節','§5 '));f.save('bowl')
if __name__=='__main__': run(globals())
