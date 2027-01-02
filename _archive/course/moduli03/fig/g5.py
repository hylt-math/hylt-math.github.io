from common3 import *
from g3 import pil,checker,PI
def jump():
    f=Flat(1.)
    f.raw(r'\draw[orbl,line width=1.4pt] (-5.2,0)--(-.16,0) (.16,0)--(5.2,0);\fill[bad] (0,0) circle(2.6pt);\node[below=5pt] at (0,0){$t=0$};\node[right] at (5.25,0){$t$};')
    for x in (-4.1,-2.3,2.3,4.1):
        f.raw(r'\draw[orb,line width=.8pt,fill=orb!8] (%.2f,1.15) ellipse(.62 and .42);\draw[orb] (%.2f,1.15) node{\small$\cO\oplus\cO$};\draw[black!35] (%.2f,.1)--(%.2f,.7);'%(x,x,x,x))
    f.raw(r'\draw[bad,line width=.9pt,fill=bad!8] (0,1.15) ellipse(1.18 and .46);\node[text=bad] at (0,1.15){\small$\cO(1)\oplus\cO(-1)$};\draw[black!35] (0,.1)--(0,.7);\node[kp] at (-3.1,-.45){どれも互いに同型};\node[kp] at (3.1,-.45){どれも互いに同型};');f.save('jump')
def hn():
    f=Flat(1.)
    f.raw(r'\begin{scope}[x=1.15cm,y=.62cm]\draw[->,black!60] (0,0)--(4.4,0) node[right]{階数};\draw[->,black!60] (0,-1.3)--(0,4.3) node[above]{次数};\fill[bad!12] (0,0)--(1,3)--(3,4)--(4,1)--cycle;\draw[badl,line width=1.2pt] (0,0)--(1,3)--(3,4)--(4,1);\draw[black!50,densely dashed] (0,0)--(4,1);')
    for x,y in ((1,1),(1,0),(1,-1),(2,1),(2,2),(2,0),(3,2),(3,1),(2,3),(3,0),(1,2)): f.raw(r'\fill[orb] (%d,%d) circle(1.5pt);'%(x,y))
    for x,y,t,p in ((1,3,'$E_1$','above'),(3,4,'$E_2$','above'),(4,1,'$E$','right')): f.raw(r'\fill[bad] (%d,%d) circle(2.2pt) node[%s]{\small %s};'%(x,y,p,t))
    f.raw(r'\node[kp] at (2.1,-2.0){不安定な束};\end{scope}')
    f.raw(r'\begin{scope}[shift={(7.2,0)},x=1.15cm,y=.62cm]\draw[->,black!60] (0,0)--(4.4,0) node[right]{階数};\draw[->,black!60] (0,-1.3)--(0,4.3) node[above]{次数};\draw[quol,line width=1.2pt] (0,0)--(4,1);')
    for x,y in ((1,0),(1,-1),(2,0),(2,-1),(3,0),(3,-1)): f.raw(r'\fill[orb] (%d,%d) circle(1.5pt);'%(x,y))
    f.raw(r'\fill[quo] (4,1) circle(2.2pt) node[right]{\small $E$};\node[kp] at (2.1,-2.0){安定な束。部分束は、線分の下だけ};\end{scope}');f.save('hn')
