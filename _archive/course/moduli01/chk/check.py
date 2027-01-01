# 本文の計算を、別の方法で確かめる
import numpy as np, itertools, math
from scipy.optimize import minimize, linprog
from scipy.integrate import quad
from scipy.spatial import ConvexHull, HalfspaceIntersection
import warnings;warnings.filterwarnings('ignore')
rng=np.random.default_rng(1);ok=lambda n,c:print(('OK ' if c else 'NG ')+n)
# 1 モーメント写像の符号：dμ(Y)=-ω(X,Y)
def fd(f,p,v,h=1e-5):return (f(p+h*v)-f(p-h*v))/(2*h)
n=4;w=np.array([1,2,-1,3]);z=rng.normal(size=n)+1j*rng.normal(size=n);Y=rng.normal(size=n)+1j*rng.normal(size=n)
om=lambda a,b:np.imag(np.vdot(a,b))
ok('mu C^n',abs(fd(lambda q:.5*(w*abs(q)**2).sum(),z,Y)+om(1j*w*z,Y))<1e-6)
A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));xi=A-A.conj().T
ok('mu U(n)',abs(fd(lambda q:(-.5j*np.vdot(q,xi@q)).real,z,Y)+om(xi@z,Y))<1e-6)
def sph():
    x=rng.normal(size=3);x/=np.linalg.norm(x);b=rng.normal(size=3);b-=x*(x@b);return x,b
x,b=sph();e=rng.normal(size=3);o2=lambda x,a,b:-x@np.cross(a,b)
ok('mu S^2',abs((b@e)+o2(x,np.cross(e,x),b))<1e-9)
th,ph=.7,1.1;st=np.sin(th);X=lambda z,f:np.array([math.sqrt(1-z*z)*math.cos(f),math.sqrt(1-z*z)*math.sin(f),z]);h=1e-5
a=(X(.3+h,1)-X(.3-h,1))/(2*h);c=(X(.3,1+h)-X(.3,1-h))/(2*h);ok('omega=dz^dphi',abs(o2(X(.3,1),a,c)-1)<1e-6)
q,p,dq,dp=rng.normal(size=(4,3));ang=e@(np.cross(dq,p)+np.cross(q,dp));Xq,Xp=np.cross(e,q),np.cross(e,p)
ok('mu angular',abs(ang+(Xp@dq-dp@Xq))<1e-9)
# CP2（S^5 を割った形）：μ=c|z_i|²/|z|²、ω は半径 √(2c) の S^5 から
# 2 四元数
Z=rng.normal(size=2)+1j*rng.normal(size=2);V=rng.normal(size=2)+1j*rng.normal(size=2);Xq=np.array([1j*Z[0],-1j*Z[1]])
dzdw=lambda a,b:a[0]*b[1]-a[1]*b[0]
ok('mu_JK',abs(fd(lambda q:-1j*q[0]*q[1],Z,V)+dzdw(Xq,V))<1e-6)
I=lambda v:1j*v
g=lambda a,b:np.real(np.vdot(a,b))
J=lambda v:np.array([-np.conj(v[1]),np.conj(v[0])])
ok('omega_J=Re dz^dw',abs(g(J(Xq),V)-dzdw(Xq,V).real)<1e-9);ok('omega_K=Im',abs(g(I(J(Xq)),V)-dzdw(Xq,V).imag)<1e-9)
ok('J^2=-1,IJ=-JI',np.allclose(J(J(V)),-V) and np.allclose(I(J(V)),-J(I(V))))
# 3 球面 S（EH）の面積：点 (√(2s),0)… z1²/2=s, |z2|²/2=c-s, w=0 を積分
c0=1.7;N=400;S=lambda s,t:np.array([math.sqrt(2*s)*np.exp(1j*t),math.sqrt(2*(c0-s))])
f=lambda s:om((S(s+1e-6,.3)-S(s-1e-6,.3))/2e-6,(S(s,.3+1e-6)-S(s,.3-1e-6))/2e-6)
ok('EH area 2πc',abs(abs(quad(f,1e-4,c0-1e-4)[0]*2*math.pi)-2*math.pi*c0)<2e-2)
# 4 スピンドル：S^3 の軌道間距離から h を測る
for P,Q in((1,2),(1,3),(2,3)):
    t=.6;u=np.array([math.cos(t),math.sin(t)],complex);X0=np.array([1j*P*u[0],1j*Q*u[1]]);n1=np.array([1j*u[0],0]);n1=n1-X0*g(X0,n1)/g(X0,X0)
    # トーラスの中で X に垂直な幅 = 面積/長さ
    L=2*math.pi*np.linalg.norm(X0);ar=4*math.pi**2*math.cos(t)*math.sin(t);hh=ar/L/(2*math.pi)
    H=lambda t:math.cos(t)*math.sin(t)/math.sqrt(P**2*math.cos(t)**2+Q**2*math.sin(t)**2)
    d=1e-3;K=quad(lambda t:-(H(t+d)-2*H(t)+H(t-d))/d**2,0,math.pi/2)[0]*2*math.pi
    # 軌道の間の最短距離（数値）：ψ を少し動かした軌道との距離
    eps=1e-3;v=u*np.array([np.exp(1j*eps),1]);ts=np.linspace(-.05,.05,200001);orb=np.array([v[0]*np.exp(1j*P*ts),v[1]*np.exp(1j*Q*ts)])
    dist=np.sqrt(abs(orb[0]-u[0])**2+abs(orb[1]-u[1])**2).min();psi=eps*Q  # (a,b)->q a - p b が商の座標
    ok(f'spindle {P,Q}',abs(hh-H(t))<1e-12 and abs(dist/psi-H(t))<1e-4 and abs(K-2*math.pi*(1/P+1/Q))<1e-2)
