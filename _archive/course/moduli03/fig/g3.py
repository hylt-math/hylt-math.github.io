from common3 import *
PI=np.pi
CUB=[(0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1)];ED=[(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
def box(s,lo,hi,st='draw=black!35,line width=.4pt'):
    for a,b in ED: s.curve(np.linspace([lo+(hi-lo)*v for v in CUB[a]],[lo+(hi-lo)*v for v in CUB[b]],20),st,hid='opacity=.45')
K=lambda x,y,z:x*x+y*y+z*z-x*y*z-2
def levmesh(k,R=2.0,n=90,comp=None,lo=None):
    r=R*1.0;g=np.linspace(-r,r,n);X,Y,Z=np.meshgrid(g,g,g,indexing='ij');V,F,_,_=marching_cubes(K(X,Y,Z),k,spacing=(g[1]-g[0],)*3);return V-r,F
def pil(u,v): return 2*np.cos(u),2*np.cos(v),2*np.cos(u+v)
def pillowmesh(n=160):
    """枕（κ=2 のコンパクトな成分）を (α,β) の半分の正方形で描く"""
    return None
COLS=['#8fd0b8','#a5d3c0','#bcdccb','#d3e6d7','#e9efe2']
def checker(u,v,m=6): return ((np.floor(u/(PI/m)).astype(int)+np.floor(v/(PI/m)).astype(int))%2)[...,None]*(rgb('#7cc4a9')-rgb('#d8efe4'))+rgb('#d8efe4')
def pillow():
    f=Flat(1.)
    S=3.2;f.raw(r'\begin{scope}[shift={(-5.1,-1.6)}]')
    f.raw(r'\fill[quo!14] (0,0) rectangle (%.2f,%.2f);\draw[black!60] (0,0) rectangle (%.2f,%.2f);'%(S,S/2,S,S))
    f.raw(r'\draw[quol] (0,%.2f)--(%.2f,%.2f);\fill (%.2f,%.2f) circle(1.1pt) node[below right=2pt and -1pt,kp]{$180^\circ$ 回転\\の中心};'%(S/2,S,S/2,S/2,S/2))
    for i in range(3):
        for j in range(3): f.raw(r'\fill[bad] (%.2f,%.2f) circle(1.7pt);'%(i*S/2,j*S/2))
    f.raw(r'\draw[orbl,smallar] (.75,.5) .. controls (.95,1.2) and (2.2,1.9) .. (%.2f,%.2f);\fill[orb] (.75,.5) circle(1.6pt) (%.2f,%.2f) circle(1.6pt);'%(S-.79,S-.55,S-.75,S-.5))
    f.raw(r'\node[below] at (0,0){$0$};\node[below] at (%.2f,0){$\pi$};\node[below=9pt] at (1.6,0){$\alpha$};\node[left=9pt] at (0,2.3){$\beta$};\node[below] at (%.2f,0){$2\pi$};\node[left] at (0,%.2f){$\pi$};\node[left] at (0,%.2f){$2\pi$};\end{scope}'%(S/2,S,S/2,S))
    f.raw(r'\draw[ar,black!60] (-1.6,0)--(-.8,0);')
    # 中間：円柱をつぶす途中
    for k,(w,x) in enumerate(((1.,1.35),)):
        pass
    s=Scene(5.2,4.9,az=28,el=20,scale=.92);s.surf(pil,(0,2*PI),(0,PI),PALE,colf=lambda u,v,x,y,z:checker(u,v),lines=([],[],.01,'#000000'),amb=.5)
    for a,b,t,p in ((0,0,'$(1,1)$','above right=1pt'),(PI,0,'$(-1,1)$','right=3pt'),(0,PI,'$(1,-1)$','below=3pt'),(PI,PI,'$(-1,-1)$','above left=1pt')):
        P=pil(a,b);s.dot(P,'circle,fill=bad,inner sep=1.5pt');s.label(P,t,p)
    put(f,s,'pillow',2.1,0);f.raw(r'\node[kp] at (-3.5,-2.6){対角成分の角度 $(\alpha,\beta)$ の全体};\node[kp] at (2.1,-3.0){枕。角は $(A,B)=(\pm1,\pm1)$};');f.save('pillow')
def cubics():
    f=Flat(1.);V0=[(2,r'$\kappa=2$'),(1,r'$\kappa=1$'),(0,r'$\kappa=0$'),(-1,r'$\kappa=-1$'),(-1.98,r'$\kappa\to-2$')]
    for i,(k,t) in enumerate(V0):
        s=Scene(3.3,3.5,az=28,el=20,scale=.62);box(s,-2,2)
        if k==2: s.surf(pil,(0,2*PI),(0,PI),'#8fd0b8',amb=.5)
        else:
            V,F=levmesh(k);V,F=cut(V,F,lambda V:(np.abs(V)<1.999).all(1) & ((V**2).sum(1)<8.5));s.mesh(V,F,'#8fd0b8',amb=.5)
        if k==2:
            for a,b in ((0,0),(PI,0),(0,PI),(PI,PI)): s.dot(pil(a,b),'circle,fill=bad,inner sep=1.3pt')
        put(f,s,'cu%d'%i,3.12*i,0);f.raw(r'\node[kp] at (%.2f,-1.95){%s};'%(3.12*i,t))
    f.save('cubics')
def cayley():
    f=Flat(1.)
    for i,k in enumerate((2,-2)):
        s=Scene(7.3,6.8,az=28,el=18,scale=.52);R=5.4
        V,F=levmesh(k-.0005 if k==2 else k+.0005,R=R,n=190)
        if k==2:
            out=lambda V:(np.abs(V).max(1)>=2.0)&((V**2).sum(1)<44);V,F=cut(V,F,out)
            s.mesh(V,F,'#e9a565',alpha=.62,amb=.55,layers=5);s.surf(pil,(0,2*PI),(0,PI),PALE,colf=lambda u,v,x,y,z:checker(u,v),amb=.5)
            for a,b in ((0,0),(PI,0),(0,PI),(PI,PI)): s.dot(pil(a,b),'circle,fill=bad,inner sep=1.5pt')
        else:
            V,F=cut(V,F,lambda V:((V**2).sum(1)<44)&((V**2).sum(1)>1));s.mesh(V,F,'#e9a565',alpha=.8,amb=.55,layers=5);s.dot((0,0,0),'circle,fill=quo,inner sep=2pt')
        put(f,s,'cay%d'%i,7.5*i,0)
    f.raw(r'\node[kp] at (0,-3.5){$x^2+y^2+z^2-xyz=4$（$\kappa=2$）\\真ん中の枕が $\SU(2)$、外の 4 枚が $\SL_2(\R)$};\node[kp] at (7.5,-3.5){$x^2+y^2+z^2-xyz=0$（$\kappa=-2$）\\真ん中は 1 点、外の 1 枚が第2巻の $\cT_{1,1}$};');f.save('cayley')
def sph(th): return None
def sphtri():
    f=Flat(1.)
    # SU(2) の共役類
    s=Scene(4.6,4.6,az=30,el=18,scale=2.05)
    for r,c,a in ((.33,'#2456B8',.9),(.66,'#5f8ad8',.42),(1.0,'#a8c4ee',.25)): s.surf(sphere(r),(0,PI),(0,2*PI),c,alpha=a,amb=.6)
    put(f,s,'conj',-.2,0)
    f.raw(r'\node[kp] at (-.2,-2.75){$\SU(2)=S^3$ を、軸の向きと角度 $\theta$ で描く。\\いちばん外の球面は、全体で $-1$};\node[white,font=\small] at (-.2,0){$1$};\draw[->,black!70] (-.2,-.25)--(.9,-1.9) node[pos=.62,right,font=\small]{$\theta$};')
    # 球面三角形
    s=Scene(5.2,5.0,az=38,el=30,scale=2.3);s.surf(sphere(1),(0,PI),(0,2*PI),PALE,amb=.55)
    nz=lambda v:np.array(v,float)/np.linalg.norm(v);p=[nz((1,-.25,.1)),nz((.35,1,.15)),nz((.55,.3,1))]
    def tri(u,v):
        A=p[2];B=p[0]*(1-v)[...,None]+p[1]*v[...,None];Q=A*(1-u)[...,None]+B*u[...,None];Q=Q/np.linalg.norm(Q,axis=-1,keepdims=True)*1.004;return Q[...,0],Q[...,1],Q[...,2]
    s.surf(tri,(0,1),(0,1),'#f6c99c',amb=.6)
    for i in range(3): s.curve(slerp(p[i],p[(i+1)%3])*1.006,'draw=black!75,line width=.8pt')
    lab=[r'$\theta_1$',r'$\theta_2$',r'$\pi-\theta_3$'];col=['orb','orb','lev']
    for i in range(3):
        a,b,c=p[i],p[(i+1)%3],p[(i+2)%3];e1=nz(b-(b@a)*a);e2=nz(c-(c@a)*a);w=np.arccos(e1@e2);e3=nz(e2-(e2@e1)*e1);t=np.linspace(0,w,30)[:,None]
        s.curve((a*np.cos(.26)+np.sin(.26)*(np.cos(t)*e1+np.sin(t)*e3))*1.008,'draw=%s,line width=1.2pt'%col[i]);m=nz(nz(e1+e2)*.5+a);s.label(m*1.01,lab[i],'',st='font=\\small,text=%s!80!black'%col[i])
        s.dot(a*1.005);s.curve(np.stack([a*(1.0+k) for k in np.linspace(0,.16,6)]),'draw=black!75,line width=.9pt',bias=1)
        s.label(a*1.16,['$N_1$','$N_2$','$-N_3$'][i],['left=1pt','right=1pt','above=1pt'][i])
    put(f,s,'sphtri',6.1,0);f.raw(r'\node[kp] at (6.1,-2.75){軸 $N_i$ のまわりの $2\theta_i$ 回転\\3 つが、打ち消し合う};');f.save('sphtri')
def tet(s,lab=True,fill=True,R=PI,alpha=.5):
    T=[(0,0,0),(R,R,0),(R,0,R),(0,R,R)]
    if fill:
        for i in range(4):
            a,b,c=[np.array(T[j],float) for j in range(4) if j!=i];s.surf(lambda u,v,a=a,b=b,c=c:tuple(a[k]*(1-u)+u*((1-v)*b[k]+v*c[k]) for k in range(3)),(0,1),(0,1),'#8fd0b8',alpha=alpha,amb=.7,spec=.05)
    for i in range(4):
        for j in range(i): s.curve(np.linspace(T[i],T[j],30),'draw=quo,line width=1pt',hid='densely dashed,opacity=.6')
    return T
def tetra():
    f=Flat(1.);s=Scene(6.6,5.8,az=24,el=17,scale=1.12,center=(PI/2,PI/2,PI/2));box(s,0,PI);T=tet(s)
    for p,t,o in zip(T,(r'$(0,0,0)$',r'$(\pi,\pi,0)$',r'$(\pi,0,\pi)$',r'$(0,\pi,\pi)$'),('below left','below=2pt','left=2pt','above right')): s.dot(p,'circle,fill=bad,inner sep=1.5pt');s.label(p,t,o,st='fill=white,fill opacity=.8,text opacity=1,inner sep=1pt')
    s.label((PI*.6,0,0),r'$\theta_1$','below left=2pt,text=black!60,fill=white,inner sep=1pt');s.label((PI,PI*.55,0),r'$\theta_2$','below=3pt,text=black!60');s.label((PI,0,PI*.5),r'$\theta_3$','left=2pt,text=black!60')
    put(f,s,'tetra',0,0);f.save('tetra')
def loops():
    f=Flat(1.)
    s=Scene(5.6,4.2,az=-62,el=34,scale=1.55,center=(0,0,0));R,r=1.,.45
    tor=lambda u,v:((R+r*np.cos(v))*np.cos(u),(R+r*np.cos(v))*np.sin(u),r*np.sin(v))
    u0,v0=-.95,1.0;hole=lambda U,V,*a:(((U-u0)*1.15)**2+((V-v0)*.62)**2)>.045*2.2
    s.surf(tor,(-PI,PI),(-PI,PI),SKY,mask=hole,amb=.5,back='#e7eefb')
    t=np.linspace(0,2*PI,160);c=lambda u,v:np.stack(np.broadcast_arrays(*[1.0*q for q in tor(u,v)]),-1)
    s.curve(c(t,2.25+0*t)*1.003,'draw=orb,line width=1.2pt');s.curve(c(-1.9+0*t,t)*1.003,'draw=quo,line width=1.2pt')
    th=np.linspace(0,2*PI,120);q=np.sqrt(.099);s.curve(c(u0+q/1.15*np.cos(th),v0+q/.62*np.sin(th)),'draw=lev,line width=1.3pt',bias=.12)
    s.label(c(np.array([.6]),np.array([2.25]))[0],'$a$','above=2pt,text=orb');s.label(c(np.array([-1.9]),np.array([-.2]))[0],'$b$','below left=1pt,text=quo');s.label(c(np.array([u0]),np.array([v0]))[0],'$c$','right=12pt,text=lev!80!black');put(f,s,'loops',0,0)
    # 四角形の展開
    f.raw(r'\begin{scope}[shift={(5.4,-1.3)}]\fill[blue!7] (0,0) rectangle (2.6,2.6);\fill[white] (1.3,1.3) circle(.5);\draw[levl,-{Stealth[length=2mm]}] (1.8,1.3) arc[start angle=0,end angle=356,radius=.5];\node[text=lev!80!black] at (1.3,1.3){$c$};')
    f.raw(r'\draw[orbl,ar,line width=1.1pt] (0,0)--(1.5,0);\draw[orbl,line width=1.1pt] (1.4,0)--(2.6,0);\draw[orbl,ar,line width=1.1pt] (0,2.6)--(1.5,2.6);\draw[orbl,line width=1.1pt] (1.4,2.6)--(2.6,2.6);\draw[quol,ar,line width=1.1pt] (0,0)--(0,1.5);\draw[quol,line width=1.1pt] (0,1.4)--(0,2.6);\draw[quol,ar,line width=1.1pt] (2.6,0)--(2.6,1.5);\draw[quol,line width=1.1pt] (2.6,1.4)--(2.6,2.6);\node[below,text=orb] at (1.3,0){$a$};\node[above,text=orb] at (1.3,2.6){$a$};\node[left,text=quo] at (0,1.3){$b$};\node[right,text=quo] at (2.6,1.3){$b$};\end{scope}')
    f.raw(r'\node[kp] at (6.7,-2.05){縁を 1 周すると $aba^{-1}b^{-1}$、\\これは真ん中の $c$ と同じ};');f.save('loops')
if __name__=='__main__': run(globals())
