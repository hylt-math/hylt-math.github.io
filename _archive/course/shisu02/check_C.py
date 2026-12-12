"""担当 C（§5〜§6）の検算。fractions と numpy のみ使用。"""
import itertools
import math
from fractions import Fraction as Fr
import numpy as np

rng = np.random.default_rng(0)
ok = []

def check(name, cond):
    assert cond, name
    ok.append(name)

# ---------- 1. 外積代数: ext, iota, Koszul ----------
def subsets(r):
    return [tuple(c) for k in range(r + 1) for c in itertools.combinations(range(r), k)]

def ext_matrix(s):
    r = len(s); B = subsets(r); idx = {I: n for n, I in enumerate(B)}
    M = np.zeros((len(B), len(B)), dtype=complex)
    for I in B:
        for j in range(r):
            if j in I: continue
            J = tuple(sorted(I + (j,)))
            sign = (-1) ** sum(1 for i in I if i < j)   # e_j ^ e_I
            M[idx[J], idx[I]] += sign * s[j]
    return M, B

def parity_op(B):
    return np.diag([(-1) ** len(I) for I in B]).astype(complex)

for r in range(1, 5):
    s = rng.normal(size=r) + 1j * rng.normal(size=r)
    E, B = ext_matrix(s); I_ = E.conj().T
    n2 = np.vdot(s, s).real
    check(f"ext iota + iota ext = |s|^2 (r={r})", np.allclose(E @ I_ + I_ @ E, n2 * np.eye(len(B))))
    D = E + I_
    check(f"(ext+iota)^2 = |s|^2 (r={r})", np.allclose(D @ D, n2 * np.eye(len(B))))
    c = 0.37
    Dc = E + c * I_
    check(f"(ext + c iota)^2 = c|s|^2 (r={r})", np.allclose(Dc @ Dc, c * n2 * np.eye(len(B))))
    # 階数の交代和 = (1-1)^r
    check(f"sum (-1)^k C(r,k) = 0 (r={r})", sum((-1) ** len(I) for I in B) == 0)

# ---------- 2. 三つ組の積（次数つきテンソル積） ----------
def Dof(sig):
    m1, m0 = sig.shape
    Z = np.zeros
    return np.block([[Z((m0, m0)), sig.conj().T], [sig, Z((m1, m1))]])

def eps(m0, m1):
    return np.diag([1] * m0 + [-1] * m1).astype(complex)

for (a0, a1, b0, b1) in [(2, 2, 1, 1), (3, 3, 2, 2), (2, 3, 1, 2)]:
    sig = rng.normal(size=(a1, a0)) + 1j * rng.normal(size=(a1, a0))
    tau = rng.normal(size=(b1, b0)) + 1j * rng.normal(size=(b1, b0))
    Ds, Dt = Dof(sig), Dof(tau)
    Dp = np.kron(Ds, np.eye(b0 + b1)) + np.kron(eps(a0, a1), Dt)
    lhs = Dp @ Dp
    rhs = np.kron(Ds @ Ds, np.eye(b0 + b1)) + np.kron(np.eye(a0 + a1), Dt @ Dt)
    check(f"D_prod^2 = D^2 x 1 + 1 x D'^2 {a0,a1,b0,b1}", np.allclose(lhs, rhs))
    # 偶部分→奇部分の成分が定義 C:def:prodtriple の mu と一致
    # 基底順: E0xF0, E0xF1, E1xF0, E1xF1 (kron の順)
    na, nb = a0 + a1, b0 + b1
    idx = lambda i, j: [p * nb + q for p in (range(a0) if i == 0 else range(a0, na))
                        for q in (range(b0) if j == 0 else range(b0, nb))]
    even = idx(0, 0) + idx(1, 1); odd = idx(1, 0) + idx(0, 1)
    mu = Dp[np.ix_(odd, even)]
    mu_def = np.block([[np.kron(sig, np.eye(b0)), -np.kron(np.eye(a1), tau.conj().T)],
                       [np.kron(np.eye(a0), tau), np.kron(sig.conj().T, np.eye(b1))]])
    check(f"mu matches definition {a0,a1,b0,b1}", np.allclose(mu, mu_def))
    if a0 == a1:
        # sigma 可逆なら tau が 0 でも mu は可逆
        Dp0 = np.kron(Ds, np.eye(nb)) + np.kron(eps(a0, a1), Dof(np.zeros((b1, b0))))
        mu0 = Dp0[np.ix_(odd, even)]
        if b0 == b1:
            check(f"mu invertible when sigma invertible {a0,a1,b0,b1}", abs(np.linalg.det(mu0)) > 1e-8)

# 結合性: D_{(tt')t''} = D_{t(t't'')} （kron の結合性）
s1, s2, s3 = [rng.normal(size=(2, 2)) for _ in range(3)]
D1, D2, D3 = Dof(s1), Dof(s2), Dof(s3)
e = eps(2, 2); I4 = np.eye(4)
D12 = np.kron(D1, I4) + np.kron(e, D2); e12 = np.kron(e, e)
left = np.kron(D12, I4) + np.kron(e12, D3)
D23 = np.kron(D2, I4) + np.kron(e, D3)
right = np.kron(D1, np.eye(16)) + np.kron(e, D23)
check("associativity of graded product", np.allclose(left, right))

