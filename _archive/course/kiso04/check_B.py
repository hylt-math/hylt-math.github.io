# 基礎4 担当 B（§5〜§7）の検算。fractions / numpy のみ。
from fractions import Fraction as Fr
from itertools import combinations
from math import comb, pi, sqrt, exp, cosh, tanh
import numpy as np
ok = []
def check(name, cond):
    ok.append(cond); print(("OK  " if cond else "NG  ") + name)

# 1. 問 B_fin
A = np.array([[1,2,3],[2,4,6]], float)
r = np.linalg.matrix_rank(A)
check("B_fin: rank 1, dim Ker 2, dim Coker 1, ind 1", r == 1 and 3-r == 2 and 2-r == 1)
check("B_fin: (-2,1) in Ker A^*", np.allclose(A.T @ np.array([-2,1]), 0))

# 2. シフト作用素（有限切断 N で Ker S^*k の次元）
N = 30
S = np.zeros((N,N));
for i in range(N-1): S[i+1,i] = 1
for k in range(1,5):
    Sk = np.linalg.matrix_power(S.T, k)          # (S^*)^k の切断
    check(f"(S^*)^{k}: 核の次元 {k}（切断で確認）", N - np.linalg.matrix_rank(Sk) == k)

# 3. 1+K の切断に頼らない確認：Toeplitz の回転数（数値積分）
def wind(f, M=20000):
    th = np.linspace(0, 2*pi, M+1); z = np.exp(1j*th); w = f(z)
    return round(float(np.sum(np.angle(w[1:]/w[:-1]))/(2*pi)))
check("wind(z-1/2)=1", wind(lambda z: z-0.5) == 1)
check("wind(z-2)=0", wind(lambda z: z-2) == 0)
check("wind(z^2(z-2))=2", wind(lambda z: z**2*(z-2)) == 2)
check("wind(conj z^3)=-3", wind(lambda z: np.conj(z)**3) == -3)
# T_{z-1/2}^* = S^* - 1/2 の核 (1,1/2,1/4,...)
a = np.array([0.5**k for k in range(N)])
check("Ker(S^*-1/2) ∋ (2^{-k})", np.allclose((S.T - 0.5*np.eye(N)) @ a, 0, atol=1e-8))
# Toeplitz 切断での指数の確認（大きい N で最小特異値）
def toep(coeffs, N):
    T = np.zeros((N,N), complex)
    for k,c in coeffs.items():
        for j in range(N):
            if 0 <= j+k < N: T[j+k,j] += c
    return T
# 掛け算 (z-1/2) を多項式 u（次数 < N）に施す（値域を切らない (N+1)×N 行列）
Nn = 200; Tm = np.zeros((Nn+1,Nn))
for j in range(Nn): Tm[j+1,j] = 1; Tm[j,j] = -0.5
sv = np.linalg.svd(Tm, compute_uv=False)
check("T_{z-1/2}: ||Tu|| >= 1/2 ||u||（単射、最小特異値 >= 1/2）", sv[-1] >= 0.5-1e-9)

# 4. P_a = d/dθ + a の下界 |im+a| >= c<m>
for a in [0.3+0.2j, 1j*0.5, 2-3j]:
    ms = np.arange(-2000,2001)
    c = np.min(np.abs(1j*ms + a)/np.sqrt(1+ms**2))
    check(f"|im+a|/<m> の下限 > 0 (a={a})", c > 0.05)

# 5. tanh の例：1/cosh は L^2、cosh は L^2 でない
xs = np.linspace(-30,30,600001); dx = xs[1]-xs[0]
check("∫ cosh^{-2} = 2", abs(np.sum(1/np.cosh(xs)**2)*dx - 2) < 1e-6)
check("u=1/cosh は u'+tanh u=0", np.allclose(np.gradient(1/np.cosh(xs), dx)[1:-1] + (np.tanh(xs)/np.cosh(xs))[1:-1], 0, atol=1e-6))
ind = lambda ap, am: Fr(int(np.sign(ap)) - int(np.sign(am)), 2)
check("命題 line: ind(tanh)=1, ind(-tanh)=-1", ind(1,-1) == 1 and ind(-1,1) == -1 and ind(1,1) == 0)

