from r3d import *
import sys
T=np.linspace(0,2*np.pi,241)
def cir(r,z=0,c=(0,0)): return np.stack([c[0]+r*np.cos(T),c[1]+r*np.sin(T),0*T+z],-1)
def f1():
    # 回転で割る：平面→半直線、球面→区間
    f=Flat()
    for r in (.35,.7,1.05,1.4): f.raw(r'\draw[orbl] (0,0) circle(%.2f);\draw[orbl,smallar] (%.3f,%.3f) arc(40:50:%.2f);'%(r,r*np.cos(.698),r*np.sin(.698),r))
    f.raw(r'\fill[bad] (0,0) circle(1.7pt);\draw[ar] (1.75,0)--(2.75,0) node[midway,above]{$|z|$};')
    f.raw(r'\draw[quol,ar] (3.1,0)--(5.3,0);\fill[bad] (3.1,0) circle(1.7pt) node[below=2pt,kp,text=bad]{端：止まる点};')
    for r in (.35,.7,1.05,1.4): f.raw(r'\draw[quo] (%.2f,-.07)--(%.2f,.07);'%(3.1+r,3.1+r))
    f.raw(r'\node[kp] at (0,-1.8){平面を回転で割る}; \node[kp] at (4.3,-1.8){半直線 $[0,\infty)$};')
    f.raw(r'\node[inner sep=0] at (9.1,0){\includegraphics[width=3.2cm]{fig/rotsph.png}};')
    s=Scene(3.2,3.2,az=20,el=16,scale=1.45,dpi=600);s.surf(sphere(),(0,np.pi),(0,2*np.pi),PALE,1,amb=.8,spec=.03)
    for z in (-.75,-.4,0,.4,.75): s.curve(cir(np.sqrt(1-z*z),z),'orbl')
    s.image('rotsph.png')
    f.raw(r'\begin{scope}[shift={(9.1,0)}]');f.tz+=s.tz
    q=[s.proj((0,0,z))[0] for z in (-1,1)]
    f.raw(r'\fill[bad] (%.3f,%.3f) circle(1.7pt);\fill[bad] (%.3f,%.3f) circle(1.7pt);\end{scope}'%(*q[0],*q[1]))
    f.raw(r'\draw[ar] (10.85,0)--(11.75,0) node[midway,above]{$z$};\draw[quol] (12.3,-1.4)--(12.3,1.4);')
    for z in (-.75,-.4,0,.4,.75): f.raw(r'\draw[quo] (12.23,%.2f)--(12.37,%.2f);'%(1.4*z,1.4*z))
    f.raw(r'\fill[bad] (12.3,-1.4) circle(1.7pt) (12.3,1.4) circle(1.7pt);\node[kp] at (9.1,-1.8){球面を回転で割る}; \node[kp] at (12.3,-1.8){区間 $[-1,1]$};')
    f.save('rot')
def f2():
    # 扇形 → 円錐。等長。半角 sin b = 1/n
    f=Flat()
    for i,n in enumerate((2,3,4)):
        x=i*5.1;a=360/n;R=1.25
        f.raw(r'\fill[quo!14] (%.2f,0)--+(0:%.2f) arc(0:%.1f:%.2f)--cycle;\draw[black!35] (%.2f,0) circle(%.2f);'%(x,R,a,R,x,R))
        for k in range(n): f.raw(r'\draw[%s] (%.2f,0)--+(%.1f:%.2f);'%('quol' if k<2 else 'black!35',x,k*a,R))
        for k in range(n): f.raw(r'\fill[orb] (%.2f,0)+(%.1f:.85) circle(1.8pt);'%(x,k*a+a*.45))
        f.raw(r'\fill[bad] (%.2f,0) circle(1.8pt);'%x)
        f.raw(r'\draw[quo,ar] (%.2f,0)+(6:.5) arc(6:%.1f:.5);'%(x,a-4))
        sb=1/n;cb=np.sqrt(1-sb*sb)
        s=Scene(2.4,2.5,az=-60,el=14,scale=1.,center=(0,0,-.62),dpi=600)
        s.surf(lambda u,v:(R*u*sb*np.cos(v),R*u*sb*np.sin(v),-R*u*cb),(0.001,1),(0,2*np.pi),'#bfe0d4',.93,lines=([],[2*np.pi*.0],.03,'#15795f'),amb=.62,spec=.05,back='#9cc7b8')
        s.image('cone%d.png'%n)
        f.raw(r'\draw[ar] (%.2f,0)--(%.2f,0);\node[inner sep=0] at (%.2f,0){\includegraphics[width=2.4cm]{fig/cone%d.png}};'%(x+1.4,x+1.95,x+2.75,n))
        q,_=s.proj((0,0,0));f.raw(r'\fill[bad] (%.3f,%.3f) circle(1.8pt);'%(x+2.75+q[0],q[1]))
        v=2*np.pi*.45;p,_=s.proj((.85*sb*np.cos(v),.85*sb*np.sin(v),-.85*cb)); 
        f.raw(r'\fill[orb] (%.3f,%.3f) circle(1.8pt);'%(x+2.75+p[0],p[1]))
        f.raw(r'\node[kp] at (%.2f,-1.65){$\R^2/\Z_%d$：頂点のまわりの角 $%d^\circ$};'%(x+1.3,n,a))
    f.save('cones')