# ---------- 3. Koszul の乗法性 Phi(D_s x 1 + eps x D_s') = D_(s,s') Phi ----------
for (a, b) in [(1, 1), (2, 1), (2, 2), (1, 3)]:
    s = rng.normal(size=a) + 1j * rng.normal(size=a)
    t = rng.normal(size=b) + 1j * rng.normal(size=b)
    Ea, Ba = ext_matrix(s); Eb, Bb = ext_matrix(t); Eab, Bab = ext_matrix(np.concatenate([s, t]))
    idx = {I: n for n, I in enumerate(Bab)}
    Phi = np.zeros((len(Bab), len(Ba) * len(Bb)), dtype=complex)
    for p, I in enumerate(Ba):
        for q, J in enumerate(Bb):
            K = I + tuple(a + j for j in J)       # e_I ^ f_J, 既に昇順
            Phi[idx[K], p * len(Bb) + q] = 1
    Dl = np.kron(Ea + Ea.conj().T, np.eye(len(Bb))) + np.kron(parity_op(Ba), Eb + Eb.conj().T)
    Dr = Eab + Eab.conj().T
    check(f"Koszul multiplicativity a={a},b={b}", np.allclose(Phi @ Dl, Dr @ Phi))
    check(f"Phi unitary a={a},b={b}", np.allclose(Phi.conj().T @ Phi, np.eye(len(Bab))))

# ---------- 4. 切断された多項式環での計算 ----------
class Trunc:
    """Z[x]/(x^N) の元（係数は Fraction）"""
    def __init__(self, c, N):
        self.N = N; self.c = [Fr(v) for v in (list(c) + [0] * N)[:N]]
    def __add__(self, o): return Trunc([a + b for a, b in zip(self.c, o.c)], self.N)
    def __sub__(self, o): return Trunc([a - b for a, b in zip(self.c, o.c)], self.N)
    def __mul__(self, o):
        r = [Fr(0)] * self.N
        for i, a in enumerate(self.c):
            for j, b in enumerate(o.c):
                if i + j < self.N: r[i + j] += a * b
        return Trunc(r, self.N)
    def __pow__(self, k):
        if k < 0: return self.inv() ** (-k)
        r = Trunc([1], self.N)
        for _ in range(k): r = r * self
        return r
    def inv(self):
        a0 = self.c[0]; assert a0 != 0
        r = [Fr(0)] * self.N; r[0] = 1 / a0
        for n in range(1, self.N):
            r[n] = -sum(self.c[k] * r[n - k] for k in range(1, n + 1)) / a0
        return Trunc(r, self.N)
    def __eq__(self, o): return self.c == o.c

for n in range(1, 6):
    N = n + 1
    x = Trunc([0, 1], N); one = Trunc([1], N); H = one + x
    L = H.inv()
    check(f"CP^{n}: L = sum (-x)^i", L == Trunc([(-1) ** i for i in range(N)], N))
    check(f"CP^{n}: (1-H)^(n+1) = 0", (one - H) ** (n + 1) == Trunc([0], N))
    # (1-H)^i は 1,H,...,H^n と単模な変換
    M = np.array([[((-1) ** m) * math.comb(i, m) if m <= i else 0 for m in range(N)] for i in range(N)])
    check(f"CP^{n}: basis change det = +-1", round(abs(np.linalg.det(M))) == 1)

N = 3; x = Trunc([0, 1], N); one = Trunc([1], N); H = one + x; L = H.inv()
check("C_CPn (a): L = 1 - x + x^2", L == Trunc([1, -1, 1], N))
for k in range(-6, 7):
    check(f"C_CPn (b): L^{k}", L ** k == Trunc([1, -k, Fr(k * (k + 1), 2)], N))
check("C_CPn (c): (1-H)^2 = x^2", (one - H) ** 2 == Trunc([0, 0, 1], N))
# C_lambda (c)
lam_E = (one - H) * (one - H ** 2)
lam_Edual = (one - L) * (one - L ** 2)
check("C_lambda (c): lambda_-1(H+H^2) = 2x^2", lam_E == Trunc([0, 0, 2], N))
check("C_lambda (c): lambda_-1(L+L^2) = 2x^2", lam_Edual == Trunc([0, 0, 2], N))
check("C_lambda (c): det^-1 = 1-3x+6x^2", (H ** 3).inv() == Trunc([1, -3, 6], N))
check("C_lambda (b) on CP^2", lam_Edual == (H ** 3).inv() * lam_E)
# CP^1: j_!(beta) = 1 - H = L - 1
N = 2; x = Trunc([0, 1], N); one = Trunc([1], N); H = one + x
check("CP^1: L - 1 = 1 - H", H.inv() - one == one - H)

# C_lambda (a): e_k(1/m) = e_{r-k}(m)/prod m  （有理数の乱数で）
def esym(vals, k):
    return sum((np.prod([Fr(v) for v in c]) if c else Fr(1)) for c in itertools.combinations(vals, k))