def bars():
    f=Flat(1.)
    for k,(x,q,t) in enumerate(((0,1.0,r'$\beta=0$'),(4.3,.55,r'$\beta$ が小さい'),(8.6,0.,r'$\frac1{2\pi}|\beta|^2=q$'))):
        f.raw(r'\draw[black!45,densely dashed] (%.2f,0)--(%.2f,0);'%(x-1.45,x+1.45))
        f.raw(r'\draw[bad,line width=5pt] (%.2f,%.2f)--(%.2f,%.2f);\draw[orb,line width=5pt] (%.2f,%.2f)--(%.2f,%.2f);'%(x-1.15,-q,x-.15,-q,x+.15,q,x+1.15,q))
        if k<2:
            f.raw(r'\node[below=4pt,text=bad] at (%.2f,%.2f){\small$L$};\node[above=4pt,text=orb] at (%.2f,%.2f){\small$Q$};'%(x-.65,-q,x+.65,q))
        else: f.raw(r'\node[below=4pt,text=bad] at (%.2f,0){\small$L$};\node[above=4pt,text=orb] at (%.2f,0){\small$Q$};'%(x-.65,x+.65))
        if k==0: f.raw(r'\draw[<->,black!60] (%.2f,0)--(%.2f,%.2f) node[midway,right]{\small$q$};\draw[<->,black!60] (%.2f,0)--(%.2f,%.2f) node[midway,left]{\small$-q$};'%(x+1.25,x+1.25,q,x-1.25,x-1.25,-q))
        if k==1: f.raw(r'\draw[levl,ar] (%.2f,%.2f) to[out=-120,in=60] node[pos=.22,left=2pt]{\small$\beta$} (%.2f,%.2f);\draw[smallar,lev] (%.2f,%.2f)--+(0,-.35);\draw[smallar,lev] (%.2f,%.2f)--+(0,.35);'%(x+.5,q-.12,x-.5,-q+.12,x+1.0,q-.1,x-1.0,-q+.1))
        f.raw(r'\node[kp] at (%.2f,-1.75){%s};'%(x,t))
    f.raw(r'\node[kp,left] at (-1.5,0){平均};');f.save('bars')
def valley():
    f=Flat(1.);s=Scene(8.2,5.2,az=-62,el=42,scale=2.3,center=(0,0,.35));h=lambda r:(1-r*r)**2*.95
    c=lambda U,V,x,y,z:rgb('#d8efe4')+(rgb('#efb27c')-rgb('#d8efe4'))*np.clip(z/.95,0,1)[...,None]
    s.surf(lambda r,t:(r*np.cos(t),r*np.sin(t),h(r)),(0.001,1.24),(0,2*PI),PALE,colf=c,lines=(np.arange(.2,1.3,.2),np.arange(0,2*PI,PI/8),.008,'#9a9a9a'),amb=.55)
    t=np.linspace(0,2*PI,200);s.curve(np.stack([np.cos(t),np.sin(t),0*t+.012],-1),'draw=quo,line width=1.6pt',bias=.05)
    r=np.linspace(.0,.97,60);a=-1.1+.9*r;s.curve(np.stack([r*np.cos(a),r*np.sin(a),h(r)+.014],-1),'draw=orb,line width=1.3pt',tip='-{Stealth[length=2.2mm,width=1.7mm]}',bias=.08)
    s.dot((0,0,.965),'circle,fill=bad,inner sep=1.9pt');q0=s.proj(np.array((0,0,.965)))[0];s.raw(r'\draw[smallar,bad] (-4.3,1.6)--(%.2f,%.2f);\node[left,font=\small,text=bad,align=right] at (-4.3,1.6){$L\oplus Q$\\（高さ $q^2$）};'%(q0[0]-.1,q0[1]+.03))
    for P,x,y,t,c in (((.5*np.cos(-.65),.5*np.sin(-.65),h(.5)),4.3,1.0,r'$E$ の軌道は、\\ここから下る','orb'),((np.cos(-.25),np.sin(-.25),0),4.3,-.9,r'谷：曲率が一定','quo')):
        q=s.proj(np.array(P,float))[0];s.raw(r'\draw[smallar,%s] (%.2f,%.2f)--(%.2f,%.2f);\node[right,font=\small\sffamily,text=%s,align=left] at (%.2f,%.2f){%s};'%(c,x,y,q[0]+.06,q[1]+.03,c,x,y,t))
    put(f,s,'valley',0,0);f.save('valley')
def wp(z):
    q=np.exp(-2*PI);w=np.exp(2j*PI*z);s=1/12+sum(q**n*w/(1-q**n*w)**2 for n in range(-8,9))-2*sum(n and q**n/(1-q**n)**2 for n in range(1,8));return -(2*PI)**2*s
