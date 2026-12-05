# 基礎4 担当 A の検算（numpy・fractions のみ）
import numpy as np, itertools, math
from fractions import Fraction as F
rng=np.random.default_rng(0)
ok=lambda c,msg: print(("OK  " if c else "NG  ")+msg)

# 1. 格子点の殻の個数 A_N=(2N+1)^n-(2N-1)^n と上下界、n=2 で 8N
for n in (1,2,3,4):
    for N in range(1,8):
        A=sum(1 for m in itertools.product(range(-N,N+1),repeat=n) if max(map(abs,m))==N)
        assert A==(2*N+1)**n-(2*N-1)**n and 2*n*(2*N-1)**(n-1)<=A<=2*n*(2*N+1)**(n-1)
ok(all((2*N+1)**2-(2*N-1)**2==8*N for N in range(1,50)),"殻の個数（n=1..4）と n=2 で 8N")
# 和 sum <m>^{-2t} の部分和の増え方：t=n/2 で対数的に発散、t>n/2 で収束
def S(n,t,R):
    r=np.arange(-R,R+1); g=np.meshgrid(*([r]*n),indexing='ij'); m2=sum(x.astype(float)**2 for x in g)
    return ((1+m2)**(-t)).sum()
for n in (1,2):
    a,b=S(n,n/2+0.25,100),S(n,n/2+0.25,200); c,d=S(n,n/2,100),S(n,n/2,200)
    ok(b-a<0.2*(d-c),f"n={n}: t=n/2+1/4 の部分和は飽和、t=n/2 は増え続ける ({b-a:.3f} vs {d-c:.3f})")
# 2. Peetre <m>^s <= 2^{|s|/2}<m-l>^{|s|}<l>^s
jb=lambda v: math.sqrt(1+float(np.dot(v,v)))
bad=0
for _ in range(20000):
    n=rng.integers(1,4); m=rng.integers(-30,31,n); l=rng.integers(-30,31,n); s=rng.uniform(-4,4)
    if jb(m)**s>2**(abs(s)/2)*jb(m-l)**abs(s)*jb(l)**s*(1+1e-12): bad+=1
ok(bad==0,"Peetre の不等式（ランダム 2 万組）")
# 3. 補間 <m>^{2t} <= eps^2<m>^{2s}+C^2<m>^{2r}, C=eps^{-(t-r)/(s-t)}
bad=0
for _ in range(20000):
    r,t,s=sorted(rng.uniform(-3,5,3))
    if min(t-r,s-t)<0.2: continue
    eps=rng.uniform(0.01,2); x=rng.uniform(1,1e3)
    C=eps**(-(t-r)/(s-t))
    if x**(2*t)>eps**2*x**(2*s)+C**2*x**(2*r)+1e-9*x**(2*t): bad+=1
ok(bad==0,"補間の不等式の各点版")
# 4. (1+a)^k <= 2^{k-1}(1+a^k)、<m>^4<=2(1+|m|^4) で |m|=1 が等号
ok(all((1+a)**k<=2**(k-1)*(1+a**k)+1e-9 for k in range(1,8) for a in np.linspace(0,50,501)),"(1+a)^k<=2^{k-1}(1+a^k)")
ok((1+1)**2==2*(1+1),"|m|=1 で <m>^4=2(1+|m|^4)（問 A_estimate(b) の最良定数 2）")
# Delta+1/2 の最良定数 2
a=np.linspace(0,1e4,100001); ok(abs(((1+a)/(a+0.5)).max()-2)<1e-12,"Delta+1/2: sup <m>^2/p(m)=2")
# 5. 外積代数：(xi^ - iota)^2 = -|xi|^2、Koszul 完全性、Clifford 関係
def ext_mats(n):
    basis=[I for k in range(n+1) for I in itertools.combinations(range(n),k)]
    idx={I:i for i,I in enumerate(basis)}; N=len(basis)
    E=[np.zeros((N,N)) for _ in range(n)]
    for j in range(n):
        for I in basis:
            if j in I: continue
            J=tuple(sorted(I+(j,))); sgn=(-1)**sum(1 for i in I if i<j)
            E[j][idx[J],idx[I]]=sgn
    return basis,E
for n in (2,3,4):
    basis,E=ext_mats(n)
    for _ in range(5):
        xi=rng.normal(size=n); X=sum(x*e for x,e in zip(xi,E)); iota=X.T
        ok(np.allclose(X@iota+iota@X,np.dot(xi,xi)*np.eye(len(basis))),f"n={n}: xi^ iota + iota xi^ = |xi|^2")
        sig=1j*(X-iota); ok(np.allclose(sig@sig,np.dot(xi,xi)*np.eye(len(basis))),f"n={n}: sigma(d+d*)^2=|xi|^2")
        # Koszul: rank(xi^ on Lambda^k)+rank(on Lambda^{k-1}) = dim Lambda^k
        degs=[len(I) for I in basis]
        for k in range(n+1):
            cols=[i for i,d in enumerate(degs) if d==k]; colsm=[i for i,d in enumerate(degs) if d==k-1]
            rk=np.linalg.matrix_rank(X[:,cols]) if cols else 0; rkm=np.linalg.matrix_rank(X[:,colsm]) if colsm else 0
            assert rk+rkm==len(cols)
    ok(True,f"n={n}: Koszul 完全性（各次数で rank の和=次元）")
    ok(sum((-1)**k*math.comb(n,k) for k in range(n+1))==0,f"n={n}: Euler 標数 0")
