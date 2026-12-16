# R-B 検算（numpy / fractions のみ）
import numpy as np
from fractions import Fraction as Fr
ok=True
def chk(name,cond):
    global ok
    print(("OK  " if cond else "NG  ")+name); ok&=bool(cond)

# 1. 問 B_halfline (b): ||f_R||^2=5R/3, ||f_R'||^2=2/R （区分的多項式の厳密積分）
def polyint(c,a,b):  # c: coefficients low->high
    return sum(Fr(ci)*(Fr(b)**(i+1)-Fr(a)**(i+1))/(i+1) for i,ci in enumerate(c))
for R in [1,2,7]:
    R=Fr(R)
    n2=polyint([0,0,1/R**2],0,R)+R+polyint([9,-6/R,1/R**2],2*R,3*R)
    d2=2*R/R**2
    chk(f"f_R R={R}", n2==Fr(5,3)*R and d2==2/R)

# 2. 補題 B:lem:ode (b) の評価を離散化で
rng=np.random.default_rng(0)
N=4000; u=(np.arange(N)+0.5)/N; du=1/N
for lam in [0.0,0.3,5.0,-0.3,-5.0,40.0,-40.0]:
    b=0 if lam>=0 else 1
    w=rng.standard_normal(N)+1j*rng.standard_normal(N)
    # K w(u)=int_b^u e^{-lam(u-s)}w(s)ds
    if b==0:
        c=np.array([np.sum(np.exp(-lam*(u[i]-u[:i+1]))*w[:i+1])*du for i in range(0,N,40)])
    else:
        c=np.array([-np.sum(np.exp(-lam*(u[i]-u[i:]))*w[i:])*du for i in range(0,N,40)])
    nw=np.sqrt(np.sum(abs(w)**2)*du); nc=np.sqrt(np.mean(abs(c)**2))
    m=min(1,1/abs(lam)) if lam!=0 else 1
    chk(f"ode lam={lam}", nc<=m*nw*1.02 and np.max(abs(c))<=nw*1.02 and np.sqrt(1+lam**2)*nc<=np.sqrt(2)*nw*1.02)

# 3. 問 B_mode: Delta_1（0 で Dirichlet、1 で f'+lam f=0）と Delta_2 の固有値 = nu^2+lam^2
def roots(lam,K):
    out=[]
    for m in range(0 if lam==0 else 1,K+2):
        a,b=(m-0.5)*np.pi+1e-12,m*np.pi-1e-12
        if lam==0: a,b=m*np.pi+1e-9,(m+1)*np.pi-1e-9
        F=lambda x: x*np.cos(x)+lam*np.sin(x)
        if a<=0: a=1e-9
        if F(a)*F(b)>0: continue
        for _ in range(200):
            mid=(a+b)/2
            if F(a)*F(mid)<=0: b=mid
            else: a=mid
        out.append((a+b)/2)
    return sorted(out)[:K]
def fd(lam,which,n=1500):
    h=1/n
    # unknowns: Delta_1: f_1..f_n (f_0=0), Robin at u=1 via ghost: (f_{n+1}-f_{n-1})/2h + lam f_n=0
    M=np.zeros((n,n))
    for i in range(n):
        M[i,i]=2/h**2+lam**2
        if i>0: M[i,i-1]=-1/h**2
        if i<n-1: M[i,i+1]=-1/h**2
    M[n-1,n-2]=-2/h**2; M[n-1,n-1]=2/h**2+2*lam/h+lam**2
    ev=np.sort(np.linalg.eigvals(M).real)
    return ev
for lam in [0.0,0.5,3.0]:
    r=roots(lam,4); mu=np.array(r)**2+lam**2
    ev=fd(lam,1)[:4]
    chk(f"B_mode lam={lam} Delta1 eigen {np.round(mu,3)}", np.allclose(ev,mu,rtol=2e-3))
    # Delta_2 = 鏡像 u->1-u で Delta_1 と同じ問題（k(1)=0、-k'(0)+lam k(0)=0）なので固有値も同じ
    chk(f"B_mode lam={lam} (nu/sin nu)^2=mu", np.allclose((np.array(r)/np.sin(r))**2,mu))
chk("B_mode lam=0: nu=(m+1/2)pi", np.allclose(roots(0.0,4),(np.arange(4)+0.5)*np.pi))

# 4. 問 B_cylplus / A_cyl / B_cylXhat：モードごとの核の数え上げ
def ind_cyl(a,kmax=30):
    ker_aps=ker_p=cok_aps=cok_p=0
    for k in range(-kmax,kmax+1):
        l=k+a
        # D^+ 核 f=c e^{-l u}; APS: l>=0 -> f(0)=0; at u=1 boundary op -A: -l>=0 -> f(1)=0
        aps_kill = (l>=0) or (-l>=0)
        p_kill = (l>0) or (-l>0)
        ker_aps+= not aps_kill; ker_p+= not p_kill
        # D^- 核 h=c e^{l u}; APS*: P_<0(sigma^{-1}g) at u=0: l<0 -> h(0)=0; at u=1: -l<0 -> h(1)=0
        cok_aps+= not ((l<0) or (-l<0)); cok_p+= not ((l<=0) or (-l<=0))
    return ker_aps-cok_aps, ker_p-cok_p
for a in [0,3,-2]:
    ia,ip=ind_cyl(a); chk(f"cyl a={a}: ind_APS=-1, ind_P>0=1", ia==-1 and ip==1)
for a in [0.3,-1.7]:
    ia,ip=ind_cyl(a); chk(f"cyl a={a}: ind_APS=ind_P>0=0", ia==0 and ip==0)

# 5. 注意 B:rem:op と命題 A:prop:bdryop：4 次元のスピノル表現で記号を確かめる
s=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]])]
I2=np.eye(2)
# R^4 の Clifford: c(e_0)=[[0,-1],[1,0]]⊗I, c(e_j)=[[0,i s_j],[i s_j,0]]（c^2=-1, 反可換, 歪エルミート）
c=[np.kron(np.array([[0,-1],[1,0]]),I2)]+[np.kron(np.array([[0,1j],[1j,0]]),sj) for sj in s]
good=all(np.allclose(ci@ci,-np.eye(4)) and np.allclose(ci.conj().T,-ci) for ci in c)
good&=all(np.allclose(c[i]@c[j]+c[j]@c[i],0) for i in range(4) for j in range(4) if i!=j)
chk("Clifford relations", good)
sig=c[0]; P=np.diag([1,1,0,0]); Q=np.diag([0,0,1,1])
xi=rng.standard_normal(3)
cx=sum(x*ci for x,ci in zip(xi,c[1:]))
symA=1j*(cx@sig)     # A の主シンボル i gamma(xi), gamma(v)=c(v)sigma（E^+ 上）
symAop=1j*(cx@sig)   # E^op: 同じ式を E^- の上で
# A^op(sigma h) = - sigma A h  の記号版：Q symAop sig P = - sig symA P
chk("A^op sigma = - sigma A (symbol)", np.allclose(Q@symAop@sig@P, -(sig@symA@P)))
chk("A symbol self-adjoint on E^+", np.allclose((P@symA@P).conj().T, P@symA@P))
# Green 境界項：(f, sigma g) = -(f, sigma^{-1} g)
f=rng.standard_normal(4)+1j*rng.standard_normal(4); g=rng.standard_normal(4)+1j*rng.standard_normal(4)
chk("sigma^{-1}=-sigma", np.allclose(np.linalg.inv(sig),-sig))
print("ALL OK" if ok else "SOME NG")
