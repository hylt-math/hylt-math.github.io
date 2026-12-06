# -*- coding: utf-8 -*-
"""担当 C（§6 Getzler の再スケーリングと局所指数定理）の検算。
numpy と fractions だけを使う。実行：python3 check_C.py > check_C.out
規約（partA/partB v1 と brief_v2 に合わせる）：
  Clifford: c(v)^2 = -|v|^2, Gamma = i^m c_1...c_n, S^+ = {Gamma=+1}
  R_{ijkl} = <R(e_k,e_l)e_j, e_i>,  Omega^i_j = (1/2) sum_{kl} R_{ijkl} e^k e^l
  Ahat = det^{1/2}( (X/2)/sinh(X/2) ), X = (i/2pi) Omega ;  ch(E/S) = str_{E/S} exp((i/2pi) F^{E/S})
"""
import itertools, math
import numpy as np
from fractions import Fraction

rng = np.random.default_rng(20261205)
NPASS = 0
NFAIL = 0
def check(name, ok, info=""):
    global NPASS, NFAIL
    if ok:
        NPASS += 1
    else:
        NFAIL += 1
    print(("[OK]  " if ok else "[NG]  ") + name + (("   " + info) if info else ""))

def close(a, b, tol=1e-9):
    return np.max(np.abs(np.asarray(a) - np.asarray(b))) < tol

# ---------------------------------------------------------------
# 外積代数 Lambda(R^n)：基底は部分集合（ビット列）
# ---------------------------------------------------------------
def popcount(x):
    return bin(x).count("1")

def wedge_sign(I, J):
    """e^I ∧ e^J = sign * e^{I|J}（I,J は交わらない）。sign = (-1)^{#{(i,j): i in I, j in J, i>j}}"""
    s = 0
    for j in range(J.bit_length()):
        if J >> j & 1:
            s += popcount(I >> (j + 1))
    return -1 if s % 2 else 1

class Ext:
    """Lambda(R^n) ⊗ Mat_N の元：shape (2^n, N, N) の配列"""
    def __init__(self, n, N):
        self.n, self.N, self.D = n, N, 2 ** n
        self.sg = np.zeros((self.D, self.D), dtype=int)
        for I in range(self.D):
            for J in range(self.D):
                if I & J == 0:
                    self.sg[I, J] = wedge_sign(I, J)
    def zero(self):
        return np.zeros((self.D, self.N, self.N), dtype=complex)
    def one(self):
        z = self.zero(); z[0] = np.eye(self.N); return z
    def mul(self, A, B):
        C = self.zero()
        nzA = [I for I in range(self.D) if np.any(A[I])]
        nzB = [J for J in range(self.D) if np.any(B[J])]
        for I in nzA:
            for J in nzB:
                if I & J == 0:
                    C[I | J] += self.sg[I, J] * (A[I] @ B[J])
        return C
    def exp(self, A):
        # A は次数正の部分だけ（冪零）を仮定
        R = self.one(); T = self.one()
        for k in range(1, self.n + 2):
            T = self.mul(T, A) / k
            R = R + T
        return R
    def scal(self, A):
        """Mat_N 部分が 1x1 のとき複素数の配列に"""
        return A[:, 0, 0]

def e_form(n, idx):
    """e^{i1}∧...∧e^{ik} のビット列と符号（idx は 0 始まりの添字列）"""
    s, I = 1, 0
    for a in idx:
        if I >> a & 1:
            return 0, 0
        s *= wedge_sign(I, 1 << a)
        I |= 1 << a
    return I, s

# ---------------------------------------------------------------
# 1. スピノル表現と超トレース
# ---------------------------------------------------------------
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Zm = np.array([[1, 0], [0, -1]], dtype=complex)
I2 = np.eye(2, dtype=complex)

def kron_list(ms):
    out = np.array([[1]], dtype=complex)
    for M in ms:
        out = np.kron(out, M)
    return out

def spinor_rep(m):
    cs = []
    for j in range(m):
        for P in (X, Y):
            ms = [Zm] * j + [P] + [I2] * (m - j - 1)
            cs.append(1j * kron_list(ms))
    return cs

def prod(ms, dim):
    out = np.eye(dim, dtype=complex)
    for M in ms:
        out = out @ M
    return out

print("== 1. Clifford 関係式・カイラリティ・超トレース（S） ==")
for m in (1, 2, 3):
    n = 2 * m; c = spinor_rep(m); d = 2 ** m
    ok = all(close(c[a] @ c[b] + c[b] @ c[a], -2 * (a == b) * np.eye(d)) for a in range(n) for b in range(n))
    check(f"n={n}: c_a c_b + c_b c_a = -2 delta_ab", ok)
    G = (1j) ** m * prod(c, d)
    check(f"n={n}: Gamma^2 = 1、Gamma は c_a と反可換", close(G @ G, np.eye(d)) and all(close(G @ ca, -ca @ G) for ca in c))
    worst = 0
    for k in range(n):
        for I in itertools.combinations(range(n), k):
            worst = max(worst, abs(np.trace(G @ prod([c[a] for a in I], d))))
    check(f"n={n}: |I|<n なら str(c_I)=0", worst < 1e-12, f"max |str| = {worst:.1e}")
    v = np.trace(G @ prod(c, d))
    check(f"n={n}: str(c_1...c_n) = (-2i)^m", abs(v - (-2j) ** m) < 1e-12, f"値 {v:.4g}、(-2i)^m = {(-2j)**m}")
    check(f"n={n}: Gamma c_1...c_n = i^(-m)", close(G @ prod(c, d), (1j) ** (-m) * np.eye(d)))

# ---------------------------------------------------------------
# 2. 対称化写像 c と記号写像
# ---------------------------------------------------------------
print("== 2. 対称化写像・フィルトレーション・記号 ==")
m = 2; n = 4; c = spinor_rep(m); d = 4
def cmap(alpha):
    """alpha: 長さ 2^n のベクトル（Lambda の元）-> Cl の行列"""
    out = np.zeros((d, d), dtype=complex)
    for I in range(2 ** n):
        if alpha[I] != 0:
            idx = [a for a in range(n) if I >> a & 1]
            out += alpha[I] * prod([c[a] for a in idx], d)
    return out