# 6. 外積代数：σ(d+d^*)^2 = |ξ|^2、(ξ∧)^*=ι  （R^4）
n = 4
basis = [I for k in range(n+1) for I in combinations(range(n), k)]
idx = {I:i for i,I in enumerate(basis)}
def wedge_e(j):
    M = np.zeros((len(basis),)*2)
    for I in basis:
        if j in I: continue
        J = tuple(sorted(I+(j,))); sgn = (-1)**sum(1 for i in I if i < j)
        M[idx[J], idx[I]] = sgn
    return M
E = [wedge_e(j) for j in range(n)]
xi = np.array([0.3,-1.2,0.7,2.0])
W = sum(xi[j]*E[j] for j in range(n)); I_ = W.T
sig = 1j*(W - I_)
check("σ(d+d^*)^2 = |ξ|^2（R^4、外積代数）", np.allclose(sig@sig, np.dot(xi,xi)*np.eye(len(basis))))
check("ξ∧ι+ι ξ∧ = |ξ|^2", np.allclose(W@I_ + I_@W, np.dot(xi,xi)*np.eye(len(basis))))

# 7. 問 B_flat：C^n（n=2）の Hermite 内積で (dz̄^k∧)^* = 2ι_{∂_{\bar k}}、反交換子
#    実基底 dx1,dy1,dx2,dy2（正規直交）。dz̄^k = dx^k - i dy^k、ι_{∂_{\bar k}} = (ι_{x^k} + i ι_{y^k})/2
n = 4
Ex = [wedge_e(j) for j in range(n)]; Ix = [M.T for M in Ex]
dzb = [Ex[0]-1j*Ex[1], Ex[2]-1j*Ex[3]]
ib  = [(Ix[0]+1j*Ix[1])/2, (Ix[2]+1j*Ix[3])/2]
check("(dz̄^k∧)^* = 2ι_{∂_k̄}", all(np.allclose(dzb[k].conj().T, 2*ib[k]) for k in range(2)))
check("dz̄^k∧ι_l̄ + ι_l̄ dz̄^k∧ = δ", all(np.allclose(dzb[k]@ib[l]+ib[l]@dzb[k], (k==l)*np.eye(16)) for k in range(2) for l in range(2)))
# Δ_∂̄ のシンボル（Fourier）：-2Σ ∂_k∂_k̄ → 平面波 e^{i(ax+by)} で (a^2+b^2)/2
for (a,b) in [(1,0),(2,-3),(0.5,1.5)]:
    dk, dkb = (1j*a - 1j*1j*b)/2, (1j*a + 1j*1j*b)/2   # ∂_z, ∂_z̄ の固有値
    check(f"-2∂_z∂_z̄ = (a^2+b^2)/2 at ({a},{b})", abs(-2*dk*dkb - (a*a+b*b)/2) < 1e-12)

# 8. ∗̄∗̄ = (-1)^k（実の ∗∗=(-1)^{k(2n-k)} の偶奇、2n 次元）
check("(-1)^{k(2n-k)} = (-1)^k", all((k*(2*m-k)) % 2 == k % 2 for m in range(1,6) for k in range(0,2*m+1)))

# 9. 複素トーラスの Hodge 数と Betti 数（Vandermonde）、Serre 対称性、χ(O)=0
for m in range(1,7):
    check(f"n={m}: Σ_{{p+q=k}} C(n,p)C(n,q) = C(2n,k)", all(sum(comb(m,p)*comb(m,k-p) for p in range(0,k+1) if p<=m and k-p<=m) == comb(2*m,k) for k in range(2*m+1)))
    check(f"n={m}: χ(O)=0, h^q=h^(n-q)", sum((-1)**q*comb(m,q) for q in range(m+1)) == 0)

# 10. CP^1 上の O(k)：基礎3 定理 3.15 と Serre 双対、χ=k+1
h0 = lambda k: k+1 if k >= 0 else 0
h1 = lambda k: -k-1 if k <= -2 else 0
check("h^1(O(k)) = h^0(O(-2-k)) (k=-10..10)", all(h1(k) == h0(-2-k) for k in range(-10,11)))
check("χ(O(k)) = k+1", all(h0(k)-h1(k) == k+1 for k in range(-10,11)))
check("χ(O(-2-k)) = -χ(O(k))", all(h0(-2-k)-h1(-2-k) == -(h0(k)-h1(k)) for k in range(-10,11)))
check("表 k=-4..2", [h0(k) for k in range(-4,3)] == [0,0,0,0,1,2,3] and [h1(k) for k in range(-4,3)] == [3,2,1,0,0,0,0])
# 留数の対：z^m（k<m<0）と z^j（0<=j<=-2-k）の積が z^{-1} になる対が完全な対応
for k in range(-6,-1):
    ms = list(range(k+1,0)); js = list(range(0,-1-k))
    P = np.array([[1 if m+j == -1 else 0 for j in js] for m in ms])
    check(f"k={k}: 留数の対は正則（置換行列）", P.shape[0] == P.shape[1] and abs(round(np.linalg.det(P))) == 1)

