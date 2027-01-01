from r3d import *
import sys,itertools
T=np.linspace(0,2*np.pi,241)
def cir(r,z=0,c=(0,0)): return np.stack([c[0]+r*np.cos(T),c[1]+r*np.sin(T),0*T+z],-1)
def arrow(f,x,y,vx,vy,st='orbl,smallar'): f.raw(r'\draw[%s] (%.3f,%.3f)--(%.3f,%.3f);'%(st,x-vx/2,y-vy/2,x+vx/2,y+vy/2))
def f1():
    # 等高線と流れ X=(-H_y,H_x)
    f=Flat()
    for r in (.4,.8,1.2): 
        f.raw(r'\draw[levl] (0,0) circle(%.2f);'%r)
        for a in np.arange(0,360,60)+r*40: a=np.radians(a);arrow(f,r*np.cos(a),r*np.sin(a),-np.sin(a)*.42*r/.8,np.cos(a)*.42*r/.8)
    f.raw(r'\node[kp] at (0,-1.75){$H=\frac12(x^2+y^2)$：回転};')
    x0=4.6
    for c in (.15,.55,1.1):
        t=np.linspace(np.log(c/1.35),np.log(1.35),50)
        for sx,sy in ((1,1),(1,-1),(-1,1),(-1,-1)):
            f.path(np.stack([x0+sx*np.exp(t),sy*c*np.exp(-t)],-1),'levl')
            k=np.sqrt(c)
            x,y=sx*k,sy*k; arrow(f,x0+x,y,-x*.4/k**.4,y*.4/k**.4)
    f.raw(r'\draw[levl] (%.2f,-1.35)--(%.2f,1.35) (%.2f,0)--(%.2f,0);'%(x0,x0,x0-1.35,x0+1.35))
    for a in (.8,-.8): arrow(f,x0+a,0,-np.sign(a)*.35,0);arrow(f,x0,a,0,np.sign(a)*.35)
    f.raw(r'\node[kp] at (%.2f,-1.75){$H=xy$：双曲的な流れ};'%x0)
    # 振り子 q''=-sin q。(x,y)=(p,q) ではなく、図は横 q、縦 p。ω=dp∧dq
    x0=10.6;sc=.62
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    q=np.linspace(-4.3,4.3,500);p=np.linspace(-2.6,2.6,400);Q,P=np.meshgrid(q,p);cs=plt.contour(Q,P,P**2/2+1-np.cos(Q),[.25,.9,1.6,2.0,2.8,3.9])
    for lv,segs in zip(cs.levels,cs.allsegs):
        for g in segs:
            if len(g)>8: f.path(np.stack([x0+g[:,0]*sc,g[:,1]*sc*.88],-1),'badl' if abs(lv-2)<1e-9 else 'levl')
    for (qq,pp) in ((0,.7),(0,1.34),(0,-1.34),(0,-.7),(0,2.37),(0,-2.37),(-3,1.85),(3,1.85),(-3,-1.85),(3,-1.85)): arrow(f,x0+qq*sc,pp*sc*.88,np.sign(pp)*.4,0)
    f.raw(r'\node[kp] at (%.2f,-1.75){$H=\frac12p^2+1-\cos q$：振り子};'%x0)
    f.save('ham')