def cinv(Mat):
    """Cl の行列 -> Lambda（c_I が tr(c_I^dag c_J) = d delta で直交することを使う）"""
    out = np.zeros(2 ** n, dtype=complex)
    for I in range(2 ** n):
        idx = [a for a in range(n) if I >> a & 1]
        cI = prod([c[a] for a in idx], d)
        out[I] = np.trace(cI.conj().T @ Mat) / d
    return out
ext1 = Ext(n, 1)
def wedge(a, b):
    A = np.zeros((2 ** n, 1, 1), dtype=complex); A[:, 0, 0] = a
    B = np.zeros((2 ** n, 1, 1), dtype=complex); B[:, 0, 0] = b
    return ext1.mul(A, B)[:, 0, 0]
def iota(vv, alpha):
    out = np.zeros(2 ** n, dtype=complex)
    for I in range(2 ** n):
        if alpha[I] == 0: continue
        for a in range(n):
            if I >> a & 1:
                s = (-1) ** popcount(I & ((1 << a) - 1))
                out[I & ~(1 << a)] += vv[a] * s * alpha[I]
    return out
def vec1(vv):
    out = np.zeros(2 ** n, dtype=complex)
    for a in range(n): out[1 << a] = vv[a]
    return out
# 反対称化の公式
ok = True
for k in (2, 3, 4):
    vs = [rng.normal(size=n) for _ in range(k)]
    lhs = np.zeros(2 ** n, dtype=complex); lhs[0] = 1
    for vv in vs: lhs = wedge(lhs, vec1(vv))
    rhs = np.zeros((d, d), dtype=complex)
    for p in itertools.permutations(range(k)):
        sgn = np.linalg.det(np.eye(k)[list(p)])
        rhs += sgn * prod([sum(vs[p[i]][a] * c[a] for a in range(n)) for i in range(k)], d)
    rhs /= math.factorial(k)
    ok &= close(cmap(lhs), rhs)
check("c(v_1∧…∧v_k) = (1/k!) Σ sgn(σ) c(v_σ1)…c(v_σk)（k=2,3,4、乱数）", ok)
# c(v) c(alpha) = c(v∧alpha - iota_v alpha)
ok = True
for _ in range(5):
    vv = rng.normal(size=n); al = rng.normal(size=2 ** n) + 1j * rng.normal(size=2 ** n)
    lhs = sum(vv[a] * c[a] for a in range(n)) @ cmap(al)
    rhs = cmap(wedge(vec1(vv), al) - iota(vv, al))
    ok &= close(lhs, rhs)
check("c(v) c(α) = c(v∧α − ι_v α)（乱数 5 回）", ok)
# 記号の積：sigma_{k+l}(c(α)c(β)) = α∧β（α,β 斉次）
ok = True
for k in range(n + 1):
    for l in range(n + 1 - k):
        al = np.zeros(2 ** n, dtype=complex); be = np.zeros(2 ** n, dtype=complex)
        for I in range(2 ** n):
            if popcount(I) == k: al[I] = rng.normal()
            if popcount(I) == l: be[I] = rng.normal()
        prodv = cinv(cmap(al) @ cmap(be))
        deg_ok = all(abs(prodv[I]) < 1e-12 for I in range(2 ** n) if popcount(I) > k + l)
        top = np.array([prodv[I] if popcount(I) == k + l else 0 for I in range(2 ** n)])
        ok &= deg_ok and close(top, wedge(al, be))
check("Cl^(k)Cl^(l) ⊂ Cl^(k+l) かつ σ_{k+l}(c(α)c(β)) = α∧β（全次数）", ok)
# delta_lambda c(v) delta_lambda^{-1} = λ^{-1} ε(v) − λ ι(v)
lam = 0.37; vv = rng.normal(size=n)
def delta(al, lam):
    return np.array([lam ** (-popcount(I)) * al[I] for I in range(2 ** n)])
ok = True
for _ in range(3):
    al = rng.normal(size=2 ** n) + 0j
    lhs = delta(cinv(sum(vv[a] * c[a] for a in range(n)) @ cmap(delta(al, 1 / lam))), lam)
    rhs = wedge(vec1(vv), al) / lam - lam * iota(vv, al)
    ok &= close(lhs, rhs)
check("δ_λ c(v) δ_λ^{-1} = λ^{-1} ε(v) − λ ι(v)", ok)
# 2 形式：c(½ΣA_ab e^a e^b) = ½ Σ A_ab c_a c_b、rho(A)=¼ΣA^b_a c_a c_b の記号
A = rng.normal(size=(n, n)); A = A - A.T
al = np.zeros(2 ** n, dtype=complex)
for a in range(n):
    for b in range(n):
        if a != b:
            I, s = e_form(n, [a, b]); al[I] += 0.5 * A[a, b] * s
check("c(½Σ A_ab e^a∧e^b) = ½Σ A_ab c_a c_b", close(cmap(al), 0.5 * sum(A[a, b] * c[a] @ c[b] for a in range(n) for b in range(n))))
rhoA = 0.25 * sum(A[b, a] * c[a] @ c[b] for a in range(n) for b in range(n))
ok = all(close(rhoA @ c[k] - c[k] @ rhoA, sum(A[b, k] * c[b] for b in range(n))) for k in range(n))
check("[ρ(A), c(v)] = c(Av)（ρ(A)=¼Σ A^b_a c_a c_b）", ok)
B_ = rng.normal(size=(n, n)); B_ = B_ - B_.T
rhoB = 0.25 * sum(B_[b, a] * c[a] @ c[b] for a in range(n) for b in range(n))
AB = A @ B_ - B_ @ A
rhoAB = 0.25 * sum(AB[b, a] * c[a] @ c[b] for a in range(n) for b in range(n))
check("[ρ(A), ρ(B)] = ρ([A,B])（Lie 環の準同型）", close(rhoA @ rhoB - rhoB @ rhoA, rhoAB))

