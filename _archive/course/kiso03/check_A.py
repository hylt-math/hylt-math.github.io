# 基礎3 担当A 検算（numpy / fractions のみ）
import itertools, numpy as np, cmath, math
from fractions import Fraction as Fr
ok=lambda b,m: print(("OK  " if b else "NG  ")+m)
rng=np.random.default_rng(0)
# [1] 交代余鎖・δ^2=0・δK+Kδ=id（全交わり非空の形式的被覆、定数係数）
N=5
def simp(p): return list(itertools.combinations(range(N),p+1))
def val(c,t):
    if len(set(t))<len(t): return 0.0
    perm=sorted(range(len(t)),key=lambda i:t[i]); s=1
    for i in range(len(perm)):
        for j in range(i+1,len(perm)):
            if perm[i]>perm[j]: s=-s
    return s*c[tuple(sorted(t))]
def delta(c,p): return {t:sum((-1)**k*val(c,t[:k]+t[k+1:]) for k in range(p+2)) for t in simp(p+1)}
rho=rng.random(N); rho/=rho.sum()
def K(c,p): return {t:sum(rho[j]*val(c,(j,)+t) for j in range(N)) for t in simp(p-1)}
for p in range(0,3):
    c={t:rng.normal() for t in simp(p)}
    dd=delta(delta(c,p),p+1); ok(max(abs(v) for v in dd.values())<1e-12, f"delta^2=0 (p={p})")
for p in range(1,4):
    c={t:rng.normal() for t in simp(p)}
    a=delta(K(c,p),p-1); b=K(delta(c,p),p+1)
    ok(max(abs(a[t]+b[t]-c[t]) for t in c)<1e-12, f"dK+Kd=id (p={p})")
# [2] H^0, H^1(CP^1,O(k))：Laurent 窓 [-M,M] での指数の勘定
M=40
for k in range(-8,9):
    exps=range(-M,M+1)
    A=[m for m in exps if m>=0]; B=[m for m in exps if m<=k]
    cols=[]; idx={m:i for i,m in enumerate(exps)}
    for m in A: v=np.zeros(len(exps)); v[idx[m]]=-1; cols.append(v)
    for m in B: v=np.zeros(len(exps)); v[idx[m]]=1; cols.append(v)
    Mx=np.array(cols).T; r=np.linalg.matrix_rank(Mx)
    h0=Mx.shape[1]-r; h1=len(exps)-r
    e0=k+1 if k>=0 else 0; e1=-k-1 if k<=-2 else 0
    ok(h0==e0 and h1==e1 and h0-h1==k+1, f"CP1 O({k}): h0={h0}, h1={h1}, chi={h0-h1}")
# [3] S^1 3弧、S^2 4半球の Cech 複体
d0=np.array([[-1,1,0],[-1,0,1],[0,-1,1]]); r=np.linalg.matrix_rank(d0)
ok(3-r==1 and 3-r==1, "S1 three arcs: H0=1, H1=1 (rank)")
ok(round(abs(np.linalg.det(np.array([[-1,1,0],[-1,0,1],[1,0,0]]))))==1, "S1 three arcs: H1 torsion-free (map v-u-w surjective, unimodular complement)")
pairs=list(itertools.combinations(range(4),2)); tri=list(itertools.combinations(range(4),3))
D0=np.zeros((6,4),int); D1=np.zeros((4,6),int)
for r_,(i,j) in enumerate(pairs): D0[r_,i]=-1; D0[r_,j]=1
for r_,(i,j,l) in enumerate(tri):
    for s_,(a,b) in [(1,(j,l)),(-1,(i,l)),(1,(i,j))]: D1[r_,pairs.index((a,b))]+=s_
ok(not (D1@D0).any(), "S2: delta1*delta0=0")
r0,r1=np.linalg.matrix_rank(D0),np.linalg.matrix_rank(D1)
ok((4-r0,6-r1-r0,4-r1)==(1,0,1), f"S2: (h0,h1,h2)=({4-r0},{6-r1-r0},{4-r1})")
eps=np.array([-1,1,-1,1]); ok(not (eps@D1).any(), "S2: eps∘delta=0")
print("    D0=",D0.tolist()); print("    D1=",D1.tolist())
v=np.array([[0.,0,0]]+[[0,0,0]]); V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/math.sqrt(3)
X=rng.normal(size=(20000,3)); X/=np.linalg.norm(X,axis=1)[:,None]; P=X@V.T>0
ok(P.any(1).all() and not P.all(1).any(), "S2 hemispheres: cover, U_0123 empty (20000 random points)")
ok(all(((-V[m])@V[[i for i in range(4) if i!=m]].T>0).all() for m in range(4)), "S2 hemispheres: -v_m in triple intersection")
# [4] C^* 指数完全列 ∂(z^n)、∂(g)=回転数
def log0(z): return cmath.log(z)
def log1(z):
    a=cmath.phase(z); a=a+2*math.pi if a<=0 else a; return complex(math.log(abs(z)),a)
for n in [-2,-1,1,3]:
    up,lo=1j*0.7+0.3,-1j*0.5-0.2
    a=lambda z:(n*log1(z)-n*log0(z))/(2j*math.pi)
    ok(abs(a(up))<1e-12 and abs(a(lo)-n)<1e-12, f"exp seq on C^*: a_01=(0 on H+, {n} on H-) => ∂(z^{n})={n}")
g=lambda z:z**2*(z-0.3)*(z-3)/(z+0.1)  # 回転数 2+1-1=2
T=np.linspace(0,2*np.pi,200001); Z=np.exp(1j*T); G=g(Z)
w=np.sum(np.angle(G[1:]/G[:-1]))/(2*np.pi); ok(abs(w-2)<1e-6, f"winding number of test g = {w:.6f} (expect 2)")
# [5] A_dlog: 閉形式 alpha = dθ + d(xy) で c_- - c_+ = ∮alpha = 2π
f0=lambda z:cmath.phase(z)+z.real*z.imag; f1=lambda z:log1(z).imag+z.real*z.imag
cp=f1(0.4+0.9j)-f0(0.4+0.9j); cm=f1(-0.6-0.2j)-f0(-0.6-0.2j)
ok(abs(cp)<1e-12 and abs(cm-2*math.pi)<1e-12, "A_dlog: c_+=0, c_-=2π")
# [6] Euler 列の ∂(1)：a=1/(z0 z1) を e0^(-2) 枠で z0^2 a = 1/z
z0,z1=Fr(2),Fr(5); a=1/(z0*z1); ok(a*z0**2==z0/z1, "Euler seq: component of ∂(1) in frame e0 is z0/z1 = 1/z")
b1=(Fr(0),1/z1); b0=(1/z0,Fr(0)); d=(b1[0]-b0[0],b1[1]-b0[1]); ok(d==(-z1*a,z0*a), "Euler seq: b1-b0 = phi(a)")
# [7] 漸化式 h1(O(m-1)) = 2h1(O(m)) - h1(O(m+1))
h={-1:0,-2:1}
for m in range(-2,-12,-1): h[m-1]=2*h[m]-h[m+1]
ok(all(h[k]==-k-1 for k in h if k<=-2), "A_euler recursion reproduces h1(O(k))=-k-1")
# [8] CP^n: dim H^0(O(-k-n-1)) = C(-k-1,n)
ok(all(math.comb(n+(-k-n-1),n)==math.comb(-k-1,n) for n in range(1,5) for k in range(-12,-n)), "CP^n top cohomology dimension formula")