def f2():
    # 球面と円柱：高さ＝面積
    s=Scene(6.4,5.8,az=20,el=18,scale=2.05)
    zs=[-1,-.6,-.2,.2,.6,1]
    def cf(U,V,x,y,z): 
        k=np.clip(((z+1)/.4).astype(int),0,4); c=np.where((k%2==0)[...,None],rgb('#f6cfa6'),rgb(PALE)); return c
    s.surf(sphere(),(0,np.pi),(0,2*np.pi),PALE,1,amb=.78,spec=.03,colf=cf)
    def cm(u,v,x,y,z): return ((np.clip(((z+1)/.4).astype(int),0,4)%2==0))
    s.surf(lambda u,v:(np.cos(v),np.sin(v),u),(-1,1),(0,2*np.pi),'#e8a765',.22,amb=.9,spec=0,mask=cm,occl=False)
    s.surf(lambda u,v:(np.cos(v),np.sin(v),u),(-1,1),(0,2*np.pi),'#b9c6dd',.16,amb=.9,spec=0,mask=lambda *a:~cm(*a),occl=False)
    for z in zs:
        s.curve(cir(1,z),'black!45,line width=.5pt',hid=None); 
        if abs(z)<1: s.curve(cir(np.sqrt(1-z*z),z),'orbl',hid=None)
    L=np.array([(np.cos(a),np.sin(a),0) for a in (np.radians(110),np.radians(290))])
    for p in L: a=s.proj(p+[0,0,-1])[0];b=s.proj(p+[0,0,1])[0];s.raw(r'\draw[black!45] (%.3f,%.3f)--(%.3f,%.3f);'%(*a,*b))
    b=[s.proj(L[0]+[0,0,z])[0] for z in (.2,.6)]; x=b[0][0]+.12
    s.raw(r'\draw[lev,decorate,decoration={brace,mirror,amplitude=3pt}] (%.3f,%.3f)--(%.3f,%.3f) node[midway,right=4pt,kp,text=lev]{高さの差 $h$};'%(x,b[0][1],x,b[1][1]))
    a=s.proj((0,0,1))[0];s.raw(r'\draw[black!70,ar] (%.3f,%.3f)--+(0,.85) node[right]{$z$};\draw[orbl,smallar] (%.3f,%.3f) arc(200:520:.28 and .09);'%(a[0],a[1],a[0]-.28,a[1]+.45))
    s.save('archi')
def f3():
    # CP^2 の三角形：各点の上のトーラスを絵で置く。点 (a,b) の上は |z1|,|z2| が sqrt(2a),sqrt(2b) のトーラス
    f=Flat();A=5.2
    f.raw(r'\fill[quo!12] (0,0)--(%.2f,0)--(0,%.2f)--cycle;\draw[quol] (0,0)--(%.2f,0)--(0,%.2f)--cycle;'%(A,A,A,A))
    pts=[(1.15,1.15,.34,.13),(2.75,1.0,.38,.09),(1.05,2.75,.25,.165)]
    for k,(x,y,R,r) in enumerate(pts):
        s=Scene(1.5,1.15,az=-60,el=38,scale=1.25,dpi=700)
        s.surf(lambda u,v:((R+r*np.cos(v))*np.cos(u),(R+r*np.cos(v))*np.sin(u),r*np.sin(v)),(0,2*np.pi),(0,2*np.pi),'#8fb0e6',1,amb=.5,lines=([2*np.pi*(-.02+.94)],[1.1],.028,'#c8600a'))
        s.image('tor%d.png'%k);f.raw(r'\node[inner sep=0] at (%.2f,%.2f){\includegraphics[width=1.5cm]{fig/tor%d.png}};'%(x,y,k))
    for (x,y) in ((2.5,0),(0,2.4),(2.6,2.6)): f.raw(r'\fill[white] (%.2f,%.2f) circle(.27);\draw[orbl,line width=1.3pt] (%.2f,%.2f) ellipse(.25 and .14);'%(x,y,x,y))
    for (x,y) in ((0,0),(A,0),(0,A)): f.raw(r'\fill[bad] (%.2f,%.2f) circle(2.4pt);'%(x,y))
    f.raw(r'\node[kp,text=bad,anchor=west] at (%.2f,.12){頂点の上：1 点\\{[0:1:0]}};\node[kp,text=orb,anchor=west] at (3.0,2.75){辺の上：円周（$|z_i|$ の 1 つが $0$）};\node[kp,text=orb,anchor=west] at (3.6,1.75){内部の上：トーラス $T^2$};'%(A+.15))
    f.raw(r'\node[below] at (%.2f,-.2){$\mu_1$};\node[left] at (-.25,%.2f){$\mu_2$};'%(A*.75,A*.8))
    f.save('cp2tori')