# ---------------------------------------------------------------
# 3. Clifford 加群の超トレース：E = Λ(R^n)⊗C（左右の Clifford 作用）
# ---------------------------------------------------------------
print("== 3. 相対超トレース（E=S⊗W と E=Λ） ==")
def ext_ops(n):
    D = 2 ** n
    eps = []
    for a in range(n):
        Mt = np.zeros((D, D))
        for I in range(D):
            if not I >> a & 1:
                Mt[I | (1 << a), I] = (-1) ** popcount(I & ((1 << a) - 1))
        eps.append(Mt.astype(complex))
    return eps, [e.T.copy() for e in eps]
for m in (1, 2):
    n = 2 * m; D = 2 ** n
    eps, io = ext_ops(n)
    cl = [eps[a] - io[a] for a in range(n)]
    cr = [eps[a] + io[a] for a in range(n)]
    par = np.diag([(-1) ** popcount(I) for I in range(D)]).astype(complex)
    G = (1j) ** m * prod(cl, D)
    ok = all(close(cl[a] @ cr[b] + cr[b] @ cl[a], 0) for a in range(n) for b in range(n))
    check(f"n={n}: 左右の Clifford 作用は反可換、ĉ(v)^2=|v|^2", ok and all(close(cr[a] @ cr[a], np.eye(D)) for a in range(n)))
    # 可換子環の元：ĉ の偶数積、ĉ の奇数積×Gamma
    basis_B = []
    for k in range(n + 1):
        for J in itertools.combinations(range(n), k):
            M = prod([cr[a] for a in J], D)
            basis_B.append(M if k % 2 == 0 else M @ G)
    ok = all(close(b @ ca, ca @ b) for b in basis_B for ca in cl)
    check(f"n={n}: End_Cl(Λ) の元（ĉ の偶数積、奇数積×Γ）は c と可換", ok)
    for grading, gname in ((par, "次数の偶奇"), (G, "Γ（符号数）")):
        epsW = G @ grading
        worst = 0; ok2 = True
        for _ in range(4):
            b = sum(rng.normal() * bb for bb in basis_B)
            for k in range(n):
                for I in itertools.combinations(range(n), k):
                    worst = max(worst, abs(np.trace(grading @ prod([cl[a] for a in I], D) @ b)))
            lhs = np.trace(grading @ prod(cl, D) @ b)
            strES = np.trace(G @ grading @ b) / 2 ** m
            ok2 &= abs(lhs - (-2j) ** m * strES) < 1e-9
        check(f"n={n}, {gname}: |I|<n で str_E(c_I b)=0、str_E(c_1…c_n b) = (-2i)^m str_E/S(b)", worst < 1e-9 and ok2, f"max {worst:.1e}")
# E = S⊗W：str_E/S(1⊗β) = str_W(β)
m = 2; n = 4; c = spinor_rep(m); d = 4
G = (1j) ** m * prod(c, d)
epsWp = np.diag([1, 1, -1]).astype(complex)
beta = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
epsE = np.kron(G, epsWp)
val = np.trace(np.kron(G, np.eye(3)) @ epsE @ np.kron(np.eye(d), beta)) / 2 ** m
check("E=S⊗W：str_E/S(1⊗β) = str_W β", abs(val - np.trace(epsWp @ beta)) < 1e-12)

# ---------------------------------------------------------------
# 4. 局所指数密度：(4π)^(-m) str_E( c(top 成分) ) と特性形式の比較
#    M = det^{1/2}( (Ω/2)/sinh(Ω/2) ) exp(-F^{E/S})   （Ω, F は点 x0 の値。Λ^2 値）
# ---------------------------------------------------------------
print("== 4. 局所指数密度と Ahat・ch・e・L ==")
def series_coeffs(fun_name, K):
    """1 変数べき級数の係数（Fraction）"""
    # B_n を使わず、直接 sinh, cosh の級数の割り算で作る
    sh = [Fraction(0)] * (K + 2); ch = [Fraction(0)] * (K + 2)
    for k in range(K + 2):
        if k % 2 == 1: sh[k] = Fraction(1, math.factorial(k))
        else: ch[k] = Fraction(1, math.factorial(k))
    shs = sh[1:] + [Fraction(0)]  # sinh(s)/s
    def inv(a):
        b = [Fraction(0)] * (K + 1); b[0] = 1 / a[0]
        for k in range(1, K + 1):
            b[k] = -sum(a[i] * b[k - i] for i in range(1, k + 1)) / a[0]
        return b
    def mul(a, b):
        return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(K + 1)]
    if fun_name == "s/sinh":
        return inv(shs[:K + 1])
    if fun_name == "s coth":
        return mul(ch[:K + 1], inv(shs[:K + 1]))
    if fun_name == "log s/sinh":
        # log(s/sinh s) = -log(sinh s/s)
        a = shs[:K + 1]; t = [x for x in a]; t[0] = Fraction(0)  # a-1
        out = [Fraction(0)] * (K + 1); p = [Fraction(1)] + [Fraction(0)] * K
        for j in range(1, K + 1):
            p = mul(p, t)
            out = [out[i] - Fraction((-1) ** (j + 1), j) * p[i] for i in range(K + 1)]
        return out
    if fun_name == "log s/tanh":
        a = mul(ch[:K + 1], inv(shs[:K + 1]))  # s coth s = s/tanh s
        t = [x for x in a]; t[0] = Fraction(0)
        out = [Fraction(0)] * (K + 1); p = [Fraction(1)] + [Fraction(0)] * K
        for j in range(1, K + 1):
            p = mul(p, t)
            out = [out[i] + Fraction((-1) ** (j + 1), j) * p[i] for i in range(K + 1)]
        return out
    raise ValueError

