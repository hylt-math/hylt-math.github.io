from r3d import *
import sys,itertools
from scipy.optimize import minimize,fsolve
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
T=np.linspace(0,2*np.pi,241)
def mob(a,x):
    a=np.asarray(a,float);d=x-a;n=(d*d).sum(-1,keepdims=True);return ((1-a@a)*d-n*a)/n
def bary(x,w):
    F=lambda y:(lambda a:sum(w*np.log(((x-a)**2).sum(1)/(1-a@a))))(y/np.sqrt(1+y@y))
    y=minimize(F,np.zeros(x.shape[1]),tol=1e-13).x;return y/np.sqrt(1+y@y)
def unit(th,ph): return np.array([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)])
PTS=np.array([unit(*np.radians(p)) for p in ((25,10),(50,75),(62,-25),(78,35),(118,70))])
PT2=np.array([(np.cos(np.radians(72*k))*np.cos(t),np.sin(np.radians(72*k))*np.cos(t),np.sin(t)) for k,t in enumerate(np.radians((38,-30,34,-38,6)))])
def f1():
    w=np.ones(5);a=bary(PTS,w);f=Flat();
    for i,(t,lab) in enumerate(((0,r'$\sum x_i\ne0$'),(.6,''),(1,r'$\sum x_i=0$'))):
        X=mob(a*t,PTS);s=Scene(4,4,az=110,el=14,scale=1.6);s.surf(sphere(),(0,np.pi),(0,2*np.pi),PALE,.55,amb=.85,spec=.03)
        o=s.proj((0,0,0))[0]
        for x in X:
            q=s.proj(x)[0];v=x@s.d>0;s.raw(r'\draw[orbl%s] (%.3f,%.3f)--(%.3f,%.3f);'%('' if v else ',densely dashed,opacity=.7',*o,*q));s.raw(r'\node[circle,inner sep=1.8pt,%s] at (%.3f,%.3f){};'%('fill=orb' if v else 'draw=orb,fill=white',*q))
        S=X.sum(0);q=s.proj(S*.42)[0]
        if np.linalg.norm(S)>1e-3: s.raw(r'\draw[levl,ar,line width=1.8pt] (%.3f,%.3f)--(%.3f,%.3f);'%(*o,*q))
        else: s.raw(r'\fill[lev] (%.3f,%.3f) circle(3pt);'%tuple(o))
        print(t,np.linalg.norm(S));s.image('bal%d.png'%i)
        f.raw(r'\node[inner sep=0] at (%.2f,0){\includegraphics[width=4cm]{fig/bal%d.png}};\begin{scope}[shift={(%.2f,0)}]'%(i*4.9,i,i*4.9));f.tz+=s.tz;f.raw(r'\node[kp] at (0,-2.0){%s};\end{scope}'%lab)
        if i<2: f.raw(r'\draw[ar,black!60] (%.2f,0)--(%.2f,0);'%(i*4.9+2.1,i*4.9+2.8))
    f.save('balance')