def f4():
    # 多角形の画廊
    f=Flat()
    def poly(x,P,t,lab=()):
        P=np.array(P,float)+[x,0];f.raw(r'\fill[quo!12] '+'--'.join('(%.2f,%.2f)'%tuple(a) for a in P)+'--cycle;');f.path(P,'quol',cyc=True)
        for a in P: f.raw(r'\fill[bad] (%.2f,%.2f) circle(1.5pt);'%tuple(a))
        f.raw(r'\node[kp,anchor=north] at (%.2f,-.25){%s};'%(x+P[:,0].max()/2-x/2,t))
    f.raw(r'\draw[quol] (0,.8)--(1.6,.8);\fill[bad] (0,.8) circle(1.5pt) (1.6,.8) circle(1.5pt);\node[kp,anchor=north] at (.8,-.25){$\CP^1=S^2$};')
    poly(2.9,[(0,0),(1.8,0),(0,1.8)],r'$\CP^2$');poly(5.9,[(0,0),(1.9,0),(1.9,1.3),(0,1.3)],r'$S^2\times S^2$')
    poly(9.0,[(0,0),(2.4,0),(1.3,1.1),(0,1.1)],r'$\CP^2$ を 1 点でブローアップ');poly(12.6,[(.6,0),(1.8,0),(1.8,.6),(1.2,1.2),(0,1.2),(0,.6)],r'$\CP^2$ を 3 点でブローアップ')
    f.save('polys')
def f5():
    # よい角とわるい角
    f=Flat(.62)
    for x,w,t,o in ((0,(0,1),'よい角：格子の基底になる','quo'),(9.5,(-1,2),'わるい角：基底にならない','bad')):
        P=[(0,0),(4,0),(4+4*min(w[0],0)*0,3.9),(w[0]*3.9/w[1],3.9)]
        f.raw(r'\fill[%s!10] '%o+'--'.join('(%.2f,%.2f)'%((x+a)*.62,b*.62) for a,b in [(0,0),(4.4,0),(4.4,4.2),(w[0]*4.2/w[1],4.2)])+'--cycle;')
        for i in range(-2,5):
            for j in range(0,5): f.raw(r'\fill[black!55] (%.2f,%.2f) circle(1pt);'%((x+i)*.62,j*.62))
        f.raw(r'\draw[%s,line width=1pt] (%.2f,0)--(%.2f,0) (%.2f,0)--(%.2f,%.2f);'%(o,x*.62,(x+4.4)*.62,x*.62,(x+w[0]*4.2/w[1])*.62,4.2*.62))
        f.raw(r'\draw[ar,orb,line width=1.2pt] (%.2f,0)--(%.2f,0);\draw[ar,orb,line width=1.2pt] (%.2f,0)--(%.2f,%.2f);'%(x*.62,(x+1)*.62,x*.62,(x+w[0])*.62,w[1]*.62))
        f.raw(r'\node[kp] at (%.2f,-.55){%s};'%((x+1.2)*.62,t))
        if w[0]<0: f.raw(r'\fill[bad] (%.2f,%.2f) circle(2.6pt);\node[kp,text=bad,anchor=west] at (%.2f,%.2f){2 本の矢印では\\作れない格子点};\draw[bad] (%.2f,%.2f)--(%.2f,%.2f);'%(x*.62,1*.62,(x+4.7)*.62,2.0*.62,(x+.15)*.62,1.05*.62,(x+4.7)*.62,2.0*.62))
    f.save('corners')
def f6():
    # Schur–Horn：固有値 (3,1,0) の Hermite 行列の対角成分
    rng=np.random.default_rng(1);N=3000000;lam=np.array([3.,1.,0.])
    A=rng.normal(size=(N,3))+1j*rng.normal(size=(N,3));B=rng.normal(size=(N,3))+1j*rng.normal(size=(N,3))
    A/=np.linalg.norm(A,axis=1,keepdims=True);B-=(np.conj(A)*B).sum(1,keepdims=True)*A;B/=np.linalg.norm(B,axis=1,keepdims=True)
    D=lam[0]*abs(A)**2+lam[1]*abs(B)**2
    e1=np.array([1,-1,0])/2**.5;e2=np.array([1,1,-2])/6**.5
    X=D@e1;Y=D@e2;W,Hh=5.0,4.6;sc=1.02;n=240
    H,_,_=np.histogram2d(Y*sc,X*sc,bins=(int(n*Hh/W),n),range=((-Hh/2,Hh/2),(-W/2,W/2)))
    from scipy.ndimage import gaussian_filter
    H=gaussian_filter(H,1.1);h=H/H.max();c0=np.array([1,1,1.]);c1=rgb('#2456b8');c=c0+(c1-c0)*(.10+.75*h)[...,None]
    img=np.concatenate([c,(H>H.max()*.004)[...,None]],-1)[::-1]
    Image.fromarray((img*255).astype('uint8'),'RGBA').resize((1000,int(1000*Hh/W)),Image.BICUBIC).save('schur.png')
    f=Flat();f.raw(r'\node[inner sep=0] at (0,0){\includegraphics[width=5cm]{fig/schur.png}};')
    P={p:sc*np.array([np.array([lam[i] for i in p])@e1,np.array([lam[i] for i in p])@e2]) for p in itertools.permutations(range(3))}
    for a,b in itertools.combinations(P,2):
        if sum(x!=y for x,y in zip(a,b))==2:
            vals={a[i] for i in range(3) if a[i]!=b[i]}; hexe=vals!={0,2}
            f.raw(r'\draw[%s] (%.3f,%.3f)--(%.3f,%.3f);'%('quol' if hexe else 'black!75,line width=.6pt',*P[a],*P[b]))
    for p,q in P.items():
        d=q/np.linalg.norm(q);f.raw(r'\fill[bad] (%.3f,%.3f) circle(1.9pt);\node[font=\scriptsize] at (%.3f,%.3f){$(%s)$};'%(*q,*(q+d*np.array([.55,.3])),','.join('%d'%lam[i] for i in p)))
    f.save('schurhorn')
