from common3 import *
def wedge():
    f=Flat(1.);S=3.0
    def sq(x0): f.raw(r'\draw[black!45] (%.2f,0) rectangle (%.2f,%.2f);'%(x0,x0+S,S))
    bl=lambda k,y:k+.35*np.sin(2*np.pi*y/S); ol=lambda k,x:k+.3*np.sin(2*np.pi*x/S+1)
    f.raw(r'\begin{scope}\clip (0,0) rectangle (3,3);')
    t=np.linspace(0,S,80)
    for k in np.arange(-.5,S+1,.5): f.path(np.stack([bl(k,t),t],-1),'orb,line width=.7pt')
    f.raw(r'\end{scope}');sq(0)
    f.raw(r'\begin{scope}\clip (4.1,0) rectangle (7.1,3);')
    for k in np.arange(-.5,S+1,.75): f.path(np.stack([4.1+t,ol(k,t)],-1),'lev,line width=.7pt')
    f.raw(r'\end{scope}');sq(4.1)
    f.raw(r'\begin{scope}\clip (8.2,0) rectangle (11.2,3);')
    from scipy.optimize import fsolve
    for k in np.arange(-.5,S+1,.5): f.path(np.stack([8.2+bl(k,t),t],-1),'orb,line width=.5pt')
    for k in np.arange(-.5,S+1,.75): f.path(np.stack([8.2+t,ol(k,t)],-1),'lev,line width=.5pt')
    for a in np.arange(-.5,S+1,.5):
        for b in np.arange(-.5,S+1,.75):
            x,y=fsolve(lambda p:(p[0]-bl(a,p[1]),p[1]-ol(b,p[0])),(a,b));f.raw(r'\fill (%.3f,%.3f) circle(1.25pt);'%(8.2+x,y))
    f.raw(r'\end{scope}');sq(8.2)
    f.raw(r'\node[kp] at (1.5,-.35){1 形式 $a$};\node[kp] at (5.6,-.35){1 形式 $b$};\node[kp] at (9.7,-.35){$\int a\wedge b$ $=$ 交点の数};\node at (3.55,1.5){$\wedge$};\node at (7.65,1.5){$=$};')
    f.save('wedge')
def ring():
    f=Flat(1.)
    s=Scene(4.4,3.2,az=-70,el=28,scale=1.35,center=(0,0,.35));pr=lambda r:1/(1+np.exp((r-.75)*14))
    s.surf(lambda r,t:(r*np.cos(t),r*np.sin(t),.95*pr(r)),(0.001,1.5),(0,2*np.pi),'#9db9ea',lines=([.5,.75,1.0],[],.02,'#2456B8'),amb=.5)
    s.label((0,0,.95),r'$\xi$','above=12pt');put(f,s,'ring',0,.2)
    x0=5.2
    f.raw(r'\fill[orb!14] (%.2f,0) circle(1.28);\fill[white] (%.2f,0) circle(.82);\draw[orb!60] (%.2f,0) circle(1.28) circle(.82);'%(x0,x0,x0))
    for k in range(20):
        a=2*np.pi*k/20;f.raw(r'\draw[draw=orb,line width=.8pt,-{Stealth[length=1.5mm,width=1.2mm]}] (%.3f,%.3f)--(%.3f,%.3f);'%(x0+.86*np.cos(a),.86*np.sin(a),x0+1.26*np.cos(a),1.26*np.sin(a)))
    for r in (1.05,):
        for k in range(9):
            a=2*np.pi*(k+.5)/9;f.raw(r'\draw[draw=lev,line width=1.1pt,-{Stealth[length=1.9mm,width=1.5mm]}] (%.3f,%.3f) arc[start angle=%.1f,delta angle=27,radius=%.2f];'%(x0+r*np.cos(a),r*np.sin(a),np.degrees(a),r))
    x1=9.9
    f.raw(r'\shade[inner color=lev!55,outer color=lev!12] (%.2f,0) circle(1.05);\draw[lev] (%.2f,0) circle(1.05);'%(x1,x1))
    for a in np.arange(-.7,.71,.35):
        for b in np.arange(-.7,.71,.35):
            if a*a+b*b<.75: f.raw(r'\draw[draw=lev,line width=.6pt,-{Stealth[length=1.1mm,width=.9mm]}] (%.3f,%.3f) arc[start angle=-60,delta angle=290,radius=.085];'%(x1+a+.045,b-.07))
    f.raw(r'\node[kp] at (0,-1.75){関数 $\xi$};\node[kp] at (%.2f,-1.75){\textcolor{orb}{速度 $-\dd\xi$} は、段差の輪の上だけ。\\\textcolor{lev}{$b$} と組むと、輪に沿う $b$ の積分};\node[kp] at (%.2f,-1.75){Stokes の定理で、\\内側の $\dd b$ の積分になる};\node at (2.75,0){$\longrightarrow$};\node at (7.7,0){$=$};'%(x0,x1));f.save('ring')