def matfun_tr(ext, Om, coeffs):
    """tr Σ_k coeffs[k] Om^k（Om は n×n 行列で各成分が Λ^2 値スカラー）。Λ のスカラー値で返す"""
    n = len(Om)
    # 行列の積を Λ 値で
    def mm(P, Q):
        R = [[ext.zero() for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                acc = ext.zero()
                for k in range(n):
                    if np.any(P[i][k]) and np.any(Q[k][j]):
                        acc = acc + ext.mul(P[i][k], Q[k][j])
                R[i][j] = acc
        return R
    Id = [[ext.one() if i == j else ext.zero() for j in range(n)] for i in range(n)]
    Pk = Id; tot = ext.zero()
    for k in range(len(coeffs)):
        if k > 0: Pk = mm(Pk, Om)
        if coeffs[k] != 0:
            tot = tot + float(coeffs[k]) * sum(Pk[i][i] for i in range(n))
        if 2 * k > ext.n: break
    return tot

def random_curv(n, pair=False):
    R = rng.normal(size=(n, n, n, n))
    R = R - R.transpose(1, 0, 2, 3)
    R = R - R.transpose(0, 1, 3, 2)
    if pair:
        R = R + R.transpose(2, 3, 0, 1)
    return R / 4

def Omega_forms(ext, R, scale=1.0):
    n = ext.n
    Om = [[ext.zero() for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for k in range(n):
                for l in range(n):
                    if k != l:
                        I, s = e_form(n, [k, l])
                        Om[a][b][I] += 0.5 * scale * R[a, b, k, l] * s * np.eye(ext.N)
    return Om

def Ahat_form(ext, Om, X_scale):
    """det^{1/2}((X/2)/sinh(X/2)) で X = X_scale*Om：exp(½ tr log Q(X/2))"""
    K = ext.n
    co = series_coeffs("log s/sinh", K)
    # Q(X/2) の log は Σ co[k] (X/2)^k
    co2 = [co[k] * Fraction(1, 2 ** k) for k in range(len(co))]
    n = ext.n
    OmS = [[X_scale * Om[i][j] for j in range(n)] for i in range(n)]
    t = matfun_tr(ext, OmS, co2)
    return ext.exp(0.5 * t)

def L_form(ext, Om, X_scale):
    co = series_coeffs("log s/tanh", ext.n)
    n = ext.n
    OmS = [[X_scale * Om[i][j] for j in range(n)] for i in range(n)]
    return ext.exp(0.5 * matfun_tr(ext, OmS, co))

def pf_top(Om, n, ext):
    """Pf(Om) の e^{1..n} 係数（Om の成分は Λ^2）"""
    m = n // 2; tot = ext.zero()
    for p in itertools.permutations(range(n)):
        sgn = round(np.linalg.det(np.eye(n)[list(p)]))
        term = ext.one()
        for i in range(m):
            term = ext.mul(term, Om[p[2 * i]][p[2 * i + 1]])
        tot = tot + sgn * term
    tot = tot / (2 ** m * math.factorial(m))
    return tot[2 ** n - 1][0, 0]

def density_via_getzler(n, cl, grading, Fop, R):
    """(4π)^{-m} str_E( c_1...c_n · [det^{1/2}((Ω/2)/sinh(Ω/2)) e^{-F}]_top )
       Fop[k][l]: F^{E/S}(e_k,e_l) の行列（E 上、Clifford と可換）"""
    m = n // 2; Dm = cl[0].shape[0]
    ext = Ext(n, Dm)
    Om = Omega_forms(ext, R)
    Ah = Ahat_form(ext, Om, 1.0)  # det^{1/2}((Ω/2)/sinh(Ω/2))
    Fform = ext.zero()
    for k in range(n):
        for l in range(n):
            if k != l:
                I, s = e_form(n, [k, l]); Fform[I] += 0.5 * s * Fop[k][l]
    Mform = ext.mul(Ah, ext.exp(-Fform))
    top = Mform[2 ** n - 1]
    return np.trace(grading @ prod(cl, Dm) @ top) / (4 * math.pi) ** m

for m in (1, 2):
    n = 2 * m; D = 2 ** n
    eps, io = ext_ops(n)
    cl = [eps[a] - io[a] for a in range(n)]
    cr = [eps[a] + io[a] for a in range(n)]
    par = np.diag([(-1) ** popcount(I) for I in range(D)]).astype(complex)
    G = (1j) ** m * prod(cl, D)
    for trial in range(2):
        R = random_curv(n, pair=False)
        # 誘導接続の曲率が ρ(Ω) + F^{Λ/S} に分かれること：F^{Λ/S}(e_k,e_l) = ¼ Σ_ab Ω^a_b(e_k,e_l) ĉ_a ĉ_b
        Fop = [[0.25 * sum(R[a, b, k, l] * cr[a] @ cr[b] for a in range(n) for b in range(n)) for l in range(n)] for k in range(n)]
        okdec = True
        for k in range(n):
            for l in range(n):
                RL = sum(R[a, b, k, l] * eps[a] @ io[b] for a in range(n) for b in range(n))  # 微分としての作用
                rho = 0.25 * sum(R[b, a, k, l] * cl[a] @ cl[b] for a in range(n) for b in range(n))
                okdec &= close(RL, rho + Fop[k][l])
        check(f"n={n}: Λ の曲率 = ρ(Ω) + ¼ΣΩ^a_b ĉ_a ĉ_b（試行 {trial}）", okdec)
        ext1 = Ext(n, 1)
        Om1 = Omega_forms(ext1, R, 1 / (2 * math.pi))
        eul = pf_top(Om1, n, ext1)
        dens = density_via_getzler(n, cl, par, Fop, R)
        check(f"n={n}: 偶奇の次数付け：局所指数密度 = Pf(Ω/2π)（Gauss–Bonnet–Chern、試行 {trial}）", abs(dens - eul) < 1e-9, f"{dens.real:.6f} vs {eul.real:.6f}")
        if n == 4:
            Lf = L_form(ext1, Om1, 1j)  # X = (i/2π)Ω で det^{1/2}(X/tanh X)
            densL = density_via_getzler(n, cl, G, Fop, R)
            check(f"n=4: Γ による次数付け：局所指数密度 = [L]_4（符号数定理、試行 {trial}）", abs(densL - Lf[2 ** n - 1][0, 0]) < 1e-9, f"{densL.real:.6f} vs {Lf[2**n-1][0,0].real:.6f}")
            # p1 との比較 L_4 = p1/3
            # p1 = -(1/8π^2) tr Ω^2
            trO2 = matfun_tr(ext1, Omega_forms(ext1, R), [0, 0, 1])[2 ** n - 1][0, 0]
            p1 = -trO2 / (8 * math.pi ** 2)
            check(f"n=4: [L]_4 = p_1/3（試行 {trial}）", abs(Lf[2 ** n - 1][0, 0] - p1 / 3) < 1e-9)

# Dirac 作用素（E=S⊗W）：2 次元で i/2π F、4 次元で -rk p1/24 + ch_2
for m in (1, 2):
    n = 2 * m; c = spinor_rep(m); d = 2 ** m; r = 2
    cl = [np.kron(ca, np.eye(r)) for ca in c]
    G = (1j) ** m * prod(c, d)
    grading = np.kron(G, np.eye(r))
    R = random_curv(n, pair=True)
    FW = [[None] * n for _ in range(n)]
    for k in range(n):
        for l in range(k, n):
            if k == l: FW[k][l] = np.zeros((r, r), dtype=complex); continue
            Hm = rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r)); Hm = (Hm - Hm.conj().T) / 2  # u(r) 値
            FW[k][l] = Hm; FW[l][k] = -Hm
    Fop = [[np.kron(np.eye(d), FW[k][l]) for l in range(n)] for k in range(n)]
    dens = density_via_getzler(n, cl, grading, Fop, R)
    ext1 = Ext(n, r)
    Fform = ext1.zero()
    for k in range(n):
        for l in range(n):
            if k != l:
                I, s = e_form(n, [k, l]); Fform[I] += 0.5 * s * FW[k][l]
    chW = ext1.exp((1j / (2 * math.pi)) * Fform)
    extS = Ext(n, 1)
    Ah = Ahat_form(extS, Omega_forms(extS, R), 1j / (2 * math.pi))
    chW_tr = np.array([np.trace(chW[I]) for I in range(2 ** n)])
    AhS = Ah[:, 0, 0]
    top = sum(extS.sg[I, J] * AhS[I] * chW_tr[J] for I in range(2 ** n) for J in range(2 ** n) if I & J == 0 and (I | J) == 2 ** n - 1)
    check(f"n={n}: E=S⊗W：局所指数密度 = [Ahat ch(W)]_n", abs(dens - top) < 1e-9, f"{dens:.6f} vs {top:.6f}")
    if n == 2:
        val = (1j / (2 * math.pi)) * np.trace(FW[0][1])
        check("n=2: 局所指数密度 = (i/2π) tr F^W(e_1,e_2)（Ahat=1）", abs(dens - val) < 1e-9)
    if n == 4:
        trO2 = matfun_tr(extS, Omega_forms(extS, R), [0, 0, 1])[2 ** n - 1][0, 0]
        p1 = -trO2 / (8 * math.pi ** 2)
        ch2 = chW_tr[2 ** n - 1]
        check("n=4: [Ahat ch(W)]_4 = -rk(W) p_1/24 + ch_2(W)", abs(top - (-r * p1 / 24 + ch2)) < 1e-9)

# ---------------------------------------------------------------
# 5. Ahat の展開（n=8）と p_1, p_2
# ---------------------------------------------------------------
print("== 5. Ahat の展開 ==")
n = 8; ext8 = Ext(n, 1)
R = random_curv(n)
Om8 = Omega_forms(ext8, R)
Ah = Ahat_form(ext8, Om8, 1j / (2 * math.pi))[:, 0, 0]
Ahm = Ahat_form(ext8, Om8, -1j / (2 * math.pi))[:, 0, 0]
check("n=8: X ↦ −X で det^{1/2}((X/2)/sinh(X/2)) は不変（偶関数）", close(Ah, Ahm))
# det(I + Ω/2π) = exp(tr log(I+Ω/2π))
co_log1p = [Fraction(0)] + [Fraction((-1) ** (k + 1), k) for k in range(1, 9)]
OmP = [[Om8[i][j] / (2 * math.pi) for j in range(n)] for i in range(n)]
pt = ext8.exp(matfun_tr(ext8, OmP, co_log1p))[:, 0, 0]
p1 = np.array([pt[I] if popcount(I) == 4 else 0 for I in range(2 ** n)])
p2 = np.array([pt[I] if popcount(I) == 8 else 0 for I in range(2 ** n)])
def w8(a, b):
    out = np.zeros(2 ** n, dtype=complex)
    for I in range(2 ** n):
        if a[I] == 0: continue
        for J in range(2 ** n):
            if b[J] != 0 and I & J == 0:
                out[I | J] += ext8.sg[I, J] * a[I] * b[J]
    return out
p1sq = w8(p1, p1)
A4 = np.array([Ah[I] if popcount(I) == 4 else 0 for I in range(2 ** n)])
A8 = Ah[2 ** n - 1]
check("n=8: [Ahat]_4 = −p_1/24", close(A4, -p1 / 24))
check("n=8: [Ahat]_8 = (7p_1^2 − 4p_2)/5760", abs(A8 - (7 * p1sq[2 ** n - 1] - 4 * p2[2 ** n - 1]) / 5760) < 1e-12)
co = series_coeffs("s/sinh", 6)
check("s/sinh s = 1 − s^2/6 + 7s^4/360 − …（(x/2)/sinh(x/2) = 1 − x^2/24 + 7x^4/5760）", co[2] == Fraction(-1, 6) and co[4] == Fraction(7, 360) and co[2] / 4 == Fraction(-1, 24) and co[4] / 16 == Fraction(7, 5760))
co = series_coeffs("s coth", 6)
check("s coth s = 1 + s^2/3 − s^4/45 + …", co[2] == Fraction(1, 3) and co[4] == Fraction(-1, 45))
co = series_coeffs("log s/sinh", 6)
check("log(s/sinh s) = −s^2/6 + s^4/180 − …", co[2] == Fraction(-1, 6) and co[4] == Fraction(1, 180))

# ---------------------------------------------------------------
# 6. Mehler の公式（形式版）：漸化式の解と閉じた式の一致（n=4、W=C^2）
# ---------------------------------------------------------------
print("== 6. Mehler の公式（形式版） ==")
n = 4; Nw = 2; ext = Ext(n, Nw)
R = random_curv(n, pair=True)
Om = Omega_forms(ext, R)   # Om[k][j] = Ω_kj ∈ Λ^2
Fform = ext.zero()
for k in range(n):
    for l in range(k + 1, n):
        Hm = rng.normal(size=(Nw, Nw)) + 1j * rng.normal(size=(Nw, Nw))
        I, s = e_form(n, [k, l]); Fform[I] += s * Hm
# 多項式：dict（多重指数 -> Λ⊗M の元）
def padd(P, Q, cq=1.0):
    out = {k: v.copy() for k, v in P.items()}
    for k, v in Q.items():
        out[k] = out.get(k, ext.zero()) + cq * v
    return out
def pmul_left(a, P):
    return {k: ext.mul(a, v) for k, v in P.items()}
def pdiff(P, i):
    out = {}
    for k, v in P.items():
        if k[i] > 0:
            kk = list(k); kk[i] -= 1; kk = tuple(kk)
            out[kk] = out.get(kk, ext.zero()) + k[i] * v
    return out
def pxmul(P, j):
    out = {}
    for k, v in P.items():
        kk = list(k); kk[j] += 1; kk = tuple(kk)
        out[kk] = out.get(kk, ext.zero()) + v
    return out
def A_apply(P, k):
    # A_k P = ¼ Σ_j Ω_kj x^j P
    out = {}
    for j in range(n):
        out = padd(out, pmul_left(Om[k][j], pxmul(P, j)), 0.25)
    return out
def Kop(P):
    out = {}
    for k in range(n):
        Q = padd(pdiff(P, k), A_apply(P, k))
        Q2 = padd(pdiff(Q, k), A_apply(Q, k))
        out = padd(out, Q2, -1.0)
    return padd(out, pmul_left(Fform, P))
def Rinv(P, j):
    return {k: v / (sum(k) + j) for k, v in P.items()}
mu = [{(0,) * n: ext.one()}]
for j in range(1, 5):
    mu.append(Rinv({k: -v for k, v in Kop(mu[-1]).items()}, j))
def pnorm(P):
    return max([np.max(np.abs(v)) for v in P.values()] + [0])
check("μ_3 = μ_4 = 0（次数 2j > n の記号は消える）", pnorm(mu[3]) < 1e-12 and pnorm(mu[4]) < 1e-12)
# Getzler 次数：μ_j の x^α の係数は Λ^{2j+|α|}
ok = True
for j in range(3):
    for k, v in mu[j].items():
        for I in range(2 ** n):
            if np.any(np.abs(v[I]) > 1e-12) and popcount(I) != 2 * j + sum(k):
                ok = False
check("μ_j の x^α の係数は Λ^{2j+|α|}（斉次性）", ok)
# 閉じた式：det^{1/2}(s/sinh s)・exp(-(1/4u)<x,(s coth s −1)x>)・exp(-uF)、s = uΩ/2
# u の多項式として係数を比べる。u を記号として扱うため、u^p の係数を別々に持つ。
def mat_mul(P, Q):
    return [[sum((ext.mul(P[i][k], Q[k][j]) for k in range(n)), ext.zero()) for j in range(n)] for i in range(n)]
Om2 = mat_mul(Om, Om); Om4 = mat_mul(Om2, Om2)
# det^{1/2}: ½ tr log(s/sinh s) = ½ Σ co_k tr s^k,  s^2 = u^2 Ω^2/4, s^4 = u^4 Ω^4/16
col = series_coeffs("log s/sinh", 4)
trO2 = sum(Om2[i][i] for i in range(n)); trO4 = sum(Om4[i][i] for i in range(n))
# u^2 と u^4 の係数
half_tr = {2: 0.5 * float(col[2]) * trO2 / 4, 4: 0.5 * float(col[4]) * trO4 / 16}
# exp(Σ u^p a_p)（a_p は可換、冪零）を u の多項式で
def upoly_exp(terms, maxdeg=8):
    res = {0: ext.one()}; cur = {0: ext.one()}
    for k in range(1, maxdeg + 1):
        new = {}
        for p, a in cur.items():
            for q, b in terms.items():
                new[p + q] = new.get(p + q, ext.zero()) + ext.mul(a, b) / k
        cur = new
        for p, a in cur.items():
            res[p] = res.get(p, ext.zero()) + a
    return res
detpart = upoly_exp(half_tr)
# 指数部：-(1/4u) <x,(s coth s −1)x>, s coth s − 1 = (1/3)s^2 − (1/45)s^4 + …
coc = series_coeffs("s coth", 4)
def quad_poly(Mat):
    P = {}
    for i in range(n):
        for j in range(n):
            if np.any(Mat[i][j]):
                k = [0] * n; k[i] += 1; k[j] += 1; k = tuple(k)
                P[k] = P.get(k, ext.zero()) + Mat[i][j]
    return P
# u^1 の係数：-(1/4)(1/3)(1/4) <x,Ω^2 x>，u^3 の係数：-(1/4)(−1/45)(1/16)<x,Ω^4 x>
Q1 = quad_poly(Om2); Q3 = quad_poly(Om4)
# 多項式（x）係数つきの u 多項式：dict p -> poly
def ppmul(P, Q):
    out = {}
    for k1, v1 in P.items():
        for k2, v2 in Q.items():
            kk = tuple(a + b for a, b in zip(k1, k2))
            out[kk] = out.get(kk, ext.zero()) + ext.mul(v1, v2)
    return out
expo = {1: {k: -0.25 * float(coc[2]) * 0.25 * v for k, v in Q1.items()},
        3: {k: -0.25 * float(coc[4]) * (1 / 16) * v for k, v in Q3.items()}}
# exp of expo（x 多項式の u 多項式）
def up_exp(terms, maxdeg=6):
    res = {0: {(0,) * n: ext.one()}}; cur = {0: {(0,) * n: ext.one()}}
    for k in range(1, maxdeg + 1):
        new = {}
        for p, a in cur.items():
            for q, b in terms.items():
                prodp = ppmul(a, b)
                new[p + q] = padd(new.get(p + q, {}), {kk: vv / k for kk, vv in prodp.items()})
        cur = new
        for p, a in cur.items():
            res[p] = padd(res.get(p, {}), a)
    return res
gauss = up_exp(expo)
Fpows = {0: ext.one()}
cur = ext.one()
for k in range(1, 5):
    cur = ext.mul(cur, -Fform) / k
    Fpows[k] = cur
total = {}
for p, a in detpart.items():
    for q, Pq in gauss.items():
        for r_, f in Fpows.items():
            term = {kk: ext.mul(ext.mul(a, vv), f) for kk, vv in Pq.items()}
            total[p + q + r_] = padd(total.get(p + q + r_, {}), term)
ok = True; worst = 0
for j in range(0, 7):
    T = total.get(j, {})
    Mj = mu[j] if j < len(mu) else {}
    keys = set(T) | set(Mj)
    for k in keys:
        dlt = np.max(np.abs(T.get(k, ext.zero()) - Mj.get(k, ext.zero())))
        worst = max(worst, dlt)
check("Mehler：閉じた式の u^j 係数 = 漸化式の解 μ_j（j=0..6、x の全係数）", worst < 1e-10, f"最大誤差 {worst:.1e}")
# 原点での値：μ_j(0) = [det^{1/2}(…)e^{-uF}] の u^j 係数
ok = True
for j in range(3):
    v0 = mu[j].get((0,) * n, ext.zero())
    w0 = sum((ext.mul(detpart.get(p, ext.zero()), Fpows.get(j - p, ext.zero())) for p in range(j + 1)), ext.zero())
    ok &= close(v0, w0)
check("μ_j(0) = det^{1/2}((uΩ/2)/sinh(uΩ/2)) e^{-uF} の u^j 係数", ok)

# 2 次元の虚数の Ω での比較（Landau 準位）：(1/4πu)(uB/2)/sinh(uB/2) が B 担当の式と同じ形
Bp = 1.3; u = 0.7
mehler_diag = 1 / (4 * math.pi * u) * (u * Bp / 2) / math.sinh(u * Bp / 2)
B_field = Bp / 2
landau = B_field / (4 * math.pi * math.sinh(B_field * u))
check("2 次元・Ω=iB'J：Mehler の対角値 = Landau の (B/4π)/sinh(Bt)（B=B'/2）", abs(mehler_diag - landau) < 1e-14)

# ---------------------------------------------------------------
# 7. 古典的な Mehler の公式（1 次元調和振動子）の数値確認
# ---------------------------------------------------------------
print("== 7. 1 次元調和振動子の熱核 ==")
w = 1.0; t = 0.3; L = 10.0; Np = 1601
xs = np.linspace(-L, L, Np); h = xs[1] - xs[0]
Hm = (np.diag(np.full(Np, 2.0)) - np.diag(np.ones(Np - 1), 1) - np.diag(np.ones(Np - 1), -1)) / h ** 2 + np.diag(w ** 2 * xs ** 2)
ev, V = np.linalg.eigh(Hm)
Kt = (V * np.exp(-t * ev)) @ V.T / h
def mehler(x, y, w, t):
    s2 = math.sinh(2 * w * t); c2 = math.cosh(2 * w * t)
    return math.sqrt(w / (2 * math.pi * s2)) * math.exp(-w * ((x * x + y * y) * c2 - 2 * x * y) / (2 * s2))
worst = 0
for (x, y) in [(0, 0), (0.5, 0), (0.5, -0.3), (1.2, 0.9), (-1.0, 0.4)]:
    i = int(round((x + L) / h)); j = int(round((y + L) / h))
    worst = max(worst, abs(Kt[i, j] - mehler(xs[i], xs[j], w, t)))
check("差分近似の熱核と Mehler 核の一致（w=1, t=0.3、5 点）", worst < 2e-4, f"最大誤差 {worst:.1e}")
tr_num = np.sum(np.exp(-t * ev[:200]))
check("Tr e^{-tH} = 1/(2 sinh(wt))", abs(tr_num - 1 / (2 * math.sinh(w * t))) < 1e-3, f"{tr_num:.6f} vs {1/(2*math.sinh(w*t)):.6f}")
# 熱方程式を中心差分で確認
x, y, dt, dx = 0.4, -0.2, 1e-5, 1e-4
lhs = (mehler(x, y, w, t + dt) - mehler(x, y, w, t - dt)) / (2 * dt)
rhs = (mehler(x + dx, y, w, t) - 2 * mehler(x, y, w, t) + mehler(x - dx, y, w, t)) / dx ** 2 - w ** 2 * x ** 2 * mehler(x, y, w, t)
check("Mehler 核は ∂_t k = ∂_x^2 k − w^2 x^2 k をみたす", abs(lhs - rhs) < 1e-5, f"差 {abs(lhs-rhs):.1e}")
# y=0 での形：q_t(x) sqrt(2wt/sinh 2wt) exp(-(x^2/4t)(2wt coth 2wt − 1))
x = 0.8
form = (4 * math.pi * t) ** -0.5 * math.exp(-x * x / (4 * t)) * math.sqrt(2 * w * t / math.sinh(2 * w * t)) * math.exp(-(x * x / (4 * t)) * (2 * w * t / math.tanh(2 * w * t) - 1))
check("y=0 で k_t(x,0) = q_t(x)·(2wt/sinh 2wt)^{1/2}·exp(−(x²/4t)(2wt coth 2wt −1))", abs(form - mehler(x, 0, w, t)) < 1e-14)

# ---------------------------------------------------------------
# 8. 放射状ゲージの接続形式
# ---------------------------------------------------------------
print("== 8. 放射状ゲージ ==")
n = 3; r = 2
Cs = [[(rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r))) for _ in range(4)] for _ in range(n)]
for k in range(n):
    for q in range(4):
        Cs[k][q] = (Cs[k][q] - Cs[k][q].conj().T) / 2
