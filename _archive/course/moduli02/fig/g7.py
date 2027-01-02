import sys
from mesh import *; from hyp import *; from g3 import P_
def two(pl=1,pr=1,pn=1,R=.85,r=.34,d=1.28,h=.035,rod=True):
    """種数2。左端・右端・首の太さの比（0 で結節点）"""
    t=np.linspace(0,2*np.pi,260);dip=lambda s,p,w=.55:1-(1-p)*np.exp(-(s/w)**4) if 0 else 1-(1-p)*np.exp(-(np.abs(s)/w)**2)
    a=(t-np.pi+np.pi)%(2*np.pi)-np.pi
    L=np.stack([-d+R*np.cos(t),R*np.sin(t),0*t],-1);Ri=np.stack([d-R*np.cos(t),R*np.sin(t),0*t],-1);sd=((t-np.pi)+np.pi)%(2*np.pi)-np.pi
    c=[(L,r*dip(sd*R,pl)),(Ri,r*dip(sd*R,pr))]
    x=np.linspace(-(d-R),d-R,90);rr=r*.95*dip(x,pn,.33);c.append((np.stack([x,0*x,0*x],-1),rr))
    return tubes(c,k=16 if min(pl,pr,pn)<.3 else 12,h=h)
def theta(p=0,h=.035):
    t=np.linspace(0,2*np.pi,300);D=lambda s,w=.5:1-(1-p)*np.exp(-(np.abs(s)/w)**2);s1=(t+np.pi)%(2*np.pi)-np.pi;s2=(t-np.pi+np.pi)%(2*np.pi)-np.pi
    c=[(np.stack([1.75*np.cos(t),1.0*np.sin(t),0*t],-1),.36*D(s1*1.1)*D(s2*1.1))];y=np.linspace(-1,1,140);c.append((np.stack([0*y,y,0*y],-1),.36*D(y)));return tubes(c,k=16,h=h)
def both(V,F): return V,F
def parts(f,s,V,F,col=SKY): s.mesh(V,F,col,amb=.5)
def allc(curves): pass
def pinch():
    f=Flat(1.);P=[1,.45,.16,0]
    for row in range(2):
        for k,p in enumerate(P):
            V,F=two(*((p,1,1) if row==0 else (1,1,p)));s=Scene(3.9,2.5,az=-74,el=40,scale=.72,dpi=420);s.mesh(V,F,SKY,amb=.5)
            pt=(-1.28-.85,0,0) if row==0 else (0,0,0)
            if p>0:
                q=circle(pt,.34*p*1.0,(0,1,0) if row==0 else (1,0,0),N=80);s.curve(q,'draw=bad,line width=1pt',bias=.1)
            else: s.dot(pt,'circle,fill=bad,inner sep=1.5pt')
            s.image('pin%d%d.png'%(row,k));f.raw(r'\begin{scope}[shift={(%.2f,%.2f)}]\node[inner sep=0] at (0,0){\includegraphics[width=3.9cm]{fig/pin%d%d.png}};'%(3.95*k,-2.35*row,row,k)+'\n'.join(s.tz)+r'\end{scope}')
    for k,l in enumerate((r'$\ell$ が大きい','','','$\\ell=0$')):
        if l: f.raw(r'\node[kp] at (%.2f,-3.75){%s};'%(3.95*k,l))
    f.raw(r'\draw[ar,bad] (1.3,-3.75)--(10.4,-3.75) node[midway,below,kp,text=bad]{赤い測地線の長さ $\ell$ を縮める};');f.save('pinch')