def f3():
    # 双曲線の軌道と、端が2つある半直線
    f=Flat(.95)
    for c in (.08,.3,.7,1.3):
        for sx,sy in ((1,1),(1,-1),(-1,1),(-1,-1)):
            t=np.linspace(np.log(c/2.1),np.log(2.1),60);f.path(np.stack([sx*np.exp(t),sy*c*np.exp(-t)],-1),'orbl')
            k=np.sqrt(c);f.path([(sx*k*.96,sy*k*1.04),(sx*k*1.06,sy*k*.945)],'orbl,smallar')
    for d in ((1,0),(-1,0)): f.raw(r'\draw[badl,ar] (%.2f,0)--(%.2f,0);'%(d[0]*.12,d[0]*2.05))
    for d in (1,-1): f.raw(r'\draw[badl,ar,densely dashed] (0,%.2f)--(0,%.2f);'%(d*2.05,d*.12))
    f.raw(r'\draw[fill=white] (0,0) circle(2pt);\node[kp] at (0,-2.35){$\R^2\setminus\{0\}$ の軌道};')
    f.raw(r'\draw[ar] (2.6,0)--(4.3,0) node[midway,above,kp]{商（右上の}node[midway,below,kp]{1/4 だけ）};')
    f.raw(r'\begin{scope}[shift={(1.9,0)}]\draw[quol,ar] (4.6,0)--(8.4,0);\draw[fill=white,draw=quo] (4.6,0) circle(1.6pt);\fill[bad] (4.6,.32) circle(2pt) (4.6,-.32) circle(2pt);')
    f.raw(r'\node[kp,anchor=east,text=bad] at (4.45,.34){横軸};\node[kp,anchor=east,text=bad] at (4.45,-.34){縦軸};\node[above] at (8.2,.05){$xy$};')
    f.raw(r'\draw[orb,decorate,decoration={brace,mirror,amplitude=4pt}] (4.65,-.62)--(5.7,-.62);\node[kp,text=orb,anchor=north] at (5.6,-.78){$xy$ が小さい軌道は、\\横軸にも縦軸にも近い};\end{scope}')
    f.save('hyp')
