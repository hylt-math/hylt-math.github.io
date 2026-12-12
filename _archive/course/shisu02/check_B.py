# 検算（担当 B：§4 Bott 周期性）。fractions / numpy のみ。
# 実行: python3 check_B.py
from fractions import Fraction as Fr
import numpy as np

rng = np.random.default_rng(20261211)
ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(("OK  " if ok else "NG  ") + name)


def contour(fun, rho=1.0, M=4096):
    """(1/2πi)∮_{|z|=rho} fun(z) dz を台形公式で（周期関数なので指数的に精度が良い）。"""
    th = 2 * np.pi * np.arange(M) / M
    acc = 0
    for t in th:
        z = rho * np.exp(1j * t)
        acc = acc + fun(z) * (1j * z)
    return acc * (2 * np.pi / M) / (2j * np.pi)


# ---------------------------------------------------------------
# 1. Fejér 核 Φ_N の性質
# ---------------------------------------------------------------
def fejer_sum(N, th):
    return sum((1 - abs(k) / N) * np.exp(1j * k * th) for k in range(-N + 1, N)).real


def fejer_closed(N, th):
    return (np.sin(N * th / 2) / np.sin(th / 2)) ** 2 / N


ths = np.linspace(0.01, np.pi, 400)
for N in [1, 2, 5, 17]:
    d = max(abs(fejer_sum(N, t) - fejer_closed(N, t)) for t in ths)
    report(f"Fejér 核の閉じた式 N={N} (max diff {d:.1e})", d < 1e-9)
    # |Σ_{j<N} e^{ijθ}|^2 / N
    d2 = max(abs(abs(sum(np.exp(1j * j * t) for j in range(N))) ** 2 / N - fejer_sum(N, t)) for t in ths)
    report(f"Φ_N = |Σ e^(ijθ)|^2/N  N={N}", d2 < 1e-9)
    integ = contour(lambda z: fejer_sum(N, np.angle(z)) / z)  # (1/2π)∫Φ_N dθ
    report(f"(1/2π)∫Φ_N = 1  N={N}", abs(integ - 1) < 1e-9)
    # δ≤|θ|≤π で Φ_N ≤ 1/(N sin^2(δ/2))
    delta = 0.3
    tt = np.linspace(delta, np.pi, 300)
    report(f"Φ_N ≤ 1/(N sin^2(δ/2))  N={N}", all(fejer_closed(N, t) <= 1 / (N * np.sin(delta / 2) ** 2) + 1e-12 for t in tt))
    # Φ_N(θ) ≤ min(N, π^2/(N θ^2))（問 B_fejer の評価）
    report(f"Φ_N ≤ min(N, π^2/(Nθ^2))  N={N}", all(fejer_closed(N, t) <= min(N, np.pi ** 2 / (N * t * t)) + 1e-12 for t in ths))


# 問 B_fejer: g(θ)=|θ| の Fourier 係数と Fejér 平均の誤差評価
def g_abs(t):
    t = (t + np.pi) % (2 * np.pi) - np.pi
    return abs(t)


def coef_abs(k):
    if k == 0:
        return np.pi / 2
    return ((-1) ** k - 1) / (np.pi * k * k)


M = 20000
grid = 2 * np.pi * np.arange(M) / M
for k in [0, 1, 2, 3, 5]:
    num = np.mean(g_abs(grid) * np.exp(-1j * k * grid))
    report(f"|θ| の Fourier 係数 k={k}: {coef_abs(k):.6f}", abs(num - coef_abs(k)) < 1e-6)


def fejer_mean_abs(N, t):
    return sum((1 - abs(k) / N) * coef_abs(k) * np.exp(1j * k * t) for k in range(-N + 1, N)).real


for N in [1, 2, 4, 10, 40]:
    tt = np.linspace(-np.pi, np.pi, 801)
    err = max(abs(fejer_mean_abs(N, t) - g_abs(t)) for t in tt)
    bound = np.pi / N * (0.5 + np.log(N))
    report(f"sup|σ_N g - g| = {err:.4f} ≤ (π/N)(1/2+log N) = {bound:.4f}  N={N}", err <= bound + 1e-12)
    # f = z + g/(2π)：|f| ≥ 1/2、近似が可逆性を保つ
    report(f"(1/2π)(π/N)(1/2+log N) < 1/2  N={N}", bound / (2 * np.pi) < 0.5)