def f7():
    # 接空間の分解：軌道・J軌道・のこり
    f=Flat()
    f.raw(r'''\begin{scope}[x={(1cm,-.12cm)},y={(.55cm,.42cm)},z={(0cm,1cm)}]
\fill[lev!14] (-2.3,-1.5,0)--(2.3,-1.5,0)--(2.3,1.9,0)--(-2.3,1.9,0)--cycle;\draw[lev!70] (-2.3,-1.5,0)--(2.3,-1.5,0)--(2.3,1.9,0)--(-2.3,1.9,0)--cycle;
\draw[orbl,line width=1.4pt,ar] (0,0,0)--(1.75,0,0) node[below=1pt]{$X_\xi$};\draw[orbl,densely dashed] (-2.2,0,0)--(0,0,0);
\draw[black!70,line width=1.2pt,ar] (0,0,0)--(0,1.55,0) node[above right=-2pt]{$\mathcal S$};
\draw[quol,line width=1.4pt,ar] (0,0,0)--(0,0,1.7) node[right]{$-JX_\xi$};
\fill (0,0,0) circle(1.6pt) node[below left]{$p$};
\node[lev,anchor=west] at (2.45,.2,0){$\ker\dd\mu_p=(T_pGp)^\omega$};\node[orb,anchor=east,align=right,font=\footnotesize] at (-2.4,-.1,0){軌道の方向\\ $T_pGp$};
\node[quo,anchor=west,font=\footnotesize] at (.2,0,1.25){\quad$\mu$ が増える向き};\end{scope}''')
    f.save('tangent')
def f8():
    # 角運動量
    s=Scene(5.2,4.4,az=-58,el=20,scale=1.15,center=(.3,.2,.3))
    a=np.linspace(0,2*np.pi,241);e1=np.array([1.5,0,-.35]);e2=np.array([0,1.15,.2])
    s.surf(lambda u,v:tuple(u*(np.cos(v)*e1[i]+np.sin(v)*e2[i]) for i in range(3)),(0,1),(0,2*np.pi),'#dbe6f7',.8,amb=.9,spec=0)
    P=np.outer(np.cos(a),e1)+np.outer(np.sin(a),e2);s.curve(P,'orbl')
    t=.9;q=np.cos(t)*e1+np.sin(t)*e2;p=-np.sin(t)*e1+np.cos(t)*e2;L=np.cross(q,p)
    o=s.proj((0,0,0))[0]
    for v0,v1,st,l,pos in ((0*q,q,'black','$q$','right=1pt'),(q,q+.75*p,'lev','$p$','right'),(0*q,L*.95,'quo',r'$\mu(q,p)=q\times p$','right')):
        x,y=s.proj(v0)[0],s.proj(v1)[0];s.raw(r'\draw[ar,%s,line width=1.1pt] (%.3f,%.3f)--(%.3f,%.3f) node[%s]{%s};'%(st,*x,*y,pos,l))
    s.raw(r'\fill (%.3f,%.3f) circle(1.5pt);'%tuple(o));s.save('angmom')
if __name__=='__main__':
    for n in (sys.argv[1:] or ['f%d'%i for i in range(1,9)]): globals()[n]()
