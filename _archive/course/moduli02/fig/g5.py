import sys
from mesh import *; from hyp import *; from g3 import P_
def qc():
    c=[(.3+.25j,.55,.34),(-.45-.3j,-.45j,.32),(-.3+.55j,.3-.2j,.25)]
    def w(z): return z+sum(a*np.exp(-np.abs(z-p)**2/s**2)*(z-p)*.0+a*1.15*s*np.exp(-np.abs(z-p)**2/s**2)*np.conj(z-p)/s for p,a,s in c)
    return w
def dw(w,z,h=1e-5):
    wx=(w(z+h)-w(z-h))/(2*h);wy=(w(z+1j*h)-w(z-1j*h))/(2*h);return (wx-1j*wy)/2,(wx+1j*wy)/2
def ellfield():
    w=qc();f=Flat(1.);S=1.95;N=np.arange(-.9,.91,.225);t=np.linspace(0,2*np.pi,24);mx=0
    for k in range(3):
        o=complex(5.1*k,0)
        for a in N:
            l=np.linspace(-1,1,60)
            for L in (a+1j*l,l+1j*a): f.raw(r'\draw[black!22,line width=.35pt] '+P_(w(L) if k==2 else L,o,S)+';')
        for a in N[:-1]+.1125:
            for b in N[:-1]+.1125:
                z=a+1j*b;p,q=dw(w,np.array(z));mu=q/p;mx=max(mx,abs(mu));r=.066
                # |dz+mu dz̄|=r の楕円
                u=r*np.exp(1j*t);d=(u-mu*np.conj(u))/(1-abs(mu)**2)
                if k==0: C=z+u
                elif k==1: C=z+d*np.sqrt(1-abs(mu)**2)
                else: C=w(z)+p*u*np.sqrt(1-abs(mu)**2)
                f.raw(r'\filldraw[draw=%s,fill=%s,line width=.5pt] '%(('orb','orb!12') if k!=1 else ('lev','lev!14'))+P_(C,o,S)+'--cycle;')
        f.raw(r'\node[kp] at (%.2f,-2.35){%s};'%(o.real,['もとの複素構造',r'$|\dd z+\varphi\,\dd\bar z|$ が一定','座標 $w$ で見る'][k]))
    f.raw(r'\draw[ar] (2.2,0)--(2.9,0) node[midway,above,kp]{$\varphi$};\draw[ar] (7.3,0)--(8.0,0) node[midway,above,kp]{$w$};');print('max mu',mx);f.save('ellfield')
def schiffer():
    f=Flat(1.);R=1.25;e=.28;t=np.linspace(0,2*np.pi,90)
    f.raw(r'\fill[orb!9] (-2.1,-1.9) rectangle (2.1,1.9);\filldraw[fill=white,draw=orb,line width=.8pt] (0,0) circle (1.25);')
    for a in np.arange(0,2*np.pi,np.pi/8):
        z=R*np.exp(1j*a);v=e*R*R/z*.9;f.raw(r'\draw[lev,smallar,line width=.7pt] (%.3f,%.3f)--(%.3f,%.3f);'%(z.real,z.imag,(z+v).real,(z+v).imag))
    f.raw(r'\node[text=lev] at (0,0){$\varepsilon\,\dfrac1z\,\pa_z$};\node[kp] at (0,-2.3){円板を抜いた曲面と、縁の上のずらし};')
    f.raw(r'\filldraw[fill=quo!10,draw=quo,line width=.8pt] (5.2,0) circle (1.25);')
    for r in (.4,.8): f.raw(r'\draw[quo!50,line width=.4pt] (5.2,0) circle (%.2f);'%(r*R))
    f.raw(r'\node[kp] at (5.2,-2.3){円板 $|z|\le1$};\draw[ar] (3.8,0) -- (2.3,0) node[midway,above,kp]{貼り方を\\変える};\draw[ar] (6.8,0)--(7.9,0);')
    o=10.3+0j;C=R*(np.exp(1j*t)+e*np.exp(-1j*t));f.raw(r'\fill[orb!9] (8.2,-1.9) rectangle (12.4,1.9);\filldraw[fill=quo!10,draw=orb,line width=.8pt] '+P_(C,o)+'--cycle;')
    f.raw(r'\node[kp] at (10.3,-2.45){縁は楕円 $z+\varepsilon/z$ に移る。\\中には円板が貼られる};');f.save('schiffer')