# |e^{iθ} + |θ|/(2π)| ≥ 1/2
report("|e^{iθ}+|θ|/(2π)| ≥ 1/2", min(abs(np.exp(1j * t) + g_abs(t) / (2 * np.pi)) for t in np.linspace(-np.pi, np.pi, 2001)) >= 0.5 - 1e-12)
report("σ_N(0) の評価 N=10", fejer_mean_abs(10, 0.0) <= np.pi / 10 * (0.5 + np.log(10)))


# ---------------------------------------------------------------
# 2. 1 次式の clutching 関数の射影 Q（乱数の例）
# ---------------------------------------------------------------
def Q0(a, b, rho=1.0):
    return contour(lambda z: np.linalg.solve(a * z + b, a), rho)


def Qinf(a, b, rho=1.0):
    return contour(lambda z: a @ np.linalg.inv(a * z + b), rho)


def wind_det(a, b, M=4096):
    th = 2 * np.pi * np.arange(M + 1) / M
    vals = np.array([np.linalg.det(a * np.exp(1j * t) + b) for t in th])
    ang = np.unwrap(np.angle(vals))
    return (ang[-1] - ang[0]) / (2 * np.pi)


for trial in range(6):
    r = 4
    a = rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r))
    if trial % 2 == 0:  # a を特異にする（∞ の固有値をもつ）
        u, s, vh = np.linalg.svd(a)
        s[-1] = 0
        a = u @ np.diag(s) @ vh
    b = rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r))
    # 単位円上で可逆か確認
    mins = min(np.linalg.svd(a * np.exp(1j * t) + b, compute_uv=False)[-1] for t in np.linspace(0, 2 * np.pi, 400))
    if mins < 1e-2:
        continue
    Q = Q0(a, b)
    Qi = Qinf(a, b)
    p1 = a + b
    report(f"[trial {trial}] Q^2 = Q", np.allclose(Q @ Q, Q, atol=1e-8))
    report(f"[trial {trial}] Q_∞ = p(1) Q p(1)^(-1)", np.allclose(Qi, p1 @ Q @ np.linalg.inv(p1), atol=1e-8))
    zz = 0.3 - 1.7j
    report(f"[trial {trial}] p(z)Q = Q_∞ p(z)（z は任意）", np.allclose((a * zz + b) @ Q, Qi @ (a * zz + b), atol=1e-7))
    report(f"[trial {trial}] aQ = Q_∞ a", np.allclose(a @ Q, Qi @ a, atol=1e-8))
    # 半径によらない（単位円の近く）
    report(f"[trial {trial}] 半径 0.999 と 1.001 で Q は同じ", np.allclose(Q0(a, b, 0.999), Q0(a, b, 1.001), atol=1e-7))
    rk = int(round(np.trace(Q).real))
    w = wind_det(a, b)
    # det p の単位円内の零点の個数
    coeffs = np.poly1d([0])
    nz_in = sum(1 for lam in np.linalg.eigvals(np.linalg.solve(a, -b)) if abs(lam) < 1) if abs(np.linalg.det(a)) > 1e-12 else None
    report(f"[trial {trial}] rk Q = {rk} = wind det p = {w:.3f}", abs(w - rk) < 1e-6)
    # f = p(1)^{-1} p は Q と可換
    f = lambda z: np.linalg.solve(p1, a * z + b)
    report(f"[trial {trial}] p(1)^(-1)p(z) は Q と可換", np.allclose(f(zz) @ Q, Q @ f(zz), atol=1e-7))

# (L+) と (L-) の固有値の判定（半径 1 の内外）
lam_in, lam_out = 0.4 + 0.2j, 2.5
for lam, expect in [(lam_in, 1), (lam_out, 0)]:
    v = contour(lambda z: 1 / (z - lam))
    report(f"(1/2πi)∮dz/(z-λ) = {expect} for |λ|={abs(lam):.2f}", abs(v - expect) < 1e-9)
for mu, expect in [(0.5, 0), (3.0, 1), (0.0, 0)]:
    v = contour(lambda z: mu / (1 + mu * z))
    report(f"(1/2πi)∮μ/(1+μz)dz = {expect} for μ={mu}", abs(v - expect) < 1e-9)