# 6. Dolbeault: C^n (実次元 2n), sigma(dbar+dbar*)^2 = |xi^{0,1}|^2 = |xi|^2/2
for n in (1,2,3):
    xi=rng.normal(size=2*n) # xi = sum a_j dx^j + b_j dy^j
    a,b=xi[:n],xi[n:]
    w=0.5*(a+1j*b)           # xi^{0,1} = sum w_j dzbar^j
    norm01=2*np.sum(abs(w)**2)  # |dzbar|^2=2
    basis,E=ext_mats(n)       # Lambda^{0,*}, generators dzbar^j with |dzbar^j|^2=2 -> orthonormal e_j=dzbar^j/sqrt2
    X=sum(np.sqrt(2)*wj*e for wj,e in zip(w,E)); sig=1j*(X-X.conj().T)
    ok(np.allclose(sig@sig,norm01*np.eye(len(basis))) and abs(norm01-np.dot(xi,xi)/2)<1e-12,f"n={n}: sigma(dbar+dbar*)^2=|xi|^2/2")
# 7. T^2 上の d+d*：Omega^0+Omega^2 -> Omega^1 のシンボル行列の行列式
for _ in range(5):
    x1,x2=rng.normal(size=2); M=np.array([[1j*x1,1j*x2],[1j*x2,-1j*x1]])
    assert abs(np.linalg.det(M)-(x1**2+x2**2))<1e-12
ok(True,"T^2 の d+d* のシンボルの行列式 = |xi|^2")
# 8. ASD 変形複体のシンボル：Lambda^0 -> Lambda^1 -> Lambda^+ が完全
basis,E=ext_mats(4); idx={I:i for i,I in enumerate(basis)}
def star2(I):  # R^4 の 2 形式の Hodge 星（基礎1 例 6.7 の表）
    J=tuple(sorted(set(range(4))-set(I))); perm=I+J
    sgn=np.linalg.det(np.eye(4)[list(perm)]); return J,round(sgn)
P=np.zeros((16,16))
for I in basis:
    if len(I)==2:
        J,s=star2(I); P[idx[I],idx[I]]+=0.5; P[idx[J],idx[I]]+=0.5*s
for _ in range(5):
    xi=rng.normal(size=4); X=sum(x*e for x,e in zip(xi,E))
    d1=[idx[(j,)] for j in range(4)]; d0=[idx[()]]
    A1=(P@X)[:,d1]; A0=X[:,d0]
    assert np.linalg.matrix_rank(A0)==1 and np.linalg.matrix_rank(A1)==3 and np.allclose(A1@X[d1][:,d0],0)
ok(True,"Lambda^0 -> Lambda^1 -> Lambda^+ のシンボル列が完全（rank 1, 3）")
ok(star2((0,1))==((2,3),1) and star2((0,2))==((1,3),-1) and star2((0,3))==((1,2),1),"*dx^12=dx^34, *dx^13=-dx^24, *dx^14=dx^23")
# 9. 例 1.1、問 1(b)：Fourier で -u''=f を解く
x=np.linspace(0,2*np.pi,4096,endpoint=False)
def solve(f):
    fh=np.fft.fft(f); m=np.fft.fftfreq(len(f),1/len(f)); uh=np.zeros_like(fh); nz=m!=0; uh[nz]=fh[nz]/m[nz]**2
    return np.real(np.fft.ifft(uh))
u=solve(np.cos(x)+4*np.sin(2*x)); ok(np.allclose(u,np.cos(x)+np.sin(2*x),atol=1e-10),"例 1.1: u=cos x+sin 2x")
u=solve(np.sin(x)+9*np.cos(3*x)); ok(np.allclose(u,np.sin(x)+np.cos(3*x),atol=1e-10),"問 1(b): u=sin x+cos 3x")
# 10. 問 3(c): H^{1/2} ノルムは有限、sum hat u は発散、Poisson 平均は増大
ms=np.arange(2,10**6); ok(np.sum(2*np.sqrt(1+ms**2)/(ms**2*np.log(ms)**2))<20,"問 3(c): ||u||_{1/2}^2 の部分和は有界（積分比較で収束）")
vals=[2*sum(r**m/(m*math.log(m)) for m in range(2,200000)) for r in (0.9,0.99,0.999,0.9999)]
ok(all(vals[i]<vals[i+1]-0.3 for i in range(3)),"問 3(c): Poisson 平均は rho->1 で増え続ける "+str([round(v,2) for v in vals]))
# 11. 問 6(c) Dirichlet 核
R=7; y=0.37; ok(abs(sum(np.exp(1j*m*y) for m in range(-R,R+1))-math.sin((R+.5)*y)/math.sin(y/2))<1e-12,"Dirichlet 核の閉じた形")
# 12. 問 8(a)、問 12(c)、問 13(c)
ok(min(2+math.cos(t) for t in np.linspace(0,2*np.pi,10001))==1.0,"問 12(c): c_*=min(2+cos x)=1")
ker=[(m1,m2) for m1 in range(-20,21) for m2 in range(-20,21) if abs(0.5j*(m1+1j*m2))<1e-12]
ok(ker==[(0,0)],"問 13(c): d/dzbar の全シンボルの零点は m=0 だけ（指数 1-1=0）")
# 13. 問 7(b): Delta_dbar = Delta/2 を Fourier で：dbar* dbar e^{i m.x}
m1,m2=3,-2; # dbar f = (1/2)(i m1 + i*i m2) f dzbar ; dbar*(h dzbar) = -2 d_z h, d_z=(1/2)(d_x - i d_y)
pz=0.5*(1j*m1-1j*1j*m2); pzb=0.5*(1j*m1+1j*1j*m2)
ok(abs(-2*pz*pzb-0.5*(m1**2+m2**2))<1e-12,"問 7(b): Delta_dbar e^{im.x} = (|m|^2/2) e^{im.x}")