# 5 立方体の切り口の面積
def V(c):return c*c/2 if c<1 else (-c*c+3*c-1.5 if c<2 else (3-c)**2/2)
def area(hs,pt):
    return ConvexHull(HalfspaceIntersection(np.array(hs,float),np.array(pt,float)).intersections).volume
good=all(abs(area([[-1,0,0],[1,0,-1],[0,-1,0],[0,1,-1],[1,1,-c],[-1,-1,c-1]],[c/3,c/3])-V(c))<1e-9 for c in(.4,.9,1.2,1.5,1.8,2.3,2.8));ok('cube slices',good)
# 6 五角形：Λの面積と、符号つきの和の公式
def volP(r):
    n=len(r);s=0
    for k in range(n+1):
        for I in itertools.combinations(range(n),k):
            e=sum(r[i] for i in I)-sum(r[i] for i in range(n) if i not in I)
            if e>0:s+=(-1)**(n-k)*e**(n-3)
    return -s/(2*math.factorial(n-3))      # (2π)^{n-3} を除いた体積
def tor(r):
    r1,r2,r3,r4,r5=r;hs=[[1,0,-(r1+r2)],[-1,0,abs(r1-r2)],[0,1,-(r4+r5)],[0,-1,abs(r4-r5)],[-1,-1,r3],[1,-1,-r3],[-1,1,-r3]]
    A=np.array(hs,float);nn=np.linalg.norm(A[:,:2],axis=1)
    R=linprog([0,0,-1],A_ub=np.c_[A[:,:2],nn],b_ub=-A[:,2],bounds=[(None,None)]*2+[(0,None)])
    if R.status or R.x[2]<1e-9:return 0
    return area(hs,R.x[:2])
g2=True
for _ in range(60):
    r=rng.uniform(.3,1.6,5);g2&=abs(tor(r)-max(volP(r),0))<1e-7
ok('pentagon area vs signed sum (60)',g2)
VV=lambda s:(4-s)**2/2-(2*(2-s)**2 if s<2 else 0)
ok('V(r5)',all(abs(VV(s)-volP((1,1,1,1,s)))<1e-9 and abs(VV(s)-tor((1,1,1,1,s)))<1e-9 for s in(.3,.8,1,1.5,2.4,3.3)))
quadok=True
for _ in range(200):
    r=rng.uniform(.3,1.6,4);L=min(r[0]+r[1],r[2]+r[3])-max(abs(r[0]-r[1]),abs(r[2]-r[3]));quadok&=abs(max(L,0)-max(volP(r),0))<1e-9
ok('quadrilateral length (200)',quadok)
# 7 配置の安定性：f の最小化と条件 (7)
def bal(v,r):
    def F(p):
        H=np.array([[p[0],p[1]+1j*p[2]],[p[1]-1j*p[2],-p[0]]]);w,U=np.linalg.eigh(H);G=U@np.diag(np.exp(w))@U.conj().T;y=v@G.T
        return (r*np.log((abs(y)**2).sum(1))).sum(),y
    R=minimize(lambda p:F(p)[0],np.zeros(3),method='BFGS',options={'gtol':1e-9,'maxiter':300});y=F(R.x)[1]
    q=y/np.linalg.norm(y,axis=1)[:,None];x=np.c_[2*np.real(q[:,0]*q[:,1].conj()),2*np.imag(q[:,0].conj()*q[:,1]),abs(q[:,0])**2-abs(q[:,1])**2]
    return np.linalg.norm((r[:,None]*x).sum(0)),np.linalg.norm(R.x)
good=0;tot=0
for _ in range(40):
    n=rng.integers(4,7);lab=rng.integers(0,n,size=n);pts=rng.normal(size=(n,2))+1j*rng.normal(size=(n,2));v=pts[lab];v/=np.linalg.norm(v,axis=1)[:,None];r=rng.uniform(.4,1.5,n)
    m=max(r[lab==k].sum() for k in range(n))/r.sum()
    if abs(m-.5)<.03:continue
    e,s=bal(v,r);tot+=1;good+=((e<1e-3 and s<25)==(m<.5))