def f2():
    f=Flat();D=[((90,162,234,306,18),(1,1,1,1,1),'安定：底がある'),((90,90,210,330),(1,1,1,1),'半安定：下限に届かない'),((90,90,90,210,330),(1,1,1,1,1),'不安定：下限がない')]
    for i,(an,w,t) in enumerate(D):
        x=np.array([(np.cos(np.radians(a)),np.sin(np.radians(a))) for a in an]);R=1.75;n=420;g=np.linspace(-1,1,n);X,Y=np.meshgrid(g,g);r2=X*X+Y*Y
        if i==0: x=np.array([(np.cos(np.radians(a)),np.sin(np.radians(a))) for a in (100,150,215,320,20)])
        P=np.where(r2<.9995,sum(wi*np.log(((X-p[0])**2+(Y-p[1])**2)/np.maximum(1-r2,1e-9)) for wi,p in zip(w,x)),np.nan)
        m=np.nanmin(P) if i==0 else {1:0,2:-8}[i]
        if i==1: m=P[n//2,n//2]-0
        lv=(m+np.array([.03,.25,.7,1.3,2.1,3.1,4.3,5.7,7.4])) if i==0 else ((np.array([-1.35,-1.25,-1.1,-.85,-.5,0,.7,1.6,2.8,4.3,6])+m) if i==1 else np.array([-6.,-5,-4,-3,-2,-1,0,1,2,3,4.5,6]))
        cs=plt.contour(g,g,P,sorted(lv));o=i*5.0
        f.raw(r'\begin{scope}[shift={(%.2f,0)}]\fill[orb!5] (0,0) circle(%.2f);\draw[black!70] (0,0) circle(%.2f);'%(o,R,R))
        N=len(cs.allsegs)
        for j,sg in enumerate(cs.allsegs):
            for q in sg:
                if len(q)>5: f.path(q*R,'draw=orb!%d!white,line width=.7pt'%(100-int(60*j/N)))
        if i==0: I,J=np.unravel_index(np.nanargmin(P),P.shape);f.raw(r'\fill[lev] (%.3f,%.3f) circle(2.6pt);'%(g[J]*R,g[I]*R))
        from collections import Counter
        for (a,b),c in Counter(map(tuple,np.round(x,6))).items(): f.raw(r'\fill[bad] (%.3f,%.3f) circle(%.1fpt);'%(a*R,b*R,1.9 if c==1 else 2.6)+(r'\node[bad,font=\footnotesize] at (%.3f,%.3f){%d 点};'%(a*(R+.3),b*(R+.3),c) if c>1 else ''))
        if i>0: f.raw(r'\draw[ar,lev,line width=1.1pt] (0,%.2f)--(0,%.2f);'%(-.3,.85))
        f.raw(r'\node[kp] at (0,-2.15){%s};\end{scope}'%t);plt.clf()
    f.save('disc')
def f3():
    X=mob(bary(PT2,np.ones(5)),PT2);f=Flat()
    s=Scene(4,4,az=35,el=20,scale=1.6);s.surf(sphere(),(0,np.pi),(0,2*np.pi),PALE,.55,amb=.85,spec=.03);o=s.proj((0,0,0))[0]
    for k,x in enumerate(X):
        q=s.proj(x)[0];v=x@s.d>0;s.raw(r'\draw[orbl,ar%s] (%.3f,%.3f)--(%.3f,%.3f);'%('' if v else ',densely dashed',*o,*q));s.raw(r'\node at (%.3f,%.3f){$x_%d$};'%(*(q*1.2),k+1))
    s.image('vec.png');f.raw(r'\node[inner sep=0] at (0,0){\includegraphics[width=4cm]{fig/vec.png}};');f.tz+=s.tz
    V=np.vstack([[0,0,0],np.cumsum(X,0)]);c=V[:-1].mean(0);b=Scene(5,4.4,az=-60,el=62,scale=1.9,center=c)
    for k in range(5): b.tube(np.linspace(V[k],V[k+1],60),.035,BLUE if k%2==0 else '#6f97dd',occl=True)
    for k in range(5): b.ball(V[k],.065,ORA,occl=True)
    b.image('pent3.png');f.raw(r'\draw[ar] (2.3,0)--(4.1,0) node[midway,above,kp]{矢印を}node[midway,below,kp]{つなぐ};\node[inner sep=0] at (7,0){\includegraphics[width=5cm]{fig/pent3.png}};')
    for k in range(5): q=b.proj((V[k]+V[k+1])/2)[0];d=q/np.linalg.norm(q);f.raw(r'\node at (%.3f,%.3f){$r_%dx_%d$};'%(7+q[0]+d[0]*.55,q[1]+d[1]*.38,k+1,k+1))
    f.raw(r'\node[kp] at (0,-2.2){球面の上の点 $x_i$};\node[kp] at (7,-2.2){空間の多角形：$\sum r_ix_i=0$ なら閉じる};');f.save('polygon')
R4=(1.0,1.4,.85,1.1)
def quad(d,th,r=R4):
    a=(r[0]**2-r[1]**2+d*d)/(2*d);h=np.sqrt(max(r[0]**2-a*a,0));b=(r[3]**2-r[2]**2+d*d)/(2*d);g=np.sqrt(max(r[3]**2-b*b,0))
    return np.array([(0,0,0),(a,h,0),(d,0,0),(b,g*np.cos(th),g*np.sin(th))])
def f4():
    f=Flat()
    for i,th in enumerate(np.radians((178,135,100,62))):
        Q=quad(1.45,th);Q=Q-Q.mean(0)*np.array([1,0,0])-np.array([0,.1,.1]);s=Scene(3.6,3.3,az=-62,el=24,scale=1.45)
        for tri,c in (((0,1,2),'#a9c3ef'),((0,2,3),'#f3c493')): 
            p=Q[list(tri)];s.surf(lambda u,v,p=p:tuple(p[0][k]+u*((1-v)*(p[1]-p[0])[k]+v*(p[2]-p[0])[k]) for k in range(3)),(0,1),(0,1),c,.8,amb=.75,spec=0,occl=True)
        for a,b in ((0,1),(1,2),(2,3),(3,0)): s.tube(np.linspace(Q[a],Q[b],50),.03,BLUE,occl=True)
        s.tube(np.linspace(Q[0],Q[2],50),.022,RED,occl=True)
        for q in Q: s.ball(q,.055,ORA,occl=True)
        s.image('bend%d.png'%i);f.raw(r'\node[inner sep=0] at (%.2f,0){\includegraphics[width=3.6cm]{fig/bend%d.png}};'%(i*3.75,i))
        if i==0: q=s.proj((Q[0]+Q[2])/2)[0];f.raw(r'\node[bad,fill=white,fill opacity=.8,text opacity=1,inner sep=1pt] at (%.2f,%.2f){$d$};'%(q[0]+.05,q[1]+.02))
        if i<3: f.raw(r'\draw[smallar,black!60] (%.2f,0)--(%.2f,0);'%(i*3.75+1.7,i*3.75+2.05))
    f.save('bend')
def f5():
    s=Scene(8.2,7.6,az=20,el=18,scale=2.9);s.surf(sphere(),(0,np.pi),(0,2*np.pi),PALE,1,amb=.84,spec=.03)
    lo,hi=max(abs(R4[0]-R4[1]),abs(R4[2]-R4[3])),min(R4[0]+R4[1],R4[2]+R4[3])
    for z in (-.95,-.5,0,.5,.95):
        n={-.95:1,.95:1,-.5:6,.5:6,0:7}[z];zz=np.sign(z)*1 if n==1 else z
        d=lo+(hi-lo)*(zz+1)/2
        if n==1: d=lo+1e-6 if z<0 else hi-1e-6
        if n>1: s.curve(np.stack([np.sqrt(1-z*z)*np.cos(T),np.sqrt(1-z*z)*np.sin(T),0*T+z],-1),'quo!45,line width=.5pt',hid=None)
        for k in range(n):
            ph=np.radians(20)+2*np.pi*k/n;p=np.array([np.sqrt(max(1-zz*zz,0))*np.cos(ph),np.sqrt(max(1-zz*zz,0))*np.sin(ph),zz])
            if p@s.d<.22 and n>1: continue
            Q=quad(d,np.pi-(ph-np.radians(20)));Q=Q-Q.mean(0);v=Scene(1,1,az=-62,el=30,scale=.60);q=v.proj(Q)[0];c=s.proj(p)[0]
            if n==1 and z<0: c=c+np.array([0,-.1])
            q=q+c;0
            s.raw(r'\fill[orb!35] %s--cycle;\fill[lev!35] %s--cycle;'%tuple('--'.join('(%.3f,%.3f)'%tuple(q[j]) for j in t) for t in ((0,1,2),(0,2,3))))
            s.raw(r'\draw[orb,line width=.8pt,line join=round] %s--cycle;\draw[bad,line width=.6pt] (%.3f,%.3f)--(%.3f,%.3f);'%('--'.join('(%.3f,%.3f)'%tuple(a) for a in q),*q[0],*q[2]))
    s.raw(r'\draw[ar,quo] (3.35,-2.7)--(3.35,2.7) node[above]{$d$};\node[kp,anchor=west] at (3.4,-2.7){最小};\node[kp,anchor=west] at (3.4,2.6){最大};')
    s.save('quadsph')
def region(r):
    import poly
    r1,r2,r3,r4,r5=r
    H=[((1,0),r1+r2),((-1,0),-abs(r1-r2)),((-1,1),r3),((1,-1),r3),((-1,-1),-r3),((0,1),r4+r5),((0,-1),-abs(r4-r5))]
    V=poly.verts(H);c=V.mean(0);V=V[np.argsort(np.arctan2(*(V-c).T[::-1]))];return H,V
RR=(1,.7,1.3,.85)
def f6():
    f=Flat();L=[(3.1,'$\\CP^2$'),(2.3,'1 点でブローアップ'),(2.0,'2 点でブローアップ'),(1.5,'3 点でブローアップ'),(1.0,'4 点でブローアップ')];sc=1.0
    H0,V0=region((*RR,1.25))
    for i,(r5,t) in enumerate(L):
        H,V=region((*RR,r5));o=np.array([i*3.1,0]);P=V*sc+o
        f.raw(r'\draw[ar,black!50] (%.2f,0)--+(2.45,0) node[below]{$d_1$};\draw[ar,black!50] (%.2f,0)--+(0,3.3) node[left]{$d_2$};'%(o[0],o[0]))
        f.raw(r'\fill[quo!13] '+'--'.join('(%.3f,%.3f)'%tuple(a) for a in P)+'--cycle;')
        ne=len(V)
        for k in range(ne):
            a,b=V[k],V[(k+1)%ne];idx=[j for j,(h,c) in enumerate(H) if abs(np.dot(h,a)-c)<1e-8 and abs(np.dot(h,b)-c)<1e-8][0]
            f.raw(r'\draw[%s,line width=1.3pt] (%.3f,%.3f)--(%.3f,%.3f);'%('quo' if idx in (0,2,6) and not (idx==6 and False) else 'bad',*P[k],*P[(k+1)%ne]))
        f.raw(r'\node[kp] at (%.2f,-.75){$r_5=%g$\\%s};'%(o[0]+1.1,r5,t));print(r5,ne)
        if i<4: f.raw(r'\draw[smallar,black!60] (%.2f,3.4)--(%.2f,3.4);'%(o[0]+2.0,o[0]+2.7))
    f.save('penta')
def f7():
    # 立方体の対角線 4 本を 4 点とする RP^2：6 枚の鏡の大円
    f=Flat();C=np.array(list(itertools.product((1,-1),repeat=3)))/3**.5;name={}
    rep=[c for c in C if c@np.array([1,1.1,1.2])>0 ];
    for j,c in enumerate(rep): name[tuple(np.round(c,4))]=j+1;name[tuple(np.round(-c,4))]=j+1
    N=[(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]
    def colf(U,V,x,y,z):
        s=np.zeros(x.shape,int)
        for n in N: s+=(n[0]*x+n[1]*y+n[2]*z>0)
        return np.where((s%2==0)[...,None],rgb('#e9eef7'),rgb('#b9cbe8'))
    for i,rad in enumerate((0,.27)):
        s=Scene(5.6,5.6,az=18,el=64,scale=2.45)
        mk=(lambda u,v,x,y,z:np.all([x*c[0]+y*c[1]+z*c[2]<np.cos(rad) for c in C],0)) if rad else None
        s.surf(sphere(),(0,np.pi),(0,2*np.pi),PALE,1,amb=.8,spec=.02,colf=colf,mask=mk,occl=True)
        for n in N:
            n=np.array(n,float)/2**.5;e=np.cross(n,[.3,.5,.8]);e/=np.linalg.norm(e);g=np.cross(n,e);P=np.outer(np.cos(T),e)+np.outer(np.sin(T),g)
            if rad: P=np.where(np.max(P@C.T,1,keepdims=True)<np.cos(rad)-1e-3,P,np.nan)
            ok=np.isfinite(P[:,0]);idx=np.split(np.arange(len(P)),np.flatnonzero(np.diff(ok.astype(int)))+1)
            for g2 in idx:
                if ok[g2[0]] and len(g2)>2: s.curve(P[g2],'draw=orb,line width=.9pt',hid=None)
        for c in C:
            if c@s.d<.05: continue
            if rad==0: s.dot(c*1.0,'circle,fill=bad,inner sep=2.1pt');q=s.proj(c)[0];s.raw(r'\node[bad,fill=white,fill opacity=.75,text opacity=1,inner sep=1pt] at (%.3f,%.3f){$p_%d$};'%(q[0]+.3,q[1]+.22,name[tuple(np.round(c,4))]))
            else:
                e=np.cross(c,[.3,.5,.9]);e/=np.linalg.norm(e);g=np.cross(c,e);P=np.cos(rad)*c+np.sin(rad)*(np.outer(np.cos(T),e)+np.outer(np.sin(T),g));s.curve(P,'badl,line width=1.3pt',hid=None)
                q=s.proj(P)[0];s.raw(r'\fill[white] '+'--'.join('(%.3f,%.3f)'%tuple(a) for a in q[::4])+'--cycle;');q=s.proj(c)[0];s.raw(r'\node[bad] at (%.3f,%.3f){$E_%d$};'%(*q,name[tuple(np.round(c,4))]))
        s.image('rp%d.png'%i);f.raw(r'\node[inner sep=0] at (%.2f,0){\includegraphics[width=5.6cm]{fig/rp%d.png}};\begin{scope}[shift={(%.2f,0)}]'%(i*7.2,i,i*7.2));f.tz+=s.tz;f.raw(r'\node[kp] at (0,-2.95){%s};\end{scope}'%('$\\RP^2$ の 4 点と 6 本の直線：三角形 12 枚','4 点でブローアップ：五角形 12 枚')[i])
    f.raw(r'\draw[ar] (3.1,0)--(4.1,0);');f.save('rp2')
def f8():
    # 凸等辺五角形の全体。座標 w=Σδ_j ζ^{2j}
    z=np.exp(2j*np.pi/5)
    def sol(w):
        # 角度 θ_j=2πj/5+δ_j, Σe^{iθ}=0, Σδ=0, Σδ_j ζ^{2j}=w
        F=lambda d:[*(lambda s:(s.real,s.imag))(sum(np.exp(1j*(2*np.pi*j/5+d[j])) for j in range(5))),d.sum(),*(lambda s:(s.real-w.real,s.imag-w.imag))(sum(d[j]*z**(2*j) for j in range(5)))]
        d,i,ok,_=fsolve(F,np.array([(np.conj(z**(2*j))*w).real*.4 for j in range(5)]),full_output=True);return d,ok==1
    def convex(d): th=2*np.pi*np.arange(5)/5+d;g=np.diff(np.r_[th,th[0]+2*np.pi]);return g.min()
    B=[]
    for a in np.linspace(0,2*np.pi,181):
        lo,hi=0,3.2;r=0
        while r<4:
            d,ok=sol((r+.05)*np.exp(1j*a))
            if not ok or convex(d)<0: break
            r+=.05
        lo,hi=r,r+.05
        for _ in range(25):
            m=(lo+hi)/2;d,ok=sol(m*np.exp(1j*a))
            if ok and convex(d)>=0: lo=m
            else: hi=m
        B.append(lo*np.exp(1j*a))
    B=np.array(B);sc=3.3/abs(B).max();print('tile radius',abs(B).min(),abs(B).max());f=Flat()
    f.raw(r'\fill[quo!10] '+'--'.join('(%.3f,%.3f)'%(b.real*sc,b.imag*sc) for b in B[:-1])+'--cycle;');f.path(np.stack([B.real,B.imag],-1)*sc,'quol,line width=1.3pt')
    def ic(w,r=.30):
        d,ok=sol(w);th=2*np.pi*np.arange(5)/5+d;th=th-th.mean()+2*np.pi*.4+0*np.pi
        e=np.exp(1j*(th-np.angle(np.exp(1j*th)@np.array([1,0,0,0,0]))*0));V=np.cumsum(np.r_[0,e])[:5]*r;V-=V.mean();c=w*sc;V=V+c
        f.raw(r'\draw[draw=orb,fill=white,line width=.8pt,line join=round] '+'--'.join('(%.3f,%.3f)'%(v.real,v.imag) for v in V)+'--cycle;')
        for v in V: f.raw(r'\fill (%.3f,%.3f) circle(.8pt);'%(v.real,v.imag))
    ic(0);k=np.argmax(abs(B));a0=np.angle(B[k])
    R=lambda a:np.interp(a%(2*np.pi),np.linspace(0,2*np.pi,181),abs(B))
    for j in range(5):
        a=a0+2*np.pi*j/5;ic(.5*R(a)*np.exp(1j*a));ic(.999*R(a)*np.exp(1j*a));b=a+np.pi/5;ic(.57*R(b)*np.exp(1j*b));ic(.999*R(b)*np.exp(1j*b))
    f.save('tile')
def f9():
    f=Flat()
    f.raw(r'''\draw[black!70] (-1.9,0)--(1.9,0);\foreach \x/\l in {-.42/1,-.22/2,.02/3}{\fill[orb] (\x,0) circle(1.9pt);}\fill[orb] (1.25,0) circle(1.9pt) node[below=2pt]{$x_4$};\fill[lev] (-1.6,0) circle(1.9pt) node[below=2pt]{$x_5$};\node[orb,above,font=\scriptsize] at (-.2,.42){$x_1,x_2,x_3$};
\draw[black!50] (-.2,0) circle(.42);\draw[black!50] (-.5,.3)--(3.3,1.45) (-.05,-.4)--(3.6,-1.3);
\begin{scope}[shift={(4.6,0)}]\draw[fill=orb!5,draw=black!50] (0,0) circle(1.65);\draw[black!70] (-1.5,0)--(1.5,0);\foreach \x/\l in {-1.0/1,-.25/2,.75/3}{\fill[orb] (\x,0) circle(2.2pt) node[below=2pt]{$x_\l$};}\node[kp] at (0,.75){拡大鏡の中では\\3 点の比が見える};\end{scope}
\draw[ar] (6.6,0)--(7.5,0);\begin{scope}[shift={(9.6,0)}]\draw[black!70] (-1.8,0)--(1.8,0);\foreach \x/\l in {-1.3/1,-.55/2,.45/3}{\fill[orb] (\x,0) circle(2.2pt) node[below=2pt]{$x_\l$};}\fill[bad] (1.45,0) circle(3pt) node[below=2pt]{$x_4=x_5$};\node[kp] at (0,1.0){極限の配置};\end{scope}''');f.save('collide')
def f10():
    f=Flat();P=list(itertools.combinations(range(1,6),2))
    out=[(1,2),(3,4),(1,5),(2,3),(4,5)];inn=[(3,5),(2,5),(2,4),(1,4),(1,3)];pos={}
    for k in range(5):
        a=np.radians(90+72*k);pos[out[k]]=2.0*np.array([np.cos(a),np.sin(a)]);pos[inn[k]]=1.0*np.array([np.cos(a),np.sin(a)])
    n=0
    for a,b in itertools.combinations(P,2):
        if not set(a)&set(b): n+=1;f.raw(r'\draw[black!70,line width=.8pt] (%.3f,%.3f)--(%.3f,%.3f);'%(*pos[a],*pos[b]))
    assert n==15
    for p,q in pos.items(): s5=5 in p;f.raw(r'\node[circle,draw=%s,fill=%s,line width=1pt,inner sep=1.5pt,font=\small] at (%.3f,%.3f){$%d%d$};'%('bad' if s5 else 'quo','bad!12' if s5 else 'quo!10',*q,*p))
    f.save('petersen')
def f11():
    # 五角形と 2 本の対角線（扇形分割）
    X=mob(bary(PT2,np.ones(5)),PT2);V=np.vstack([[0,0,0],np.cumsum(X,0)[:-1]]);s=Scene(5.2,4.6,az=-60,el=62,scale=2.1,center=V.mean(0))
    for t,c in (((0,1,2),'#a9c3ef'),((0,2,3),'#dfe3ea'),((0,3,4),'#f3c493')):
        p=V[list(t)];s.surf(lambda u,v,p=p:tuple(p[0][k]+u*((1-v)*(p[1]-p[0])[k]+v*(p[2]-p[0])[k]) for k in range(3)),(0,1),(0,1),c,.85,amb=.75,spec=0)
    for k in range(5): s.tube(np.linspace(V[k],V[(k+1)%5],60),.03,BLUE,occl=True)
    for k in (2,3): s.tube(np.linspace(V[0],V[k],60),.022,RED,occl=True)
    for v in V: s.ball(v,.055,ORA,occl=True)
    for k,l in ((2,'$d_1$'),(3,'$d_2$')): q=s.proj((V[0]+V[k])/2)[0];s.raw(r'\node[bad,fill=white,fill opacity=.8,text opacity=1,inner sep=1pt] at (%.2f,%.2f){%s};'%(q[0],q[1]+.2,l))
    for k in range(5): q=s.proj((V[k]+V[(k+1)%5])/2)[0];d=q/np.linalg.norm(q);s.raw(r'\node at (%.2f,%.2f){$r_%d$};'%(*(q+d*.3),k+1))
    s.save('fan')
def f12():
    # 壁：一直線につぶれた五角形（r5=r1+r2+r3-r4 など）
    f=Flat()
    def seg(y,S,t):
        x=0;h=0
        for k,(l,sg) in enumerate(S):
            f.raw(r'\draw[%s,ar,line width=1.3pt] (%.2f,%.2f)--(%.2f,%.2f) node[midway,%s]{$r_%d$};'%('orb' if sg>0 else 'lev',x*1.7,y-h*.0+(.0 if sg>0 else -.13),(x+sg*l)*1.7,y+(.0 if sg>0 else -.13),'above' if sg>0 else 'below',k+1));x+=sg*l
        f.raw(r'\node[kp,anchor=west] at (5.9,%.2f){%s};'%(y-.05,t))
    seg(0,[(1,1),(1,1),(1,1),(1,-1),(2,-1)],'$r_1+r_2+r_3=r_4+r_5$：壁（$r_1=\\dots=r_4=1$ なら $r_5=2$）');f.save('wall')
if __name__=='__main__':
    for n in (sys.argv[1:] or ['f%d'%i for i in range(1,13)]): globals()[n]()