# ---------------------------------------------------------------
# 3. 多項式の 1 次式化 lin_n(q)
# ---------------------------------------------------------------
def lin(coefs, z):
    """lin_n(q)：ブロック (n+1)×(n+1)。0 行 = (a_0..a_n)、j 行 = (j-1 列に -z、j 列に 1)。"""
    n = len(coefs) - 1
    r = coefs[0].shape[0]
    M = np.zeros(((n + 1) * r, (n + 1) * r), dtype=complex)
    for k, ak in enumerate(coefs):
        M[0:r, k * r:(k + 1) * r] = ak
    for j in range(1, n + 1):
        M[j * r:(j + 1) * r, (j - 1) * r:j * r] = -z * np.eye(r)
        M[j * r:(j + 1) * r, j * r:(j + 1) * r] = np.eye(r)
    return M


def Umat(n, r, z, t):
    U = np.zeros(((n + 1) * r, (n + 1) * r), dtype=complex)
    for j in range(n + 1):
        for k in range(j + 1):
            U[j * r:(j + 1) * r, k * r:(k + 1) * r] = (t * z) ** (j - k) * np.eye(r)
    return U


def Vmat(coefs, z, t):
    n = len(coefs) - 1
    r = coefs[0].shape[0]
    V = np.eye((n + 1) * r, dtype=complex)
    for k in range(1, n + 1):
        qk = sum(coefs[j] * z ** (j - k) for j in range(k, n + 1))
        V[0:r, k * r:(k + 1) * r] = -t * qk
    return V


for n in [1, 2, 3]:
    r = 2
    coefs = [rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r)) for _ in range(n + 1)]
    z = np.exp(0.7j)
    q = sum(c * z ** k for k, c in enumerate(coefs))
    L = lin(coefs, z)
    res = Vmat(coefs, z, 1) @ L @ Umat(n, r, z, 1)
    target = np.eye((n + 1) * r, dtype=complex)
    target[0:r, 0:r] = q
    report(f"V_1 lin_n(q) U_1 = q ⊕ 1  (n={n})", np.allclose(res, target))
    report(f"det lin_n(q) = det q  (n={n})", abs(np.linalg.det(L) - np.linalg.det(q)) < 1e-9)
    # (i) lin_{n+1}(q)（a_{n+1}=0）
    L1 = lin(coefs + [np.zeros((r, r))], z)
    blk = L1.copy()
    blk[(n + 1) * r:, n * r:(n + 1) * r] = 0
    report(f"lin_(n+1)(q) の -z を 0 にすると lin_n(q) ⊕ 1 (n={n})",
           np.allclose(blk[:(n + 1) * r, :(n + 1) * r], L) and np.allclose(blk[(n + 1) * r:, (n + 1) * r:], np.eye(r))
           and np.allclose(blk[:(n + 1) * r, (n + 1) * r:], 0))
    # (ii) lin_{n+1}(zq)：行 1 の対角の 1 を 0 にし、行 1 を先頭へ置換すると (-z) ⊕ lin_n(q)
    Lz = lin([np.zeros((r, r))] + coefs, z)
    G1 = Lz.copy()
    G1[r:2 * r, r:2 * r] = 0
    perm = list(range(r, 2 * r)) + list(range(0, r)) + list(range(2 * r, (n + 2) * r))
    PG = G1[perm, :]
    target2 = np.zeros_like(PG)
    target2[0:r, 0:r] = -z * np.eye(r)
    target2[r:, r:] = L
    report(f"P·G_1 = (-z) ⊕ lin_n(q) (n={n})", np.allclose(PG, target2))
    # 途中の s でも可逆（det = (-z)^r det lin_n(q) の定数倍）
    for s in [0.0, 0.3, 0.8]:
        Gs = Lz.copy()
        Gs[r:2 * r, r:2 * r] = (1 - s) * np.eye(r)
        report(f"  G_s 可逆 s={s}", abs(abs(np.linalg.det(Gs)) - abs(np.linalg.det(L))) < 1e-8)

# ν の値：lin_k(z^k) の Q の階数 = k、z^{-m} では P_+ = 0
for k in [1, 2, 3]:
    coefs = [np.zeros((1, 1)) for _ in range(k)] + [np.eye(1)]
    A = np.zeros((k + 1, k + 1), dtype=complex)
    B = np.zeros((k + 1, k + 1), dtype=complex)
    A = lin(coefs, 1.0) - lin(coefs, 0.0)
    B = lin(coefs, 0.0)
    rk = np.trace(Q0(A, B)).real
    report(f"rk Q(lin_{k}(z^{k})) = {rk:.6f} = {k}", abs(rk - k) < 1e-8)