def strat():
    f=Flat(1.);N={'a':(two(1,1,1,h=.045),0),'b':(two(0,1,1,h=.045),0),'c':(two(1,1,0,h=.045),0),'d':(two(0,0,1,h=.045),0),'e':(two(1,0,0,h=.045),0),'f':(theta(0,h=.045),0),'g':(two(0,0,0,h=.045),0)}
    pts={'a':[],'b':[-1],'c':[0],'d':[-1,1],'e':[0,1],'f':[-2,0,2],'g':[-1,0,1]};X={-1:-2.13,0:0,1:2.13,-2:-1.75,2:1.75}
    pos={'a':(0,0),'b':(-3.6,-2.9),'c':(3.6,-2.9),'d':(-3.6,-5.8),'e':(3.6,-5.8),'f':(-3.6,-8.7),'g':(3.6,-8.7)}
    gr={'a':[],'b':1,'c':1}
    for a,b in (('a','b'),('a','c'),('b','d'),('b','e'),('c','e'),('d','f'),('d','g'),('e','g')):
        p,q=map(np.array,(pos[a],pos[b]));d=q-p;f.raw(r'\draw[ar,black!50] (%.3f,%.3f)--(%.3f,%.3f);'%(*(p+[0 if abs(d[0])<1 else np.sign(d[0])*.9,-.85]),*(q+[0 if abs(d[0])<1 else -np.sign(d[0])*.9,.95])))
    for n,((V,F),_) in N.items():
        s=Scene(3.6,2.1,az=-74,el=42,scale=.66,dpi=420);s.mesh(V,F,SKY,amb=.5)
        for k in pts[n]: s.dot((X[k],0,0),'circle,fill=bad,inner sep=1.4pt')
        s.image('st%s.png'%n);f.raw(r'\begin{scope}[shift={(%.2f,%.2f)}]\node[inner sep=0] at (0,0){\includegraphics[width=3.6cm]{fig/st%s.png}};'%(*pos[n],n)+'\n'.join(s.tz)+r'\end{scope}')
    # グラフ
    v=lambda x,y,g:r'\node[circle,draw=black!70,fill=white,inner sep=1pt,font=\scriptsize,minimum size=3.6mm] at (%.2f,%.2f){$%d$};'%(x,y,g)
    def G(c,body): f.raw(r'\begin{scope}[shift={(%.2f,%.2f)},line width=.6pt]%s\end{scope}'%(*c,body))
    lo=lambda x,y,s:r'\draw[bad] (%.2f,%.2f) circle (.24);'%(x+.3*s,y)
    G((2.5,0),v(0,0,2));G((-6.2,-2.9),lo(0,0,-1)+v(0,0,1));G((6.0,-2.9),r'\draw[bad] (0,0)--(.8,0);'+v(0,0,1)+v(.8,0,1));G((-6.3,-5.8),lo(0,0,-1)+lo(0,0,1)+v(0,0,0));G((6.0,-5.8),r'\draw[bad] (0,0)--(.8,0);'+lo(.8,0,1)+v(0,0,1)+v(.8,0,0))
    G((-6.7,-8.7),r'\draw[bad] (0,0)--(.9,0);\draw[bad] (0,0) to[bend left=50] (.9,0);\draw[bad] (0,0) to[bend right=50] (.9,0);'+v(0,0,0)+v(.9,0,0));G((6.2,-8.7),r'\draw[bad] (0,0)--(.7,0);'+lo(.7,0,1)+lo(0,0,-1)+v(0,0,0)+v(.7,0,0))
    for k,y in enumerate((0,-2.9,-5.8,-8.7)): f.raw(r'\node[kp] at (0,%.2f){%s};'%(y if k else 1.2,['結節点なし（実 6 次元）','結節点 1 個\\\\（4 次元）','結節点 2 個\\\\（2 次元）','結節点 3 個\\\\（0 次元）'][k]))
    f.save('strat')