E1=abs(wp(.5+0j))
def torusns():
    f=Flat(1.);S=2.7;n=6
    def sq(u,v): return checker(u*2*PI,v*2*PI)
    m=360;g=(np.arange(m)+.5)/m;U,V=np.meshgrid(g,g);png(sq(U,V)[::-1],'nssq.png');img(f,-5.0,0,'nssq.png',S);f.raw(r'\draw[black!60] (%.2f,%.2f) rectangle +(%.2f,%.2f);'%(-5-S/2,-S/2,S,S))
    for i in range(3):
        for j in range(3): f.raw(r'\fill[bad] (%.2f,%.2f) circle(1.7pt);'%(-5-S/2+i*S/2,-S/2+j*S/2))
    s=Scene(4.0,3.9,az=28,el=20,scale=.68);s.surf(pil,(0,2*PI),(0,PI),PALE,colf=lambda u,v,x,y,z:checker(u,v),amb=.5)
    for a,b in ((0,0),(PI,0),(0,PI),(PI,PI)): s.dot(pil(a,b),'circle,fill=bad,inner sep=1.4pt')
    put(f,s,'nspil',-.4,0)
    s=Scene(3.9,3.9,az=35,el=28,scale=1.7)
    def sp(u,v):
        z=u+1j*v;w=wp(z)/E1;d=1+np.abs(w)**2;return 2*w.real/d,2*w.imag/d,(np.abs(w)**2-1)/d
    s.surf(sp,(1e-5,1-1e-5),(1e-5,.5),PALE,colf=lambda u,v,x,y,z:sq(u,v),amb=.52)
    for P in ((0,0,1),(0,0,-1),(1,0,0),(-1,0,0)): s.dot(P,'circle,fill=bad,inner sep=1.4pt')  if s.vis(np.array([P],float)*1.0,.2)[0] else None
    put(f,s,'nssph',4.5,0)
    f.raw(r'\draw[ar,black!60] (-3.45,0)--(-2.35,0);\draw[<->,black!60] (1.55,0)--(2.6,0) node[midway,above,kp]{同じ空間};\node[kp] at (-5,-1.9){トーラス（$L$ の全体）};\node[kp] at (-.4,-2.2){行列の組の顔：枕};\node[kp] at (4.5,-2.2){正則束の顔：$X/\{\pm1\}=\CP^1$};');f.save('torusns')
def strata():
    f=Flat(1.);f.raw(r'\draw[->,black!60] (-4.6,-.5)--(-4.6,5.0) node[above,kp]{曲率の 2 乗};')
    L=[(0,r'安定な束（曲率が一定）','quo',r'$\cN$'),(1.55,r'$L\oplus Q$、次数 $(1,0)$','lev',r'$\mathrm{Jac}$'),(3.15,r'$L\oplus Q$、次数 $(2,-1)$','lev',r'$\mathrm{Jac}$')]
    for k,(y,t,c,l) in enumerate(L):
        w=4.0-.55*k;f.raw(r'\draw[draw=%s,fill=%s!12,rounded corners=3pt] (%.2f,%.2f) rectangle (%.2f,%.2f);\node at (0,%.2f){%s};\node[kp,right,align=left] at (3.7,%.2f){%s};'%(c,c,-w+.8,y-.3,w-.8,y+.3,y,l,y,t))
        if k: f.raw(r'\draw[ar,bad] (-.8,%.2f)--(-.8,%.2f) node[midway,right,font=\small]{下る方向：複素 $%s$ 次元};'%(y-.34,L[k-1][0]+.36,['','g','g+2'][k]))
    f.raw(r'\node at (0,4.35){$\vdots$};');f.save('strata')
def betti():
    f=Flat(1.);A=[1,0,1,4,2,4,8,8];B=[0,0,0,0,1,4,7,8];w=.34
    f.raw(r'\draw[black!60] (-.5,0)--(9.3,0);')
    for n,(a,b) in enumerate(zip(A,B)):
        for k in range(a): c='quo' if k<a-b else 'lev';x=n*1.2;f.raw(r'\draw[%s,fill=%s!%d] (%.2f,%.2f) rectangle +(%.2f,%.2f);'%(c,c,45 if c=='quo' else 14,x-w/2,.06+k*(w+.05),w,w))
        f.raw(r'\node[below] at (%.2f,-.02){$%s$};\node[below=12pt,text=quo] at (%.2f,-.02){$%d$};'%(n*1.2,'1' if n==0 else ('t' if n==1 else 't^%d'%n),n*1.2,a-b))
    f.raw(r'\node[kp,text=quo,left] at (-.6,-.72){残り};\node[kp,right,align=left] at (.1,2.75){\textcolor{lev}{橙}：不安定な束の層が\\受けもつ分};');f.save('betti')
if __name__=='__main__': run(globals())