def f4():
    # 近くの軌道の巻き方：自由／Z_3
    for nm,k in (('tube1',1),('tube3',3)):
        s=Scene(6.6,4.9,az=-70,el=38,scale=2.05)
        R=1.;rho=.36
        pos=lambda th,ps,r=rho:np.stack([(R+r*np.cos(ps))*np.cos(th),(R+r*np.cos(ps))*np.sin(th),r*np.sin(ps)],-1)
        s.surf(lambda u,v:tuple(pos(u,v,.47)[...,i] for i in range(3)),(0,2*np.pi),(0,2*np.pi),'#dfe3ea',.28,occl=False,amb=.8,spec=.05)
        s.tube(cir(R),.035,RED if k>1 else BLUE,closed=True,occl=False)
        th=np.linspace(0,2*np.pi*k,500*k)
        for p0,c in (((.6,BLUE),) if k==3 else ((.5,BLUE),(2.3,'#6f97dd'),(4.1,'#274f9f'))):
            s.tube(pos(th,(th/k if k>1 else 0*th)+p0),.028,c,closed=True,occl=False)
        # スライスの円板
        t0=-1.05
        s.surf(lambda u,v:tuple(pos(t0+0*u,v,u)[...,i] for i in range(3)),(0,.5),(0,2*np.pi),'#f3b77e',.62,occl=False,amb=.85,spec=0)
        for j in range(k if k>1 else 1):
            for p0 in ((.6,) if k==3 else (.5,2.3,4.1)):
                q=pos(np.array(t0),np.array(p0+((t0+2*np.pi*j)/k if k>1 else 0)));s.dot(q,'circle,fill=orb,inner sep=1.5pt')
        s.dot((np.cos(t0),np.sin(t0),0),'circle,fill=%s,inner sep=1.7pt'%('bad' if k>1 else 'orb'))
        q,_=s.proj(pos(np.array(t0),np.array(-.9),.5));s.raw(r'\node[kp,text=lev,anchor=north west] at (%.2f,%.2f){スライス $S$};'%(q[0]+.02,q[1]+.05))
        s.save(nm)
def f5():
    # S^3/S^1(p,q) の等長な回転面
    f=Flat();x=0
    for p,q in ((1,1),(1,2),(1,3),(2,3)):
        th=np.linspace(0,np.pi/2,4001);h=np.cos(th)*np.sin(th)/np.sqrt(p*p*np.cos(th)**2+q*q*np.sin(th)**2)
        dh=np.gradient(h,th);dz=np.sqrt(np.clip(1-dh**2,0,None));z=np.concatenate([[0],np.cumsum((dz[1:]+dz[:-1])/2*np.diff(th))]);z=z-z[-1]/2
        assert abs(dh).max()<=1+1e-4
        s=Scene(2.9,3.4,az=20,el=10,scale=2.15,dpi=600)
        u=np.linspace(0,1,4001)
        s.surf(lambda a,b:(np.interp(a,u,h)*np.cos(b),np.interp(a,u,h)*np.sin(b),-np.interp(a,u,z)),(0,1),(0,2*np.pi),'#bfe0d4',1,amb=.68,spec=.06,lines=([.2,.4,.6,.8],[],.014,'#6fae9b'))
        s.image('spin%d%d.png'%(p,q))
        f.raw(r'\node[inner sep=0] at (%.2f,0){\includegraphics[width=2.9cm]{fig/spin%d%d.png}};'%(x,p,q))
        a=s.proj((0,0,-z[0]))[0];b=s.proj((0,0,-z[-1]))[0]
        # θ=0 : z2=0 の軌道（安定化群 Z_p）が上
        for c,n in ((a,p),(b,q)):
            f.raw(r'\fill[%s] (%.3f,%.3f) circle(1.6pt);'%('bad' if n>1 else 'quo',x+c[0],c[1]))
            if n>1: f.raw(r'\node[text=bad,anchor=%s] at (%.3f,%.3f){\footnotesize 角 $2\pi/%d$};'%('south' if c[1]>0 else 'north',x+c[0],c[1]+(.03 if c[1]>0 else -.03),n))
        f.raw(r'\node[kp] at (%.2f,-2.25){重み $(%d,%d)$};'%(x,p,q)); x+=3.7
    f.save('spindle')
def f6():
    # 正三角形の族：ねじらない／120度ねじる
    for nm,k in (('ring0',0),('ring1',1)):
        s=Scene(6.4,4.9,az=-75,el=42,scale=1.85);R=1.15;r=.42
        ver=lambda th,j:(lambda ps:np.stack([(R+r*np.cos(ps))*np.cos(th),(R+r*np.cos(ps))*np.sin(th),r*np.sin(ps)],-1))(np.pi/2+2*np.pi*j/3+k*th/3)
        for j in range(3):
            def g(u,v,j=j): P=ver(u,j)*(1-v)[...,None]+ver(u,j+1)*v[...,None];return P[...,0],P[...,1],P[...,2]
            s.surf(g,(0,2*np.pi),(0,1),'#dbe6f7',1 if k else 1,amb=.6,spec=.05,occl=True)
        th=np.linspace(0,2*np.pi,500)
        if k==0:
            for j,c in enumerate((BLUE,ORA,GRN)): s.tube(ver(th,j),.03,c,closed=True)
        else:
            th=np.linspace(0,6*np.pi,1500); s.tube(ver(th,0),.03,BLUE,closed=True)
        for t in np.linspace(0,2*np.pi,9)[:-1]:
            P=np.array([ver(np.array(t),j) for j in (0,1,2,0)]);
            Q=np.concatenate([P[i]+(P[i+1]-P[i])*np.linspace(0,1,40)[:,None] for i in range(3)]);s.curve(Q,'black!75,line width=.6pt',hid=None,bias=.06)
        s.save(nm)