# [E,z]：lin_1(z) = [[0,1],[-z,1]]、Q = diag(1,0)
A = np.array([[0, 0], [-1, 0]], dtype=complex)
B = np.array([[0, 1], [0, 1]], dtype=complex)
report("Q(lin_1(z)) = diag(1,0)", np.allclose(Q0(A, B), np.diag([1, 0])))


# ---------------------------------------------------------------
# 4. 問 B_linpt の厳密計算（fractions）
# ---------------------------------------------------------------
def mat_mul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def adj3(M):
    C = [[None] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            minor = [[M[r][c] for c in range(3) if c != j] for r in range(3) if r != i]
            C[i][j] = (-1) ** (i + j) * (minor[0][0] * minor[1][1] - minor[0][1] * minor[1][0])
    return [[C[j][i] for j in range(3)] for i in range(3)]


# (a) p(z) = [[2z-1, z],[0,1]]：a=[[2,1],[0,0]], b=[[-1,0],[0,1]]
a2 = [[Fr(2), Fr(1)], [Fr(0), Fr(0)]]
b2 = [[Fr(-1), Fr(0)], [Fr(0), Fr(1)]]
# 単位円内の det の零点は z=1/2 だけ。p(z)^{-1} a = (1/(2z-1)) [[2,1],[0,0]] → 留数 1/2 · [[2,1],[0,0]]
Qa = [[Fr(1), Fr(1, 2)], [Fr(0), Fr(0)]]
report("問 B_linpt(a): Q^2 = Q（厳密）", mat_mul(Qa, Qa) == Qa)
Qa_num = Q0(np.array([[2, 1], [0, 0]], dtype=complex), np.array([[-1, 0], [0, 1]], dtype=complex))
report("問 B_linpt(a): 数値積分の Q = [[1,1/2],[0,0]]", np.allclose(Qa_num, np.array([[1, .5], [0, 0]])))
Qinf_num = Qinf(np.array([[2, 1], [0, 0]], dtype=complex), np.array([[-1, 0], [0, 1]], dtype=complex))
report("問 B_linpt(a): Q_∞ = [[1,-1/2],[0,0]]", np.allclose(Qinf_num, np.array([[1, -.5], [0, 0]])))
# Ker Q = span(1,-2)
report("問 B_linpt(a): Q(1,-2)^T = 0", mat_mul(Qa, [[Fr(1)], [Fr(-2)]]) == [[0], [0]])
# p(1)^{-1}p(z) の V_± 上の成分：基底 (1,0),(1,-2) で
P1inv = [[Fr(1), Fr(-1)], [Fr(0), Fr(1)]]
# f(z) = P1inv @ (a z + b)；z の係数と定数
fa = mat_mul(P1inv, a2)
fb = mat_mul(P1inv, b2)
S = [[Fr(1), Fr(1)], [Fr(0), Fr(-2)]]  # 列が基底
Sinv = [[Fr(1), Fr(1, 2)], [Fr(0), Fr(-1, 2)]]
fa_new = mat_mul(Sinv, mat_mul(fa, S))
fb_new = mat_mul(Sinv, mat_mul(fb, S))
print("   f の z の係数（基底 v_+, v_-）:", fa_new, " 定数:", fb_new)
report("問 B_linpt(a): f は V_± を保つ（非対角 0）", fa_new[0][1] == 0 and fa_new[1][0] == 0 and fb_new[0][1] == 0 and fb_new[1][0] == 0)
report("問 B_linpt(a): f_+ = 2z-1, f_- = 1", fa_new[0][0] == 2 and fb_new[0][0] == -1 and fa_new[1][1] == 0 and fb_new[1][1] == 1)

# (b) q(z) = 2z^2 - 5z + 2 = (2z-1)(z-2)：lin_2(q) = A z + B
A3 = [[Fr(0)] * 3, [Fr(-1), Fr(0), Fr(0)], [Fr(0), Fr(-1), Fr(0)]]
B3 = [[Fr(2), Fr(-5), Fr(2)], [Fr(0), Fr(1), Fr(0)], [Fr(0), Fr(0), Fr(1)]]


def p3(z):
    return [[A3[i][j] * z + B3[i][j] for j in range(3)] for i in range(3)]


# det lin_2(q)(z) = q(z) を有理点で
for zz in [Fr(0), Fr(1), Fr(3), Fr(-2, 7)]:
    report(f"問 B_linpt(b): det lin_2(q)({zz}) = q({zz})", det3(p3(zz)) == 2 * zz * zz - 5 * zz + 2)
# 単位円内の零点は z=1/2 のみ（単純零点）。Q = adj(p(1/2)) A / q'(1/2)
z0 = Fr(1, 2)
qprime = 4 * z0 - 5  # = -3
Qb = [[x / qprime for x in row] for row in mat_mul(adj3(p3(z0)), A3)]
print("   Q(lin_2 q) =", Qb)
report("問 B_linpt(b): Q^2 = Q（厳密）", mat_mul(Qb, Qb) == Qb)
report("問 B_linpt(b): tr Q = 1", sum(Qb[i][i] for i in range(3)) == 1)
Qb_num = Q0(np.array([[float(x) for x in r] for r in A3], dtype=complex), np.array([[float(x) for x in r] for r in B3], dtype=complex))
report("問 B_linpt(b): 数値積分と一致", np.allclose(Qb_num, np.array([[float(x) for x in r] for r in Qb])))
# 留数の公式の確認：p(z)^{-1}A = adj(p(z))A/det p(z)、単純零点の留数
report("問 B_linpt(b): adj(p(1/2)) の階数 1 の確認（p(1/2) の核）", det3(p3(z0)) == 0)

# ---------------------------------------------------------------
# 5. K(S^2×S^2) の計算（問 B_S2S2）：x_i = ℓ_i - 1、x_i^2 = 0
# ---------------------------------------------------------------
# 元を辞書 {(e1,e2): 係数}（e_i ∈ {0,1}）で表す
def kmul(u, v):
    w = {}
    for (i1, j1), c1 in u.items():
        for (i2, j2), c2 in v.items():
            i, j = i1 + i2, j1 + j2
            if i > 1 or j > 1:
                continue
            w[(i, j)] = w.get((i, j), 0) + c1 * c2
    return {k: c for k, c in w.items() if c != 0}


one = {(0, 0): 1}
l1 = {(0, 0): 1, (1, 0): 1}
l2 = {(0, 0): 1, (0, 1): 1}
l2inv = {(0, 0): 1, (0, 1): -1}  # ℓ^{-1} = 2 - ℓ = 1 - x
report("ℓ_2 ℓ_2^{-1} = 1", kmul(l2, l2inv) == one)
LH = kmul(l1, l2inv)
report("[L⊠H] = 1 + x_1 - x_2 - x_1x_2", LH == {(0, 0): 1, (1, 0): 1, (0, 1): -1, (1, 1): -1})
LL = kmul(l1, l2)
report("[L⊠L] = 1 + x_1 + x_2 + x_1x_2", LL == {(0, 0): 1, (1, 0): 1, (0, 1): 1, (1, 1): 1})
# 対角への引き戻し：x_1,x_2 ↦ x、x^2 = 0
def diag_pull(u):
    w = {}
    for (i, j), c in u.items():
        e = i + j
        if e > 1:
            continue
        w[e] = w.get(e, 0) + c
    return {k: c for k, c in w.items() if c != 0}


report("Δ^*(x_1 x_2) = 0", diag_pull({(1, 1): 1}) == {})
report("Δ^*[L⊠L] = 1 + 2x = [L⊗L] = ℓ^2", diag_pull(LL) == {0: 1, 1: 2})
report("Δ^*[L⊠H] = 1", diag_pull(LH) == {0: 1})
# ℓ^2 = 1 + 2x（x^2 = 0）
def kpow(u, m):
    w = one
    base = u if m >= 0 else {(0, 0): 1, (1, 0): -1}
    for _ in range(abs(m)):
        w = kmul(w, base)
    return w


report("ℓ^m = 1 + m x （m=-3..3、x^2=0）", all(kpow(l1, m) == {k: c for k, c in {(0, 0): 1, (1, 0): m}.items() if c != 0} for m in range(-3, 4)))

# (ℓ-1)^2 = 0 の clutching の確認：h_t = diag(z,1) R_t diag(1,z) R_t^{-1}
def Rt(t):
    c, s = np.cos(np.pi * t / 2), np.sin(np.pi * t / 2)
    return np.array([[c, -s], [s, c]])


z = np.exp(1.3j)
h0 = np.diag([z, 1]) @ Rt(0) @ np.diag([1, z]) @ np.linalg.inv(Rt(0))
h1 = np.diag([z, 1]) @ Rt(1) @ np.diag([1, z]) @ np.linalg.inv(Rt(1))
report("h_0 = diag(z,z)", np.allclose(h0, np.diag([z, z])))
report("h_1 = diag(z^2,1)", np.allclose(h1, np.diag([z * z, 1])))

# ---------------------------------------------------------------
# 6. L = O(-1) の clutching 関数（向きの確認）
# ---------------------------------------------------------------
# D_0 の枠 s_0(z)=(z,1)、D_∞ の枠 s_∞(z)=(1,1/z)。|z|=1 で s_0 = z s_∞
for t in np.linspace(0, 2 * np.pi, 7):
    z = np.exp(1j * t)
    s0 = np.array([z, 1])
    sinf = np.array([1, 1 / z])
    ok = np.allclose(s0, z * sinf)
    if not ok:
        break
report("O(-1)：s_0 = z s_∞（clutching 関数は z）", ok)
# β ↔ ℓ-1：D_0 で枠 1、外側で σ^{-1}(e)=z^{-1}·1。半径 1/2 の円（w=2z）で s_∞ = z^{-1} s_0 → s_0 = z s_∞
# β = [1,1,z] を (D, S^1) の三つ組とみて D/S^1 ≅ C^+ に降ろす。内側（|w|≤1、w=2z）の枠 s_0 = 1、
# 外側の枠 s_∞ = σ^{-1}(1) = z^{-1} = 2/w。|w|=1 で s_0 = (w/2) s_∞ → clutching 関数 w/2、巻き数 +1
ws = np.exp(1j * np.linspace(0, 2 * np.pi, 2001))
cl = ws / 2
wnd = (np.unwrap(np.angle(cl))[-1] - np.unwrap(np.angle(cl))[0]) / (2 * np.pi)
report(f"β の三つ組から作る束の clutching 関数 w/2 の巻き数 = {wnd:.3f} = +1（L と同じ）", abs(wnd - 1) < 1e-9)

# ---- 問 B_fejer (d)：σ_4 f の明示式と近似の条件 ----
th = np.linspace(-np.pi, np.pi, 20001)
zz = np.exp(1j * th)
fv = zz + np.abs(th) / (2 * np.pi)
report("B_fejer(d)：min|f| >= 1/2", fv.__abs__().min() >= 0.5 - 1e-12)
def sigma_N_f(N, zz):
    out = np.zeros_like(zz)
    for k in range(-(N - 1), N):
        w = 1 - abs(k) / N
        if k == 0:
            c = 0.25
        elif k % 2:
            c = -1 / (np.pi ** 2 * k ** 2)
        else:
            c = 0.0
        if k == 1:
            c += 1.0
        out = out + w * c * zz ** k
    return out
s4 = sigma_N_f(4, zz)
s4_formula = 0.25 + (0.75 - 3 / (4 * np.pi ** 2)) * zz - 3 / (4 * np.pi ** 2) / zz - (zz ** 3 + zz ** -3) / (36 * np.pi ** 2)
report("B_fejer(d)：σ_4 f の明示式", np.allclose(s4, s4_formula))
# 数値積分の Fourier 係数とも比較
okc = True
for k in range(-3, 4):
    ck = np.trapezoid(fv * np.exp(-1j * k * th), th) / (2 * np.pi)
    exact = (1.0 if k == 1 else 0.0) + (0.25 if k == 0 else ((-1) ** k - 1) / (np.pi * k ** 2) / (2 * np.pi))
    okc = okc and abs(ck - exact) < 1e-6
report("B_fejer(d)：f の Fourier 係数（数値積分と一致）", okc)
err4 = np.abs(s4 - fv).max()
report(f"B_fejer(d)：sup|σ_4 f - f| = {err4:.4f} < 1/2（評価 {0.25+(0.5+np.log(4))/8:.4f}）", err4 < 0.5 and 0.25 + (0.5 + np.log(4)) / 8 < 0.5)
report("B_fejer(d)：N=3 の評価は 1/2 を超える（N>=4 が必要）", (1 / 3 + (0.5 + np.log(3)) / 6) > 0.5)
for N in range(4, 60):
    if not (1 / N + (0.5 + np.log(N)) / (2 * N) < 0.5):
        report(f"N={N} で評価が破れる", False)

print()
print("ALL OK" if ok_all else "SOME CHECKS FAILED")