for r in range(1, 6):
    m = [Fr(int(v), int(w)) for v, w in zip(rng.integers(1, 9, r), rng.integers(1, 9, r))]
    P = np.prod(m) if m else Fr(1)
    for k in range(r + 1):
        check(f"e_k(1/m) = e_(r-k)(m)/prod (r={r},k={k})", esym([1 / v for v in m], k) == esym(m, r - k) / P)

# ---------- 5. K(F), F = P(L + 1) over CP^1 : Z[u,y]/(u^2, y^2+uy) ----------
# 多項式を dict{(i,j):coef} で、u^2=0 と y^2 = -u y で簡約
def red(p):
    changed = True
    while changed:
        changed = False; q = {}
        for (i, j), c in p.items():
            if c == 0: continue
            if i >= 2: changed = True; continue
            if j >= 2:
                changed = True
                key = (i + 1, j - 1); q[key] = q.get(key, 0) - c
                continue
            q[(i, j)] = q.get((i, j), 0) + c
        p = {k: v for k, v in q.items() if v != 0}
    return p
def mul(p, q):
    r = {}
    for (a, b), c in p.items():
        for (d, e2), f in q.items():
            r[(a + d, b + e2)] = r.get((a + d, b + e2), 0) + c * f
    return red(r)
def add(p, q, s=1):
    r = dict(p)
    for k, v in q.items(): r[k] = r.get(k, 0) + s * v
    return red(r)
one = {(0, 0): 1}; u = {(1, 0): 1}; y = {(0, 1): 1}
ell = add(one, u); Hh = add(one, y)
rel = mul(add(one, Hh, -1), add(one, mul(ell, Hh), -1))
check("C_projL: (1-H)(1-lH) = 0 in Z[u,y]/(u^2,y^2+uy)", rel == {})
check("C_projL: y^3 = 0", mul(mul(y, y), y) == {})
# 制限: P(L) で y -> -u, P(1) で y -> 0。関係式 y^2+uy が保たれる
for yv in [{(1, 0): -1}, {}]:
    val = add(mul(yv, yv), mul(u, yv))
    check(f"C_projL (c): restriction respects relation {yv}", red(val) == {})
# C_thom (c): h_!(lambda_L) = 1 - l H ; restrictions
hl = add(one, mul(ell, Hh), -1)
def subs_y(p, yv):
    r = {}
    for (i, j), c in p.items():
        term = {(i, 0): c}
        for _ in range(j): term = mul(term, yv)
        r = add(r, term)
    return red(r)
check("C_thom (c): restriction to P(L) is 0", subs_y(hl, {(1, 0): -1}) == {})
check("C_thom (c): restriction to P(1) is 1 - l", subs_y(hl, {}) == red({(1, 0): -1}))
# Thom 例: i^*(pi^* l . lambda_L) = l(1-l) = 1-l
check("ex thomL: l(1-l) = 1-l", mul(ell, add(one, ell, -1)) == add(one, ell, -1))

# ---------- 6. 射影束の関係式（分裂した場合） ----------
# E = M_1 + ... + M_r: sum (-1)^i e_i(m) H^i = prod (1 - m_i H)、H = m_j^{-1} で 0
for r in range(1, 5):
    m = [Fr(int(v)) + Fr(1, 3) for v in rng.integers(1, 7, r)]
    for j in range(r):
        Hv = 1 / m[j]
        val = sum((-1) ** i * esym(m, i) * Hv ** i for i in range(r + 1))
        check(f"projbundle relation vanishes at H=1/m_j (r={r},j={j})", val == 0)

# ---------- 7. 階数の計算 ----------
r = {0: 1, 1: 0}   # K^*(pt)
rr = dict(r)
for n in range(1, 9):
    rr = {0: rr[0] + rr[1], 1: rr[1] + rr[0]}
    check(f"T^{n} ranks = 2^(n-1)", rr[0] == rr[1] == 2 ** (n - 1))
def ranksXS(rX, m):
    return {j: rX[j] + rX[(j - m) % 2] for j in (0, 1)}
S1 = ranksXS(r, 1)
check("S^1 x S^3", ranksXS(S1, 3) == {0: 2, 1: 2})
T2 = ranksXS(S1, 1)
check("T^2 x S^2", ranksXS(T2, 2) == {0: 4, 1: 4})
S3 = ranksXS(r, 3)
check("S^3 x S^5", ranksXS(S3, 5) == {0: 2, 1: 2})
# 球面: Kt(S^n) = Z (n even), 0 (n odd) と例 C:ex:disc
for n in range(1, 9):
    Ks = ranksXS(r, n - 1) if n - 1 >= 1 else {0: 2, 1: 0}
    # K^0(S^{n-1}) = Z + Kc^1(R^n), K^1(S^{n-1}) = Kc^0(R^n)
    Kc = {0: 1 if n % 2 == 0 else 0, 1: 1 if n % 2 == 1 else 0}
    if n - 1 >= 1:
        check(f"ex disc n={n}", Ks == {0: 1 + Kc[1], 1: Kc[0]})

print(f"all {len(ok)} checks passed")