def level():
    f=Flat(1.);n=64;g=np.arange(n)/n;X,Y=np.meshgrid(g,g,indexing='ij')
    b=lambda x,y,s:sum(np.exp(-((X-x+i)**2+(Y-y+j)**2)/s**2) for i in(-1,0,1) for j in(-1,0,1))
    F0=1.2*b(.3,.35,.11)+.8*b(.7,.7,.13)-.55*b(.75,.25,.12);F0=F0-F0.mean()
    k=np.fft.fftfreq(n,1/n);K2=(2*np.pi)**2*(k[:,None]**2+k[None,:]**2)
    from scipy.ndimage import map_coordinates
    for i,t in enumerate((0,.006,.03)):
        H=np.fft.ifft2(np.fft.fft2(F0)*np.exp(-t*K2)).real;H=np.pad(H,((0,1),(0,1)),mode='wrap')
        h=lambda u,v:map_coordinates(H,[np.asarray(u)*n,np.asarray(v)*n],order=1)
        s=Scene(4.7,3.4,az=-58,el=30,scale=2.55,center=(.5,.5,.08));c=lambda U,V,x,y,z:np.where(z[...,None]>0,1-(1-rgb('#e0862c'))*np.clip(z*2.2,0,1)[...,None],1+(1-rgb('#6a53b8'))*np.clip(z*3.4,-1,0)[...,None])
        s.surf(lambda u,v:(u,v,.62*h(u,v)),(0.001,.999),(0.001,.999),PALE,colf=c,lines=(np.arange(.1,1,.1),np.arange(.1,1,.1),.008,'#888888'),amb=.55);put(f,s,'lv%d'%i,4.95*i,0)
    f.raw(r'\node[kp] at (0,-1.95){はじめの計量の曲率};\node[kp] at (4.95,-1.95){途中};\node[kp] at (9.9,-1.95){どこでも $2\pi i\,$の同じ倍数};\draw[ar,black!60] (2.1,-.95)--(2.9,-.95);\draw[ar,black!60] (7.05,-.95)--(7.85,-.95);'.replace('どこでも $2\\pi i\\,$の同じ倍数','一定に近づく'));f.save('level')
def th1(z,N=6):
    q=np.exp(-np.pi);return 2*sum((-1)**k*q**((k+.5)**2)*np.sin((2*k+1)*np.pi*z) for k in range(N))