base = np.array([0.3, -0.2, 0.5])
def Aform(x):
    """A_k(x)：x の 2 次までの多項式（u(2) 値）。原点は base の位置にずらす"""
    z = x + base
    return [Cs[k][0] + z[0] * Cs[k][1] + z[1] * z[2] * Cs[k][2] + z[(k + 1) % 3] ** 2 * Cs[k][3] for k in range(n)]
def transport(x, steps=400):
    P = np.eye(r, dtype=complex); hs = 1.0 / steps
    def f(s, P):
        A = Aform(s * x)
        return -sum(A[k] * x[k] for k in range(n)) @ P
    s = 0.0
    for _ in range(steps):
        k1 = f(s, P); k2 = f(s + hs / 2, P + hs / 2 * k1); k3 = f(s + hs / 2, P + hs / 2 * k2); k4 = f(s + hs, P + hs * k3)
        P = P + hs / 6 * (k1 + 2 * k2 + 2 * k3 + k4); s += hs
    return P
def omega_radial(x, eps=1e-5):
    g = transport(x); gi = np.linalg.inv(g); A = Aform(x)
    out = []
    for k in range(n):
        e = np.zeros(n); e[k] = eps
        dg = (transport(x + e) - transport(x - e)) / (2 * eps)
        out.append(gi @ dg + gi @ A[k] @ g)
    return out