# 11. 問 B_graph
b = np.array([[-1,1,0],[0,-1,1],[1,0,-1]], float)
L0, L1 = b.T@b, b@b.T
check("graph: L0 = L1 = [[2,-1,-1],...]", np.allclose(L0, [[2,-1,-1],[-1,2,-1],[-1,-1,2]]) and np.allclose(L1, L0))
check("graph: Ker L0 = Ker L1 = C(1,1,1)", np.allclose(L0@np.ones(3),0) and np.linalg.matrix_rank(L0) == 2 and np.linalg.matrix_rank(L1) == 2)
f = np.array([0,2/3,1/3]); c = np.array([1,0,0.])
check("graph: c = (1/3)(1,1,1) + b f", np.allclose(np.ones(3)/3 + b@f, c))

# 12. 楕円曲線上の L_a：零点 a = (m2 - i m1)/2
for (m1,m2) in [(0,0),(1,0),(0,1),(-2,3)]:
    a = (m2 - 1j*m1)/2
    check(f"L_a: (i/2)(m1+im2)+a = 0 at m=({m1},{m2})", abs(0.5j*(m1+1j*m2) + a) < 1e-12)

# 13. 熱核：S^1 の Poisson（θ 関数）と S^2 の超トレース
for t in [0.05, 0.2, 1.0]:
    lhs = sum(exp(-t*m*m) for m in range(-400,401))
    rhs = sqrt(pi/t)*sum(exp(-pi*pi*k*k/t) for k in range(-50,51))
    check(f"Poisson: Σ e^(-tm^2) = √(π/t) Σ e^(-π²k²/t) (t={t})", abs(lhs-rhs) < 1e-9)
for t in [0.01, 0.1, 1.0]:
    tr0 = sum((2*l+1)*exp(-t*l*(l+1)) for l in range(0,3000)); tr2 = tr0
    tr1 = sum(2*(2*l+1)*exp(-t*l*(l+1)) for l in range(1,3000))
    check(f"S^2: Tr0+Tr2-Tr1 = 2 (t={t})", abs(tr0+tr2-tr1-2) < 1e-9)
t = 1e-3
tr0 = sum((2*l+1)*exp(-t*l*(l+1)) for l in range(0,20000))
check("S^2: Tr e^{-tΔ0} ≈ (4πt)^{-1}·4π = 1/t（t→0）", abs(tr0*t - 1) < 1e-3)

# 14. 問 B_bmodel：e^{δt}(∂_t+δ-r)v = (∂_t - r)(e^{δt}v)（多項式×指数で確認）
ts = np.linspace(-2,2,40001); dt = ts[1]-ts[0]
v = np.exp(-ts**2); dl, r = 0.7, 0.2
lhs = np.gradient(np.exp(dl*ts)*v, dt) - r*np.exp(dl*ts)*v
rhs = np.exp(dl*ts)*(np.gradient(v, dt) + (dl-r)*v)
check("b-model の共役", np.allclose(lhs[2:-2], rhs[2:-2], atol=1e-5))

# 15. Kähler 曲面の Hodge 数（K3、2 次元トーラス）とインスタントンの次元
def surf(q,pg,h): b=[1,2*q,2*pg+h,2*q,1]; return b, 2-4*q+2*pg+h
check("K3: b2=22, χ=24", surf(0,1,20) == ([1,0,22,0,1],24))
check("2 次元トーラス: b=(1,4,6,4,1), χ=0", surf(2,1,4) == ([1,4,6,4,1],0))
check("S^4, k=1: 8k-3(1-b1+b+) = 5", 8*1 - 3*(1-0+0) == 5)
check("S^2×S^2: χ=4", sum((-1)**k*b for k,b in enumerate([1,0,2,0,1])) == 4)

print(f"\n{sum(ok)}/{len(ok)} OK")