sig=lambda z:np.exp(np.pi*z*z/2)*th1(z)
def fp(p,z): return np.exp(np.pi*np.conj(p)*z)*sig(z-p)/sig(z)
def jac():
    f=Flat(1.);P=[(.2,.12),(.5,.0),(.62,.68)];n=420
    g=(np.arange(n)+.5)/n-.5;X,Y=np.meshgrid(g,g);
    for k,(a,b) in enumerate(P):
        p=a+1j*b;z=X+1j*Y;w=fp(p,z);w=w*np.exp(-1j*np.angle(w[n//2+1,n//5]));al,be=2*np.pi*b,-2*np.pi*a;al,be=[(t+np.pi)%(2*np.pi)-np.pi for t in(al,be)]
        c=cyc(np.angle(w));m=np.log(np.abs(w))
        t=np.clip(-m-.4,0,1.6)/1.6;c=c+(1-c)*(t[...,None]**1.5);t=np.clip(m-.6,0,2)/2;c=c*(1-.8*t[...,None]**1.2)
        x=5.15*k;png(c[::-1],'jz%d.png'%k);png(tile(al,be,300,lo=-(al+be)/2),'jf%d.png'%k)
        img(f,x-1.12,0,'jf%d.png'%k,2.05);img(f,x+1.12,0,'jz%d.png'%k,2.05);f.raw(r'\draw[black!45] (%.3f,-1.025) rectangle +(2.05,2.05) (%.3f,-1.025) rectangle +(2.05,2.05);'%(x-1.12-1.025,x+1.12-1.025))
        zz=((a+.5)%1-.5,(b+.5)%1-.5);f.raw(r'\draw[black,line width=.5pt] (%.3f,%.3f) circle(2.2pt);\node[font=\scriptsize,white] at (%.3f,%.3f){};'%(x+1.12+2.05*zz[0],2.05*zz[1],x+1.12,0))
        nm=('0.2+0.12i','0.5','0.62+0.68i')[k];f.raw(r'\node[kp] at (%.2f,-1.35){$p=%s$};'%(x,nm))
    f.raw(r'\node[kp] at (-1.12,1.3){平らな顔};\node[kp] at (1.12,1.3){零点と極の顔};');f.save('jac')
def tile(al,be,n=150,lo=0.):
    g=(np.arange(n)+.5)/n;X,Y=np.meshgrid(g,g);return cyc(al*X+be*Y+lo)[::-1]
def orbitG():
    from scipy.optimize import brentq
    f=Flat(1.);f.raw(r'\draw[rounded corners=6pt,black!25,fill=black!2] (-5.5,-2.1) rectangle (2.9,2.3);')
    t=np.linspace(-5.1,2.5,100)
    for y in (1.35,.45,-.45):
        for d in (-.13,0,.13): f.path(np.stack([t,y+d+.18*np.sin(t*.7+y)],-1),'orbl'+(',opacity=.35' if d else ''))
    u=np.linspace(-1.85,2.1,60);X=lambda v:-1.2+.9*np.sin(.55*v);f.path(np.stack([X(u),u],-1),'levl,line width=1.3pt');Q=[]
    for y in (1.35,.45,-.45):
        v=brentq(lambda v:v-(y+.18*np.sin(X(v)*.7+y)),y-.6,y+.6);f.dot((X(v),v),'circle,fill=quo,inner sep=1.9pt');Q.append((X(v),v))
    for m in (t<-2.6,t>-1.3): f.path(np.stack([t[m],-1.5+.12*np.sin(t[m])],-1),'badl')
    R=lambda y,c,tx,x1,y1: f.raw(r'\node[kp,text=%s,right,align=left] at (3.5,%.2f){%s};\draw[smallar,%s] (3.45,%.2f)--(%.2f,%.2f);'%(c,y,tx,c,y,x1,y1))
    R(1.45,'orb',r'複素化した群 $\cG^{\C}$ の軌道\\$=$ 正則束の同型類',2.6,1.3);R(.45,'quo',r'各軌道と、1 か所で出会う',Q[1][0]+.14,Q[1][1]+.03)
    f.raw(r'\node[kp,text=lev] at (-3.3,2.0){曲率が一定};\draw[smallar,lev] (-2.4,2.0)--(-.55,1.95);');R(-1.35,'bad',r'出会わない軌道もある\\（不安定な束）',2.6,-1.42);f.save('orbitG')
def cplx():
    f=Flat(1.);W=2.5
    cols=[(0,[('H0',r'$H^0_A$','quo',.55),('i2',r'$\operatorname{Im}\dd_A^*$','orb',1.35)]),(5.0,[('i1',r'$\operatorname{Im}\dd_A$','orb',1.35),('H1',r'$H^1_A$','quo',.9),('i3',r'$\operatorname{Im}\dd_A^*$','lev',1.35)]),(10.0,[('i4',r'$\operatorname{Im}\dd_A$','lev',1.35),('H2',r'$H^2_A$','quo',.55)])]
    yy={}
    for x,L in cols:
        y=0 if x==5.0 else 0
        y=-3.6 if x==5.0 else (-.0-1.9 if x==0 else -3.6)
        H=sum(l[3] for l in L);y=0 if x!=10 else -2.25
        y=.55 if x==0 else y
        for n,t,c,h in L:
            f.raw(r'\draw[draw=%s,fill=%s!13,line width=.7pt] (%.2f,%.2f) rectangle (%.2f,%.2f);\node at (%.2f,%.2f){%s};'%(c,c,x-W/2,y,x+W/2,y-h,x,y-h/2,t));yy[n]=(y,y-h);y-=h
    for a,b,c,x in (('i2','i1','orb',0),('i3','i4','lev',5.0)):
        for k in (0,1): f.raw(r'\draw[%s!45] (%.2f,%.2f)--(%.2f,%.2f);'%(c,x+W/2,yy[a][k],x+5-W/2,yy[b][k]))
        f.raw(r'\draw[ar,%s,line width=.9pt] (%.2f,%.2f)--(%.2f,%.2f) node[midway,above]{$\dd_A$};'%(c,x+W/2+.15,np.mean(yy[a]),x+5-W/2-.15,np.mean(yy[b])))
    f.raw(r'\node[above] at (0,.58){$\Om^0(\kf)$};\node[above] at (5,.05){$\Om^1(\kf)$};\node[above] at (10,-2.2){$\Om^2(\kf)$};')
    f.raw(r'\node[kp,text=orb] at (0,-1.75){ゲージ変換};\node[kp,text=lev] at (10,-4.55){方程式の変化};\node[kp,text=quo] at (8.2,-1.35){モジュライ空間の\\接空間};\draw[smallar,quo] (7.3,-1.5)--(6.35,-1.75);');f.save('cplx')
if __name__=='__main__': run(globals())