def corner():
    f=Flat(1.)
    f.raw(r'\fill[quo!7] (0,0)--(-2.6,2.6)--(2.6,2.6)--cycle;\fill[quo!25] (0,0)--(0,2.6)--(1.3,2.6)--cycle;')
    for k in range(-2,3): f.raw(r'\draw[quo!60] (0,0)--(%.2f,2.6);'%(k*1.3))
    f.raw(r'\draw[->] (-2.8,0)--(2.9,0) node[right]{$\tau$};\draw[->] (0,0)--(0,3.1) node[above]{$\ell$};\fill[bad] (0,0) circle (1.8pt);\draw[orbl,smallar] (.3,1.6) to[bend left=25] (1.1,1.6);\node[kp,text=bad] at (0,-.4){$\ell=0$ では、$\tau$ が意味を失う};')
    f.raw(r'\draw[ar] (3.3,1.4)--(4.5,1.4) node[midway,above,kp]{Dehn ねじり\\で割る};')
    s=Scene(3.6,3.6,az=20,el=16,scale=1.1,center=(0,0,1.2),dpi=420);s.surf(lambda u,v:(.42*v*np.cos(u),.42*v*np.sin(u),v),(0,2*np.pi),(0,2.6),GRN,amb=.5,lines=([0.],[],.03,'#15795F'));s.dot((0,0,0),'circle,fill=bad,inner sep=1.4pt');s.image('corn.png')
    f.raw(r'\begin{scope}[shift={(6.5,1.35)}]\node[inner sep=0] at (0,0){\includegraphics[width=3.6cm]{fig/corn.png}};'+'\n'.join(s.tz)+r'\end{scope}\draw[ar] (8.4,1.4)--(9.3,1.4);')
    f.raw(r'\filldraw[draw=quo,fill=quo!12,line width=.8pt] (11.2,1.35) circle (1.5);\foreach \r in {.35,.7,1.05}\draw[quo!60] (11.2,1.35) circle (\r);\fill[bad] (11.2,1.35) circle (1.8pt) node[below right,text=bad]{$t=0$};\draw[orbl,smallar] ($(11.2,1.35)+(20:1.25)$) arc (20:110:1.25);\node[kp] at (11.2,-.55){$|t|=e^{-2\pi^2/\ell}$、$\arg t=2\pi\tau/\ell$};');f.save('corner')
def metricg():
    f=Flat(1.);S=.42;f.raw(r'\draw[->] (0,0)--(10.3,0) node[right]{$s=\log\frac1{|x|}$};\draw[->] (0,0)--(0,3.4) node[above]{円周の長さ};')
    for L,c in ((6,'orb'),(12,'quo'),(24,'lev')):
        s=np.linspace(.15,L-.15,400);y=2*np.pi*(np.pi/L)/np.sin(np.pi*s/L);m=(y*.3<3.3)&(s*S<10);f.raw(r'\draw[%s,line width=1pt] '%c+P_(s[m]*S+1j*y[m]*.3)+';')
        if L<24: f.raw(r'\draw[%s,densely dashed] (%.3f,0)--(%.3f,3.2);\fill[%s] (%.3f,%.3f) circle (1.5pt);'%(c,L*S,L*S,c,L/2*S,2*np.pi**2/L*.3))
        else: f.raw(r'\fill[%s] (%.3f,%.3f) circle (1.5pt);'%(c,L/2*S,2*np.pi**2/L*.3))
    s=np.linspace(.5,24,300);y=2*np.pi/s;m=(y*.3<3.3)&(s*S<10);f.raw(r'\draw[bad,line width=1pt,densely dashed] '+P_(s[m]*S+1j*y[m]*.3)+';')
    for L,c,x,yy in ((6,'orb',1.3,1.3),(12,'quo',3.05,.85),(24,'lev',6.6,.55)): f.raw(r'\node[text=%s,font=\scriptsize] at (%.2f,%.2f){$L=%d$};'%(c,x,yy,L))
    f.raw(r'\node[text=bad,font=\scriptsize] at (9.3,-.28){赤い破線：$L=\infty$（尖点）};');f.save('metricg')
