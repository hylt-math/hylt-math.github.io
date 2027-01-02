# 本文の計算の照合（図の生成とは別の方法）
import numpy as np, sys
sys.path[:0]=['/home/user/w/moduli04/fig','/home/user/w/moduli04/chk']
rng=np.random.default_rng(5)
# 1) C_ε の計量：CP^2 の点どうしの Fubini–Study 距離から円周の長さ・面積
def fs(p,q): return np.arccos(np.clip(abs(np.sum(p*q.conj(),-1))/np.linalg.norm(p,axis=-1)/np.linalg.norm(q,axis=-1),0,1))   # 直線の面積 π のとき、直線は半径1/2：距離 = arccos|<p,q>|
U=lambda z,e:np.stack([z**2,e+0*z,z],-1)
for e in (.5,.1,.002):
    s=np.linspace(-14,8,12001);h=1e-4
    a=fs(U(np.exp(s)+0j,e),U(np.exp(s+1j*h),e))/h;b=fs(U(np.exp(s)+0j,e),U(np.exp(s+h)+0j,e))/h
    print('C_eps',e,'面積/π',(2*np.pi*a*b).sum()*(s[1]-s[0])/np.pi,'首',a[np.argmin(abs(s-.5*np.log(e)))],np.sqrt(2*e/(1+2*e)),'半分',(2*np.pi*a*b)[s<.5*np.log(e)].sum()*(s[1]-s[0])/np.pi)
# 2) 放物線の面積：C^2 の中で三角形分割して面積を足す
def area(r,n=900):
    t=(-1+np.sqrt(1+4*r*r))/2;rr=np.linspace(0,np.sqrt(t),n);th=np.linspace(0,2*np.pi,n);R,T=np.meshgrid(rr,th,indexing='ij');z=R*np.exp(1j*T);V=np.stack([z.real,z.imag,(z*z).real,(z*z).imag],-1)
    u=V[1:,:-1]-V[:-1,:-1];v=V[:-1,1:]-V[:-1,:-1];return np.sqrt(np.maximum((u*u).sum(-1)*(v*v).sum(-1)-(u*v).sum(-1)**2,0)).sum()
for r in (.5,1.,3.): t=(-1+np.sqrt(1+4*r*r))/2;print('放物線',r,area(r),np.pi*(t+2*t*t))
# 3) CP^n：余次元 a,b,c の部分空間と出会う直線は1本
for n in (2,3,4):
    for a in range(1,n+1):
        for b in range(1,n+1):
            c=2*n+1-a-b
            if not 1<=c<=n: continue
            V=[rng.normal(size=(n+1,n+1-k))+1j*rng.normal(size=(n+1,n+1-k)) for k in (a,b,c)];M=np.hstack([V[0],V[1],-V[2]]);sv=np.linalg.svd(M)[1];null=M.shape[1]-(sv>1e-9).sum();assert null==1,(n,a,b,c,null)
print('直線の一意性 OK')
# 4) 楕円曲線から CP^1 への2次写像：R(c)=λ の解の数（偏角の原理）
def sig(z,tau=.3+1.1j,N=12):
    q=np.exp(1j*np.pi*tau);return sum((-1)**n*q**((n+.5)**2)*np.exp(1j*np.pi*(2*n+1)*z) for n in range(-N,N))
tau=.3+1.1j;p=[.1+.2j,.45+.33j,.7+.9j,.2+.75j];lam=.7-.4j
R=lambda c:sig(p[0]+p[1]-c)*sig(p[2]+p[3]-c)/(sig(p[0]+p[2]-c)*sig(p[1]+p[3]-c))
print('二重周期',abs(R(.37+.21j)-R(1.37+.21j)),abs(R(.37+.21j)-R(.37+.21j+tau)))
from scipy.optimize import fsolve
S=[]
for _ in range(400):
    c0=rng.random()+rng.random()*tau;s,i,k,_m=fsolve(lambda v:[(R(v[0]+1j*v[1])-lam).real,(R(v[0]+1j*v[1])-lam).imag],[c0.real,c0.imag],full_output=True)
    if k!=1: continue
    c=s[0]+1j*s[1];
    if abs(R(c)-lam)>1e-9: continue
    y=c.imag/tau.imag;c-=np.floor(y)*tau;c-=np.floor((c-(c.imag/tau.imag)*tau).real)
    if all(min(abs(c-d-m-l*tau) for m in(-1,0,1) for l in(-1,0,1))>1e-6 for d in S): S.append(c)
print('2次の写像の数',len(S))
# 5) 4 点を通り複比が λ の2次曲線
P=rng.normal(size=(4,3))
def cr(a,b,c,d): return (d-a)*(b-c)/((d-c)*(b-a))
# 曲線の上の点 P1 からの射影で複比を測る：P1..P4 とペンシルの径数 t
def lam_of(t):
    # 直線の組 Q0=l12 l34, Q1=l13 l24。接線の方向で複比を計算
    l=lambda i,j:np.cross(P[i],P[j]);q=lambda i,j,k,m:np.outer(l(i,j),l(k,m))+np.outer(l(k,m),l(i,j));Q=q(0,1,2,3)+t*q(0,2,1,3)
    tg=Q@P[0];x=rng.normal(size=3);x=x-0;L=np.cross(tg,rng.normal(size=3))  # 接線の上の点
    B=np.array([L,P[1],P[2],P[3]],complex);pl=np.linalg.svd(P[0][None].astype(complex))[2][1:].conj();w=B@pl.T;r=w[:,0]/w[:,1];return cr(*r)
t=np.array([.3,1.1,-2.,5.,1j]);v=np.array([lam_of(a) for a in t]);M=np.array([[a,1,-a*b,-b] for a,b in zip(t,v)]);print('複比は径数の1次分数',np.linalg.svd(M)[1][-1])
# 6) CP^3 の 4 直線と交わる直線
L4=[(rng.normal(size=4),rng.normal(size=4)) for _ in range(4)]
pl=lambda a,b:np.array([a[i]*b[j]-a[j]*b[i] for i,j in ((0,1),(0,2),(0,3),(2,3),(3,1),(1,2))])
A=np.array([np.r_[pl(*x)[3:],pl(*x)[:3]] for x in L4]);N=np.linalg.svd(A)[2][4:];K=lambda u,v:u[:3]@v[3:]+u[3:]@v[:3];a,b,c=K(N[0],N[0]),2*K(N[0],N[1]),K(N[1],N[1]);print('4直線：Plücker の2次式の判別式',b*b-4*a*c,'-> 2 本')
# 7) トーリック W の停留点
import sympy as sp
x,y=sp.symbols('x y');print(sp.solve([1-1/(x*x*y),1-1/(x*y*y)],[x,y]))