def shear():
    f=Flat(1.);R=1.7;ph=.35*np.exp(1j*2.2)
    def par(o,t1,tau,c,lab):
        q=[0,t1,t1+tau,tau];m=sum(q)/4;f.raw(r'\filldraw[draw=%s,fill=%s,line width=.8pt] '%c+P_([p-m for p in q],o,1.35)+'--cycle;')
        for s in (1/3,2/3):
            f.raw(r'\draw[black!30,line width=.4pt] '+P_([s*t1-m,s*t1+tau-m],o,1.35)+';\\draw[black!30,line width=.4pt] '.replace('\\\\','\\')+P_([s*tau-m,s*tau+t1-m],o,1.35)+';')
        u=.3*np.exp(1j*np.linspace(0,2*np.pi,40));k=(t1,tau);zc=(k[0]+k[1])/2
        return m
    par(0j,1+0j,1j,('black!70','black!3'),'');F=lambda z:z+ph*np.conj(z);par(3.6+0j,F(1+0j),F(1j),('lev','lev!10'),'')
    c=np.exp(1j*np.linspace(0,2*np.pi,60))*.3;f.raw(r'\draw[orb,line width=.8pt] '+P_(c,0j,1.35)+';');f.raw(r'\draw[orb,line width=.8pt] '+P_(F(c),3.6+0j,1.35)+';')
    f.raw(r'\draw[ar] (1.1,0)--(2.2,0) node[midway,above,kp]{$z+\varphi\bar z$};\node[kp] at (0,-1.5){$\tau=i$};\node[kp] at (3.6,-1.5){$\tau(\varphi)$};')
    o=7.6+0j;f.raw(r'\filldraw[draw=black!70,fill=lev!7] (7.6,0) circle (1.7);');T=lambda p:(1j-1j*p)/(1+p)
    o2=12.0-1.7j;S=.8
    f.raw(r'\fill[quo!8] (10.0,-1.7) rectangle (14.0,1.9);\draw (10.0,-1.7)--(14.0,-1.7);')
    th=np.linspace(0,2*np.pi,160)
    for r in (.25,.5,.75):
        f.raw(r'\draw[orb!70,line width=.5pt] '+P_(r*np.exp(1j*th),o,R)+';');g=T(r*np.exp(1j*th));g=g[(abs(g.real)<2.45)&(g.imag<4.45)] if r>.6 else g
        # 切れ目で分ける
        seg=[[g[0]]]
        for a,b in zip(g[:-1],g[1:]):
            if abs(b-a)>.6: seg.append([])
            seg[-1].append(b)
        for q in seg:
            if len(q)>2: f.raw(r'\draw[orb!70,line width=.5pt] '+P_(q,o2,S)+';')
    for a in np.arange(0,np.pi*2,np.pi/4):
        q=np.linspace(0,.999,60)*np.exp(1j*a);f.raw(r'\draw[black!40,line width=.4pt] '+P_(q,o,R)+';');g=T(q);g=g[(abs(g.real)<2.45)&(g.imag<4.45)];f.raw(r'\draw[black!40,line width=.4pt] '+P_(g,o2,S)+';')
    p=o+R*ph;g=o2+S*T(ph);f.raw(r'\fill[lev] (%.3f,%.3f) circle (1.8pt);\fill[lev] (%.3f,%.3f) circle (1.8pt);\fill (7.6,0) circle (1.3pt);\fill (%.3f,%.3f) circle (1.3pt) node[below right,inner sep=1pt]{$i$};'%(p.real,p.imag,g.real,g.imag,(o2+S*1j).real,(o2+S*1j).imag))
    f.raw(r'\draw[ar] (9.45,0)--(9.95,0);\node[kp] at (7.6,-2.05){$|\varphi|<1$};\node[kp] at (12.0,-2.05){$\tau(\varphi)\in\HH$};');f.save('shear')