def Fcurv(x, eps=1e-5):
    A = Aform(x); F = [[None] * n for _ in range(n)]
    for j in range(n):
        for k in range(n):
            ej = np.zeros(n); ej[j] = eps; ek = np.zeros(n); ek[k] = eps
            dAk = (Aform(x + ej)[k] - Aform(x - ej)[k]) / (2 * eps)
            dAj = (Aform(x + ek)[j] - Aform(x - ek)[j]) / (2 * eps)
            F[j][k] = dAk - dAj + A[j] @ A[k] - A[k] @ A[j]
    return F
x = np.array([0.21, -0.13, 0.17])
om = omega_radial(x)
check("x^k ω_k(x) = 0（放射状ゲージ）", np.max(np.abs(sum(x[k] * om[k] for k in range(n)))) < 1e-7)
# ω_k(x) = ∫_0^1 s x^j F'_jk(sx) ds、F' = g^{-1} F g
Ssteps = 40; acc = [np.zeros((r, r), dtype=complex) for _ in range(n)]
nodes, weights = np.polynomial.legendre.leggauss(Ssteps)
for nd, wt in zip(nodes, weights):
    s = 0.5 * (nd + 1); ws = 0.5 * wt
    g = transport(s * x); gi = np.linalg.inv(g); F = Fcurv(s * x)
    for k in range(n):
        acc[k] += ws * s * sum(x[j] * (gi @ F[j][k] @ g) for j in range(n))