def f7():
    # 格子で割る：平面→円柱→トーラス
    f=Flat()
    f.raw(r'')
    f.raw(r'\fill[quo!16] (0,0) rectangle (.9,.9);')
    for i in range(-1,2): f.raw(r'\draw[black!30] (%.2f,-1.45)--(%.2f,1.45);\draw[black!30] (-1.55,%.2f)--(1.55,%.2f);'%(i*.9,i*.9,i*.9,i*.9))
    for i in range(-2,2):
        for j in range(-2,2):
            X,Y=i*.9+.33,j*.9+.57
            if abs(X)<1.5 and abs(Y)<1.45: f.raw(r'\fill[orb] (%.2f,%.2f) circle(1.6pt);'%(X,Y))
    f.raw(r'\draw[orbl,line width=1.2pt] (0,0)--(0,.9) (.9,0)--(.9,.9);\draw[levl,line width=1.2pt,densely dashed] (0,0)--(.9,0) (0,.9)--(.9,.9);')
    f.raw(r'\node[kp] at (0,-1.75){平面 $\R^2$ の、点の軌道};')
    s=Scene(2.2,2.6,az=-90,el=18,scale=1.15,dpi=600)
    s.surf(lambda u,v:(.62*np.sin(u),-.62*np.cos(u),v),(0,2*np.pi),(-.75,.75),'#bfe0d4',.9,amb=.62,back='#9cc7b8',occl=True)
    s.tube([(0,-.62,z) for z in np.linspace(-.75,.75,60)],.022,BLUE)
    for z in (-.75,.75): s.tube(np.stack([.62*np.cos(T),.62*np.sin(T),0*T+z],-1),.022,ORA,closed=True)
    s.ball((.62*np.sin(.37*2*np.pi-2*np.pi*.0),-.62*np.cos(.37*2*np.pi),.2),.055,BLUE);s.image('cyl.png')
    s=Scene(4.4,2.9,az=-90,el=38,scale=1.25,dpi=600)
    s.surf(lambda u,v:((1.1+.45*np.cos(v))*np.sin(u),-(1.1+.45*np.cos(v))*np.cos(u),.45*np.sin(v)),(0,2*np.pi),(0,2*np.pi),'#bfe0d4',1,amb=.6)
    s.tube(np.stack([0*T,-(1.1+.45*np.cos(T)),.45*np.sin(T)],-1),.026,BLUE,closed=True);a=.9
    s.tube(np.stack([(1.1+.45*np.cos(a))*np.cos(T),(1.1+.45*np.cos(a))*np.sin(T),0*T+.45*np.sin(a)],-1),.026,ORA,closed=True)
    u,v=.33*2*np.pi*.5,1.5;s.ball(((1.1+.45*np.cos(v))*np.sin(u),-(1.1+.45*np.cos(v))*np.cos(u),.45*np.sin(v)),.07,BLUE);s.image('tor.png')
    f.raw(r'\draw[ar] (1.9,0)--(2.8,0) node[midway,above,kp]{横を};\node at (4.3,0){\includegraphics[width=2.2cm]{fig/cyl.png}};\draw[ar] (5.8,0)--(6.7,0) node[midway,above,kp]{縦も};\node at (9.3,0){\includegraphics[width=4.4cm]{fig/tor.png}};')
    f.raw(r'\node[kp] at (4.3,-1.75){円柱};\node[kp] at (9.3,-1.75){トーラス $\R^2/\Z^2$};')
    f.save('torus')
if __name__=='__main__':
    for n in (sys.argv[1:] or ['f%d'%i for i in range(1,8)]): globals()[n]()