def slice():
    f=Flat(1.)
    f.raw(r'''\begin{scope}[x={(1cm,-.18cm)},y={(.42cm,.5cm)},z={(0cm,1cm)}]
\filldraw[draw=lev,fill=lev!12,line width=.8pt] (-3.2,-2,0)--(3.2,-2,0)--(3.2,2,0)--(-3.2,2,0)--cycle;
\foreach \x in {-2.4,-1.2,0,1.2,2.4}\draw[orb!70,line width=.6pt] plot[variable=\y,domain=-2:2,samples=24] ({\x+.18*sin(50*\y)},\y,0);
\draw[quol,line width=1.1pt] plot[domain=-2.9:2.9,samples=20] (\x,{.12*sin(40*\x)},0);
\fill (0,0,0) circle (1.6pt);
\draw[black!55,ar] (0,0,0)--(0,0,1.5) node[above,kp]{$fg$（大きさを変える）};
\draw[orbl,ar] (0,0,0)--(.28,1.5,0);\draw[quol,ar,line width=1.2pt] (0,0,0)--(1.75,.02,0);
\end{scope}
\node[below right] at (-.1,-.02){$g$};\node[text=orb] at (1.05,1.02){$\Lie_Yg$};\node[text=quo] at (1.75,-.62){TT};\node[text=lev,kp] at (-3.5,-1.35){方程式 $K=-1$};\node[text=orb,kp] at (3.55,1.05){$\Diff_0$ の軌道};''')
    f.save('slice')
def qd():
    f=Flat(1.);R=1.55
    for k in range(3):
        o=complex(4.6*k,0);m=k+2;n=(k+2)/2;f.raw(r'\draw[black!30] (%.2f,0) circle (%.2f);'%(o.real,R))
        # z = w^{1/n}：上半面 w を扇形に
        for s in range(m):
            for c in np.arange(.16,1.,.16):
                # 水平 Im w=c
                x=np.linspace(-np.sqrt(1-c*c),np.sqrt(1-c*c),41);w=x+1j*c;z=np.abs(w)**(1/n)*np.exp(1j*(np.angle(w)+np.pi*s)/n);f.raw(r'\draw[orb,line width=.55pt] '+P_(z,o,R)+';')
            for c in np.arange(-.96,.97,.16):
                y=np.linspace(0.0,np.sqrt(1-c*c),30);w=c+1j*y
                if abs(c)<1e-9: w=w+1e-9
                z=np.abs(w)**(1/n)*np.exp(1j*(np.angle(w)+np.pi*s)/n);f.raw(r'\draw[lev!80,line width=.4pt] '+P_(z,o,R)+';')
            z=np.linspace(0,1,10)*np.exp(1j*np.pi*s/n);f.raw(r'\draw[orb,line width=1.3pt] '+P_(z,o,R)+';')
        if k: f.raw(r'\fill[bad] (%.2f,0) circle (1.8pt);'%o.real)
        f.raw(r'\node[kp] at (%.2f,-1.95){%s};'%(o.real,[r'$q=\dd z^2$',r'$q=z\,\dd z^2$（角度 $3\pi$）',r'$q=z^2\,\dd z^2$（角度 $4\pi$）'][k]))
    f.save('qd')