check("ω_k(x) = ∫_0^1 s x^j F_jk(sx) ds（放射状の枠での曲率）", max(np.max(np.abs(acc[k] - om[k])) for k in range(n)) < 1e-6)
# 1 次の項：ω_k(x) = −½ F_kj(0) x^j + O(|x|^2)
F0 = Fcurv(np.zeros(n))
errs = []
for scale in (0.1, 0.05, 0.025):
    xx = scale * np.array([0.6, -0.5, 0.62])
    omx = omega_radial(xx)
    errs.append(max(np.max(np.abs(omx[k] + 0.5 * sum(F0[k][j] * xx[j] for j in range(n)))) for k in range(n)))
check("ω_k(x) + ½F_kj(0)x^j = O(|x|^2)（誤差の比 ≈ 4）", 3.5 < errs[0] / errs[1] < 4.5 and 3.5 < errs[1] / errs[2] < 4.5, " / ".join(f"{e:.2e}" for e in errs))

# ---------------------------------------------------------------
# 9. 曲率の対称性・σ_1(ω_k)・スケーリング
# ---------------------------------------------------------------
print("== 9. その他 ==")
n = 4
B4 = rng.normal(size=(n,) * 4)
B4 = B4 - B4.transpose(0, 1, 3, 2)   # B(X,Y,Z,W) は X,Y で反対称（ここでは添字 0,1 を X,Y、2,3 を Z,W）
B4 = B4 - B4.transpose(1, 0, 2, 3)   # Z,W で反対称
B4 /= 4
def S(T):  # S(X,Y,Z,W) = B(X,Y,Z,W)+B(Y,Z,X,W)+B(Z,X,Y,W)
    return T + T.transpose(2, 0, 1, 3) + T.transpose(1, 2, 0, 3)
