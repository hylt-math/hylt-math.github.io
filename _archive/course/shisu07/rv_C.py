# R-C 査読の検算（numpy・fractions のみ）
import numpy as np
from fractions import Fraction as Fr
from math import factorial, comb
ok = 0
def check(c, msg):
    global ok
    assert c, msg
    ok += 1
    print("OK", msg)

# 1. 留数の写像の符号：Mel(1_{(0,1]} x^{i l0}(log x)^{k-1}) = (-1)^{k-1}(k-1)! i^k/(l-l0)^k,
#    -i^k/(k-1)! を掛けると (l-l0)^{-k}
t = np.linspace(0, 80, 400001)
for (l0, l, k) in [(0.3-0.5j, 1.1+0.4j, 1), (0.3-0.5j, -0.7+0.2j, 2), (1j, 0.5+2j, 3)]:
    f = np.exp(1j*(l-l0)*t)*(-t)**(k-1)
    val = np.trapezoid(f, t)
    exact = (-1)**(k-1)*factorial(k-1)*1j**k/(l-l0)**k
    check(abs(val-exact) < 1e-5, f"Mellin of cut-off log term k={k}")
    check(abs(-1j**k/factorial(k-1)*exact - 1/(l-l0)**k) < 1e-12, f"tau normalisation k={k}")