def plumb():
    f=Flat(1.)
    for k,t in enumerate((.5,.12,0.)):
        s=Scene(3.6,3.9,az=24,el=14,scale=1.05,dpi=420);a=np.sqrt(t)
        g=lambda u,v:(np.sqrt(v*v*.55+2*t*.55)*np.cos(u),np.sqrt(v*v*.55+2*t*.55)*np.sin(u),v)
        up=lambda U,V,x,y,z:np.where((z>0)[...,None],rgb('#a8c4ee'),rgb('#f2b98a'))
        if t>0: s.surf(g,(0,2*np.pi),(-1.5,1.5),SKY,colf=up,amb=.5)
        else:
            for r in ((1e-3,1.5),(-1.5,-1e-3)): s.surf(g,(0,2*np.pi),r,SKY,colf=up,amb=.5)
        u=np.linspace(0,2*np.pi,200)
        if t>0: s.curve(np.stack(g(u,0*u),-1)*1.003,'badl,line width=1.1pt')
        else: s.dot((0,0,0),'circle,fill=bad,inner sep=1.6pt')
        s.label((0,0,1.5),'$x$','above=11pt,text=orb');s.label((0,0,-1.5),'$y$','below=11pt,text=lev');s.image('plu%d.png'%k)
        f.raw(r'\begin{scope}[shift={(%.2f,0)}]\node[inner sep=0] at (0,0){\includegraphics[width=3.6cm]{fig/plu%d.png}};'%(3.5*k,k)+'\n'.join(s.tz)+r'\node[kp] at (0,-2.55){%s};\end{scope}'%['$xy=t$','$|t|$ が小さい','$xy=0$'][k])
    f.save('plumb')
def pencil():
    from skimage.measure import find_contours
    # 実 3 次曲線のペンシル：y^2 = x^3 -3x + s*? … F0=y^2-x^3+3x, F1=1 → 無限遠に底点が集まるので、別の例：
    F0=lambda x,y:(x-1.)*(x+1.)*(x-.1)-.0;F1=lambda x,y:(y-1.)*(y+1.)*(y+.25)
    n=900;X,Y=np.meshgrid(np.linspace(-2,2,n),np.linspace(-2,2,n));A,B=F0(X,Y),F1(X,Y);f=Flat(1.);S=1.3
    import itertools
    cx=[r.real for r in np.roots([3,-.2,-1])];cy=[r.real for r in np.roots([3,.5,-1])];sing=[(-F0(x,0)/F1(0,y),x,y) for x in cx for y in cy];print(sing)
    for s in (-2.6,-.45,0.35,2.2):
        for c in find_contours(A+s*B,0): f.raw(r'\draw[orb!55,line width=.5pt] '+P_(((c[:,1]/(n-1)*4-2)+1j*(c[:,0]/(n-1)*4-2))[::4],0,S)+';')
    for i,(s,x,y) in enumerate(sing):
        for c in find_contours(A+s*B,0): f.raw(r'\draw[%s,line width=.8pt] '%['lev','quo','pur','black!70'][i]+P_(((c[:,1]/(n-1)*4-2)+1j*(c[:,0]/(n-1)*4-2))[::4],0,S)+';')
    for i,(s,x,y) in enumerate(sing): f.raw(r'\fill[bad] (%.3f,%.3f) circle (1.9pt);'%(S*x,S*y))
    for a in (1,-1,.1):
        for b in (1,-1,-.25): f.raw(r'\filldraw[draw=black,fill=white] (%.3f,%.3f) circle (1.6pt);'%(S*a,S*b))
    f.save('pencil')
def bubble():
    f=Flat(1.)
    def sph(o,R,n,pts,lab=None,w=3.0):
        s=Scene(w,w,az=-80,el=16,scale=1.,dpi=420);s.surf(sphere(R),(0,np.pi),(0,2*np.pi),SKY,amb=.5,spec=.15);s.image(n+'.png');f.raw(r'\node[inner sep=0] at (%.3f,%.3f){\includegraphics[width=%.2fcm]{fig/%s.png}};'%(*o,w,n))
    sph((0,0),1.1,'bu0',[]);sph((5.3,0),1.1,'bu1',[]);sph((11.0,-.35),1.0,'bu2',[]);sph((11.0,1.25),.6,'bu3',[],w=1.8)
    d=lambda x,y,c='bad':r'\fill[%s] (%.3f,%.3f) circle (1.9pt);'%(c,x,y)
    f.raw(d(-.55,-.35)+d(.6,-.3)+d(-.3,.55,'orb')+d(.35,.6,'orb')+r'\draw[orbl,smallar] (-.2,.57)--(.0,.62);\draw[orbl,smallar] (.27,.62)--(.07,.64);')
    f.raw(d(4.75,-.35)+d(5.9,-.3)+d(5.27,.66,'orb')+d(5.38,.67,'orb')+r'\draw[lev] (5.33,.67) circle (.2);\draw[ar] (1.5,0)--(3.8,0);\draw[ar] (6.8,0)--(9.2,0) node[midway,above,kp]{丸の中を\\拡大する};')
    f.raw(d(10.5,-.75)+d(11.55,-.7)+d(10.75,1.45,'orb')+d(11.25,1.4,'orb')+r'\fill[black] (11.0,.655) circle (1.9pt);\node[kp] at (0,-1.6){4 点の球面};\node[kp] at (5.3,-1.6){2 点がぶつかりそうになる};\node[kp] at (11.0,-1.75){球面が 2 つ。どちらにも特別な点が 3 個};');f.save('bubble')