ST = S(B4)
comb = ST - ST.transpose(1, 2, 3, 0) - ST.transpose(2, 3, 0, 1) + ST.transpose(3, 0, 1, 2)
check("S(X,Y,Z,W)−S(Y,Z,W,X)−S(Z,W,X,Y)+S(W,X,Y,Z) = 2B(X,Y,Z,W) − 2B(Z,W,X,Y)（恒等式）", close(comb, 2 * B4 - 2 * B4.transpose(2, 3, 0, 1)))
# 単位球面の曲率テンソル R_ijkl = δ_ik δ_jl − δ_il δ_jk の規約：Ω^1_2 = e^1∧e^2（K=1）
Rs = np.zeros((n,) * 4)
for i in range(n):
    for j in range(n):
        for k in range(n):
            for l in range(n):
                Rs[i, j, k, l] = (i == k) * (j == l) - (i == l) * (j == k)
check("単位球面：R_1212 = 1（Ω^1_2(e_1,e_2) = 1、K=+1）", Rs[0, 1, 0, 1] == 1)
# σ_1(ω_k) = (1/8) Σ R_bajk x^j e^a e^b = ¼ Σ_j Ω_kj x^j（対の対称性を使う）
R = random_curv(n, pair=True)
ext1 = Ext(n, 1)
Om = Omega_forms(ext1, R)
xv = rng.normal(size=n)
ok = True
for k in range(n):
    lhs = ext1.zero()
    for a in range(n):
        for b in range(n):
            if a != b:
                I, s = e_form(n, [a, b])
                lhs[I] += 0.125 * s * sum(R[b, a, j, k] * xv[j] for j in range(n))
    rhs = 0.25 * sum(xv[j] * Om[k][j] for j in range(n))
    ok &= close(lhs, rhs)
check("(1/8)Σ_{a,b,j} R_bajk x^j e^a∧e^b = ¼Σ_j Ω_kj x^j", ok)
# スケーリング：(4π)^{-m}(−2i)^m = (−i/2π)^m
check("(4π)^{-m}(−2i)^m = (−i/2π)^m（m=1..4）", all(abs((4 * math.pi) ** -m * (-2j) ** m - (-1j / (2 * math.pi)) ** m) < 1e-15 for m in range(1, 5)))

print(f"\n合計：{NPASS} 項目 OK、{NFAIL} 項目 NG")