# 2. (C:eq:formaleq) を作る関数：Y が点、I(λ) が行列多項式の係数リスト
def formal_dim(coeffs, l0, K):
    """I(λ)=Σ c_j λ^j（行列）。x^{iλ0}Σ_{k≤K}(log x)^k v_k の方程式の解空間の次元"""
    n = coeffs[0].shape[0]
    deg = len(coeffs)-1
    def deriv(j):
        return sum(coeffs[p]*(factorial(p)//factorial(p-j))*l0**(p-j) for p in range(j, deg+1)) if j <= deg else 0*coeffs[0]
    rows = []
    for l in range(K+1):
        row = np.zeros((n, n*(K+1)), complex)
        for j in range(K-l+1):
            row[:, n*(l+j):n*(l+j+1)] += comb(l+j, j)*(-1j)**j*deriv(j)
        rows.append(row)
    M = np.vstack(rows)
    return n*(K+1) - np.linalg.matrix_rank(M, tol=1e-9)

def hankel_rank(A):  # A[k-1] = A_k, k=1..N
    N = len(A); n = A[0].shape[0]
    H = np.zeros((n*N, n*N), complex)
    for k in range(N):
        for j in range(N):
            if k+j < N:
                H[n*k:n*k+n, n*j:n*j+n] = A[k+j]
    return np.linalg.matrix_rank(H, tol=1e-9)

# 2a. Jordan 例（B_jordan の k0 成分）：I = iλ + k0 + N、λ0 = i k0
N = np.array([[0, 1], [0, 0]], complex); I2 = np.eye(2)
k0 = 3; l0 = 1j*k0
co = [k0*I2+N, 1j*I2]
check(formal_dim(co, l0, 4) == 2, "Jordan: dim F = 2 (formal eqs, K=4)")
A1 = -1j*I2; A2 = N
check(hankel_rank([A1, A2]) == 2, "Jordan: Hankel rank = 2")
check(np.linalg.matrix_rank(A1)+np.linalg.matrix_rank(A2) == 3, "Jordan: sum of ranks of A_k = 3 (not 2)")
# Laurent 係数を数値で確かめる
for z in [1e-3, 2e-3j]:
    lam = l0+z
    inv = np.linalg.inv(1j*lam*I2+k0*I2+N)
    check(np.allclose(inv, A1/z+A2/z**2, atol=1e-6), "Jordan Laurent expansion exact")
# log を含む形式解 x^{-k0}((1,0)log x + (0,-1)) を直接
a = np.array([1, 0]); b = np.array([0, -1])
# I(P)(x^{iλ0}(a L + b)) = x^{iλ0}( I(λ0)(aL+b) - i I'(λ0) a )
check(np.allclose((k0*I2+N - k0*I2)@a, 0) and np.allclose((N)@b - 1j*1j*a, 0), "Jordan log formal solution")

# 2b. 反例：I = diag(λ^2, -λ(λ+i))（Y が点、P=diag(-(x∂x)^2, (x∂x)(x∂x-1))）
c0 = np.zeros((2, 2), complex); c1 = np.diag([0, -1j]).astype(complex); c2 = np.diag([1, -1]).astype(complex)
check(formal_dim([c0, c1, c2], 0, 5) == 3, "diag(λ², -λ(λ+i)): dim F(0) = 3")
B2 = np.diag([1, 0]).astype(complex); B1 = np.diag([0, 1j])  # -1/(λ(λ+i)) の 0 での留数 = i
for z in [1e-4, 1e-4j, -2e-4]:
    inv = np.linalg.inv(c1*z+c2*z**2)
    check(np.linalg.norm(inv-(B1/z+B2/z**2)) < 2, "diag example: principal part B1/z+B2/z^2 (remainder bounded)")
check(hankel_rank([B1, B2]) == 3, "diag example: Hankel rank 3")
check(np.linalg.matrix_rank(B1)+np.linalg.matrix_rank(B2) == 2 and 2*np.linalg.matrix_rank(B2) == 2,
      "diag example: sum of ranks 2, order×rank A_N 2 (both ≠ 3)")

# 2c. b Laplacian λ=0：I = λ^2 + Δ_Y、Δ_Y の核の次元 r=2、正の固有値 1 つ（3 次元の束で模型）
D = np.diag([0, 0, 4.0]).astype(complex)
check(formal_dim([D, 0*D, np.eye(3, dtype=complex)], 0, 5) == 4, "b Laplacian: dim F(0) = 2r = 4")
P0 = np.diag([1, 1, 0]).astype(complex)
check(hankel_rank([0*P0, P0]) == 4, "b Laplacian: Hankel rank 2r")
check(formal_dim([D, 0*D, np.eye(3, dtype=complex)], 2j, 4) == 1, "b Laplacian: dim F(i sqrt nu)=1")

# 2d. スカラー q の N 位の零点
for Nn in [1, 2, 3, 4]:
    # q = (λ-1)^Nn (λ+2)
    q = np.poly1d([1, -1])**Nn*np.poly1d([1, 2])
    co = [np.array([[c]], complex) for c in q.coeffs[::-1]]
    check(formal_dim(co, 1, Nn+3) == Nn, f"scalar zero of order {Nn}: dim F = {Nn}")

# 3. C_frob の漸化式
a_, b_ = [Fr(1)], [Fr(0)]
for n in range(1, 30):
    bn = -b_[n-1]/(n*(n-1)) if n > 1 else Fr(-1)
    if n == 1:
        an = Fr(0)
    else:
        an = -(a_[n-1]+(2*n-1)*bn)/(n*(n-1))
    a_.append(an); b_.append(bn)
check(b_[1] == -1 and b_[2] == Fr(1, 2) and a_[2] == Fr(-3, 4), "C_frob b1, b2, a2")
check(all(b_[n] == Fr((-1)**n, factorial(n)*factorial(n-1)) for n in range(1, 30)), "C_frob closed form of b_n")
check(all(abs(a_[n]) <= 3 for n in range(30)), "C_frob |a_n| <= 3 (a_1 = 0)")
# 解の検算：x=0.3 で P u = 0（D=x d/dx を数値微分せず、項ごとに）
x = 0.3; L = np.log(x)
def term(n, a, b):  # P(x^n(a+bL)) を x^n と x^{n+1} の部分に分けず値で
    return x**n*(n*(n-1)*(a+b*L)+(2*n-1)*b)
Pu = sum(term(n, float(a_[n]), float(b_[n])) for n in range(30)) + sum(x*x**n*(float(a_[n])+float(b_[n])*L) for n in range(30))
check(abs(Pu) < 1e-12, "C_frob series solves Pu=0 numerically")
# I(P)(x log x) = x
check(term(1, 0, 1) == x, "C_frob: I(P)(x log x) = x")

# 4. b Laplacian の (b)：∫ t θ''(t-T) dt = -1（θ(s)=s^2(3-2s) 型の滑らかでない例でなく smoothstep で）
s = np.linspace(0, 1, 200001)
th = lambda s: np.where(s <= 0, 0, np.where(s >= 1, 1, np.exp(-1/np.clip(s,1e-300,None))/(np.exp(-1/np.clip(s,1e-300,None))+np.exp(-1/np.clip(1-s,1e-300,None)))))
v = th(s); d1 = np.gradient(v, s); d2 = np.gradient(d1, s)
T = 5.0
check(abs(np.trapezoid((s+T)*d2, s)+1) < 1e-3 and abs(np.trapezoid(d2, s)) < 1e-3, "C_blap: ∫θ''=0, ∫tθ''=-1")

# 5. C_twoend：ランダムな固有値で (b)(c) の公式の整合
rng = np.random.default_rng(1)
lam = np.concatenate([np.round(rng.normal(0, 3, 25), 2), [0, 0]])
def ind(al):
    return sum((al < l < -al) for l in lam) - sum((-al < l < al) for l in lam)
for al, be in [(-2.123, 1.517), (-0.0571, 0.0571), (0.333, 4.441), (-5.01, -1.23)]:
    rhs = sum(al < l < be for l in lam)+sum(al < -l < be for l in lam)
    check(ind(al)-ind(be) == rhs, f"C_twoend relative formula ({al},{be})")
    check(ind(-al) == -ind(al), f"C_twoend symmetry {al}")

# 6. C_blap(a)：Y=S^1 で ind_α は奇数
for al in [0.5, 1.5, 2.7, 5.2]:
    Nal = sum(2 for n in range(1, 20) if n < al)
    check((-1-Nal) % 2 == 1, f"C_blap S^1 odd index α={al}")


# 7. Dirac / b Laplacian の留数、Gamma の留数と tau の符号
mu = 0.7
for z in [1e-6, 1e-6j]:
    lam = 1j*mu+z
    check(abs(z/(1j*lam+mu) - (-1j)) < 1e-6, "Dirac: (i lam+mu)^{-1} ~ -i/(lam-i mu)")
nu = 2.3; r = np.sqrt(nu)
for sgn in [1, -1]:
    z = 1e-7; lam = sgn*1j*r+z
    check(abs(z/(lam**2+nu) - sgn/(2j*r)) < 1e-5, f"b Laplacian residue at {sgn}i sqrt(nu)")
# Gamma(-i lam) の lam=-in での留数 i(-1)^n/n!、tau で x^n(-1)^n/n!
from math import gamma
for n in range(4):
    z = 1e-7
    lam = -1j*n+z
    # Gamma(w) near w=-n: (-1)^n/(n!(w+n)); w=-i lam = -n - i z
    res_w = (-1)**n/factorial(n)
    res_lam = res_w*(1/(-1j))  # dw = -i dlam -> 1/(w+n) = 1/(-i z) = i/z
    check(abs(res_lam - 1j*(-1)**n/factorial(n)) < 1e-12, f"Gamma residue n={n}")
    check(abs(-1j*res_lam - (-1)**n/factorial(n)) < 1e-12, f"tau gives Taylor coeff n={n}")

# 8. C:lem:indep の下からの評価 ∫_T^{T+L}|h|^2 >= LS - C1（スカラー、数値）
xi = np.array([0.3, -1.1, 2.0]); bb = np.array([1.0, -0.5+0.2j, 0.7j])
S = np.sum(abs(bb)**2); C1 = sum(2*abs(bb[j])*abs(bb[k])/abs(xi[j]-xi[k]) for j in range(3) for k in range(3) if j != k)
L = 2*C1/S+1
for T in [0.0, 3.7, 50.2]:
    tt = np.linspace(T, T+L, 200001)
    h = np.sum(bb[:, None]*np.exp(-1j*xi[:, None]*tt), axis=0)
    check(np.trapezoid(abs(h)**2, tt) >= L*S - C1 - 1e-6 and L*S-C1 >= L*S/2, f"indep lower bound T={T}")

# 9. C_frob：|a_n|<=3 の帰納の不等式 (3+2n)/(n(n-1))<=3 (n>=3)、(0+4)/2<=3
check(all((3+2*n)/(n*(n-1)) <= 3 for n in range(3, 200)) and 4/2 <= 3, "C_frob induction bound")
# 漸化式の検算：u = 1 + Σ x^n(a_n+b_n L) を厳密に D(D-1)u + x u の係数で
for n in range(1, 25):
    lhs = n*(n-1)*a_[n] + (2*n-1)*b_[n] + a_[n-1]
    lhsL = n*(n-1)*b_[n] + b_[n-1]
    check(lhs == 0 and lhsL == 0, f"C_frob recurrence n={n}") if n < 4 else None
    assert lhs == 0 and lhsL == 0

# 10. C_adj：Jordan の P^* の形式解（-i k0 で 2 次元）と Hankel の随伴
NT = N.T.copy()
co_star = [k0*I2 + NT - k0*I2*0, -1j*I2]  # I(P*,lam) = -i lam + k0 + N^T (成分 k0)
l0s = -1j*k0
check(formal_dim(co_star, l0s, 4) == 2, "C_adj: dim F(P*, -i k0) = 2")
Hs = np.block([[A1.conj().T, A2.conj().T], [A2.conj().T, 0*I2]])
H = np.block([[A1, A2], [A2, 0*I2]])
check(np.allclose(Hs, H.conj().T) and np.linalg.matrix_rank(Hs) == np.linalg.matrix_rank(H) == 2, "C_adj: Hankel(P*) = Hankel(P)^*")
for z in [1e-3, 1e-3j]:
    lam = l0s+z
    inv = np.linalg.inv(-1j*lam*I2 + k0*I2 + NT)
    check(np.allclose(inv, A1.conj().T/z + A2.conj().T/z**2, atol=1e-6), "C_adj: Laurent of I(P*)^{-1} = sum A_k^*/(lam - conj l0)^k")
# (0,c)log x + (c,d) が解
for c, d in [(1, 0), (0, 1), (2-1j, 0.5)]:
    a = np.array([0, c]); b = np.array([c, d])
    check(np.allclose(NT@a, 0) and np.allclose(NT@b - a, 0), "C_adj: explicit formal solutions of P*")

# 11. 定理 C:thm:asym の第 2 段：α+1 が -Im Σ_α に入る例でも [γ1, α+1) は選べる
alpha = 0.0; roots = [1.0, 1.0+0.0]  # -Im specb ∩ (α,∞) = {1} = {α+1}
Sig = sorted(set([r+l for r in roots if r > alpha for l in range(5)]))
g1 = 0.9
check(1.0 in Sig and all(not (g1 <= s_ < alpha+1) for s_ in Sig), "asym step 2: half-open interval choice possible when α+1 ∈ -ImΣ")

# 12. C_twoend(a)：+ 側 I_+^{-1} = i/(lam+i mu)
for mu_ in [0.4, -1.3]:
    z = 1e-7; lam = -1j*mu_+z
    check(abs(-z/(1j*lam-mu_) - 1j) < 1e-6, f"C_twoend: residue of I_+^-1 at -i mu (mu={mu_})")

print("ALL OK", ok)