def teardrop():
    N,M=120,360;u=np.linspace(0,1,N);s_=np.linspace(0,1,M);uu,ss=np.meshgrid(u,s_,indexing='ij');yb=np.sqrt(1-(uu/2)**2);b=1.25*np.log(yb)
    pz=b+(2.3-b)*ss;wd=.95*(1-ss)**1.15;px=(uu-.5)*wd*1.6;v=np.clip(ss/.18,0,1);th=.62*wd*np.sqrt(np.clip(uu*(1-uu),0,1))*np.sqrt(v*(2-v))
    idx=np.arange(N*M).reshape(N,M);q=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4);T=np.vstack([q[:,[0,1,2]],q[:,[0,2,3]]])
    s=Scene(3.4,4.3,az=-68,el=12,scale=1.45,center=(0,0,1.0),dpi=420)
    for sg in (1,-1): s.mesh(np.stack([px,sg*th,pz],-1).reshape(-1,3),T,GRN if sg<0 else '#57b596',amb=.5)
    for i in (0,N-1): s.curve(np.stack([px[i],0*px[i],pz[i]],-1),'quol',bias=.3)
    s.curve(np.stack([px[:,0],0*px[:,0],pz[:,0]],-1),'quol',bias=.3)
    for i,l,pos in ((0,'正方形','below left'),(N-1,'正三角形 2 枚','below right')): s.dot((px[i,0],0,pz[i,0]),'circle,fill=bad,inner sep=1.3pt');s.label((px[i,0],0,pz[i,0]),l,pos,0,0,'kp,text=bad')
    s.dot((0,0,2.3),'circle,fill=bad,inner sep=1.7pt');s.label((0,0,2.3),'結節点をもつ曲線','right,xshift=3pt',0,0,'kp,text=bad');s.save('teardrop')
def ends():
    f=Flat(1.);t=np.radians(np.linspace(0,360,721));an=np.radians([90,212,328]);r=np.zeros_like(t)
    r=1.55+0*t
    for a in an: d=np.abs((t-a+np.pi)%(2*np.pi)-np.pi);r+=2.0*np.exp(-d/.085)+.25*np.exp(-(d/.3)**2)
    f.raw(r'\filldraw[draw=quo,fill=quo!10,line width=.9pt] '+P_(r[::2]*np.exp(1j*t[::2]))+'--cycle;')
    th=[np.minimum(r,1.75)];f.raw(r'\draw[orb,densely dashed,line width=.7pt] (0,0) circle (1.93);\node[kp] at (0,-.1){太い部分\\（コンパクト）};')
    for k,(a,n) in enumerate(zip(an,('pin12','pin02','stg'))):
        p=(3.9)*np.exp(1j*a);q=5.0*np.exp(1j*a);q=complex(q.real*.98,q.imag*.92);f.raw(r'\fill[bad] (%.3f,%.3f) circle (1.9pt);\node[inner sep=0] at (%.3f,%.3f){\includegraphics[width=3.0cm]{fig/%s.png}};'%(p.real,p.imag,q.real*(1.18 if k else 1),q.imag+(0 if k else -.05),n))
    f.save('ends')
if __name__=='__main__':
    for a in sys.argv[1:]: globals()[a]()