def lshape():
    f=Flat(1.)
    def L(o,sx,sy):
        P=[(0,0),(2,0),(2,1),(1,1),(1,2),(0,2)];q=lambda x,y:(o+sx*x,-1.3+sy*y)
        f.raw(r'\fill[black!3] '+'--'.join('(%.3f,%.3f)'%q(*p) for p in P)+'--cycle;')
        for y in np.arange(1/6,2,1/6):
            x1=2 if y<1-1e-9 else 1
            if abs(y-1)>1e-9: f.raw(r'\draw[orb!65,line width=.45pt] (%.3f,%.3f)--(%.3f,%.3f);'%(*q(0,y),*q(x1,y)))
        for x in np.arange(1/6,2,1/6):
            y1=2 if x<1-1e-9 else 1
            if abs(x-1)>1e-9: f.raw(r'\draw[lev!65,line width=.4pt] (%.3f,%.3f)--(%.3f,%.3f);'%(*q(x,0),*q(x,y1)))
        S=[((0,0),(1,0),'bad','1'),((1,0),(2,0),'quo','2'),((1,1),(2,1),'quo','2'),((0,2),(1,2),'bad','1'),((0,0),(0,1),'pur','3'),((2,0),(2,1),'pur','3'),((0,1),(0,2),'brown!80!black','4'),((1,1),(1,2),'brown!80!black','4')]
        for a,b,c,n in S:
            p,r=q(*a),q(*b);m=((p[0]+r[0])/2,(p[1]+r[1])/2);f.raw(r'\draw[%s,line width=1.3pt] (%.3f,%.3f)--(%.3f,%.3f);'%(c,*p,*r))
            d={(0,0,1,0):(0,-.22),(1,0,2,0):(0,-.22),(1,1,2,1):(0,.22),(0,2,1,2):(0,.22),(0,0,0,1):(-.22,0),(2,0,2,1):(.22,0),(0,1,0,2):(-.22,0),(1,1,1,2):(.22,0)}[(*a,*b)];f.raw(r'\node[font=\scriptsize,text=%s] at (%.3f,%.3f){$%s$};'%(c,m[0]+d[0],m[1]+d[1],n))
        for p in [(0,0),(1,0),(2,0),(2,1),(1,1),(0,1),(0,2),(1,2)]: f.raw(r'\fill[bad] (%.3f,%.3f) circle (1.7pt);'%q(*p))
    L(0,1.25,1.25);L(5.6,2.0,.78);f.raw(r'\draw[ar] (3.3,0)--(4.7,0) node[midway,above,kp]{横に伸ばし\\縦に縮める};');f.save('lshape')
def grotz():
    f=Flat(1.);a,b=3.0,1.6
    F=lambda x,y:(x*1.3+.28*np.sin(2*np.pi*y/b)*np.sin(np.pi*x/a),y*1.05+.16*np.sin(2*np.pi*x/a)*np.sin(np.pi*y/b))
    f.raw(r'\draw[line width=.7pt] (0,0) rectangle (3,1.6);\draw[line width=.7pt] (5.2,-.04) rectangle (9.1,1.64);')
    for y in np.linspace(0,b,8)[1:-1]:
        x=np.linspace(0,a,50);f.raw(r'\draw[orb,line width=.6pt] (0,%.3f)--(3,%.3f);'%(y,y));X,Y=F(x,y);f.raw(r'\draw[orb,line width=.6pt] '+P_(5.2+X+1j*(Y-.04))+';')
    for x in np.linspace(0,a,12)[1:-1]:
        y=np.linspace(0,b,40);f.raw(r'\draw[black!30,line width=.4pt] (%.3f,0)--(%.3f,1.6);'%(x,x));X,Y=F(x,y);f.raw(r'\draw[black!30,line width=.4pt] '+P_(5.2+X+1j*(Y-.04))+';')
    f.raw(r'\draw[ar] (3.3,.8)--(4.9,.8) node[midway,above]{$f$};\node[below] at (1.5,0){$a$};\node[left] at (0,.8){$b$};\node[below] at (7.15,-.04){$a^{\prime}$};\node[right] at (9.1,.8){$b^{\prime}$};');f.save('grotz')
if __name__=='__main__':
    for a in sys.argv[1:]: globals()[a]()