ok(f'stability {good}/{tot}',good==tot)
# 8 トーラスの判定：錐の内部か、数値の最小化か
good=tot=0
for _ in range(150):
    k=2;N=rng.integers(2,5);W=rng.integers(-3,4,size=(N,k)).astype(float)
    if np.linalg.matrix_rank(W)<2 or (abs(W).sum(1)==0).any():continue
    c=rng.normal(size=2)*1.5
    R=linprog([0]*N+[-1],A_eq=np.c_[W.T,W.sum(0)],b_eq=c,bounds=[(0,None)]*(N)+[(None,1)]);inside=R.status==0 and R.x[-1]>1e-3;out=R.status!=0 or R.x[-1]<-1e-3
    if not(inside or out):continue
    F=lambda s:.25*np.exp(np.clip(2*W@s,-700,60)).sum()-c@s
    G=lambda s:.5*(np.exp(np.clip(2*W@s,-700,60))[:,None]*W).sum(0)-c
    M=minimize(F,np.zeros(2),jac=G,method='L-BFGS-B',bounds=[(-25,25)]*2,options={'maxiter':500,'ftol':1e-15,'gtol':1e-9});tot+=1;good+=((np.linalg.norm(G(M.x))<1e-3)==inside)
ok(f'torus criterion {good}/{tot}',good==tot)
# 9 平面の四辺形：円周の本数
def comps(r,N=720):
    pts=[];a=np.linspace(0,2*np.pi,N,endpoint=False);P=r[0]+r[1]*np.exp(1j*a);D=abs(P);adm=(D<=r[2]+r[3])&(D>=abs(r[2]-r[3]))
    # 2 枚（肘の向き）を、区間ごとに数える
    if adm.all():return 2
    return int((adm&~np.roll(adm,1)).sum())
ok('linkage circles',comps((1,1,1,2.5))==1 and comps((2,1,2,2))==2 and comps((1,2,2,2)) in(1,2));print('  (1,2,2,2) as base 1:',comps((1,2,2,2)))
# 10 等辺五角形の空間の Euler 数：|1+a+b|<=2 の領域 D を 2 枚、中の 2 点で円筒に
n=600;t=np.linspace(0,2*np.pi,n,endpoint=False);M=abs(1+np.exp(1j*t)[:,None]+np.exp(1j*t)[None])<=2
Vn=M.sum();E1=(M&np.roll(M,1,0)).sum()+(M&np.roll(M,1,1)).sum();F1=(M&np.roll(M,1,0)&np.roll(M,1,1)&np.roll(np.roll(M,1,0),1,1)).sum()
ok(f'Euler number -6',2*(int(Vn)-int(E1)+int(F1)-2)==-6)
# 11 折り曲げ：d の流れが角速度 1 の回転
xs=np.array([sph()[0] for _ in range(3)]);r=np.array([.8,1.3,.9]);m=(r[:2,None]*xs[:2]).sum(0);d=np.linalg.norm(m);ax=m/d
bs=[];
for x in xs:
    b=rng.normal(size=3);bs.append(b-x*(x@b))
ddm=ax@(r[0]*bs[0]+r[1]*bs[1]);omg=sum(r[i]*o2(xs[i],np.cross(ax,xs[i]),bs[i]) for i in range(2));ok('bending flow',abs(ddm+omg)<1e-9)
# 12 Schur-Horn：(3,1,0) の対角成分。真ん中の三角形で一様、外へ 1 次関数
Nn=400000;G=rng.normal(size=(Nn,3,3))+1j*rng.normal(size=(Nn,3,3));Qm,Rm=np.linalg.qr(G);ph=np.einsum('nii->ni',Rm);Qm=Qm*(ph/abs(ph))[:,None,:].conj()
dg=(abs(Qm)**2@np.array([3,1,0.]));
def dens(c,e=.08):return (np.abs(dg-c).max(1)<e).sum()
a1,a2,a3=dens([1.35,1.35,1.3]),dens([1.15,1.5,1.35]),dens([1.5,1.2,1.3]);print('  central',a1,a2,a3);ok('SH flat centre',max(a1,a2,a3)/min(a1,a2,a3)<1.12)
# 13 例外曲線・壁越え：重み(1,1,-1)
for cc in(.8,):
    x=rng.normal(size=2)+1j*rng.normal(size=2);x*=math.sqrt(2*cc+.49)/np.linalg.norm(x);y=.7;ok('blow eq',abs(.5*(np.linalg.norm(x)**2-y*y)-cc)<1e-12)
# 14 ジョルダン
s=.37;A=np.array([[2+1j,1],[0,2+1j]]);gg=np.diag([np.exp(s),np.exp(-s)]);ok('jordan',abs(np.linalg.norm(gg@A@np.linalg.inv(gg))**2-(2*5+np.exp(4*s)))<1e-9)
B=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));x3=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));x3=x3-x3.conj().T
ok('mu conj',abs(-.5j*np.trace(B.conj().T@(x3@B-B@x3))+.5j*np.trace(x3@(B@B.conj().T-B.conj().T@B)))<1e-9)
# 15 ADHM：超ケーラーモーメント写像の同変性、k=2,N=2 の線形化の階数 -> 次元 4kN
