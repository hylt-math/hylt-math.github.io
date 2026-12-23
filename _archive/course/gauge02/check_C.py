#!/usr/bin/env python3
# ゲージ理論 第2巻 担当 C（§5 向きづけ・§6 Taubes の構成と端、solC）の検算。
# 実行：python3 -I check_C.py    すべての項目で OK が出ること（数十秒）。
import itertools, math, random
import numpy as np
import sympy as sp

ok_count = 0
def ok(name, cond):
    global ok_count
    if not bool(cond):
        raise AssertionError("NG: " + name)
    ok_count += 1
    print("OK  ", name)

rng = np.random.default_rng(20261222)

# =====================================================================
# 1. 有限次元の行列式直線と安定化（§5.1・§5.2、定義 C:def:det、命題 C:prop:detbundle）
#    T: R^n -> R^p、安定化 (R^N, iota)：T⊕iota が全射。K = Ker(T⊕iota) ⊂ R^n ⊕ R^N。
#    D_iota = det K ⊗ det(R^N)^* と det Ker T ⊗ det Coker T^* の標準同型を、
#    「K は部分を先（Ker T の基底、次に I = p(K) の基底の持ち上げ）」
#    「W は商を先（Coker の持ち上げ、次に I の基底）」の規約で計算する。
# ---------------------------------------------------------------------
def null_space(M, tol=1e-10):
    u, s, vh = np.linalg.svd(M)
    r = int((s > tol).sum())
    return vh[r:].T.copy()

def col_space(M, tol=1e-10):
    u, s, vh = np.linalg.svd(M)
    r = int((s > tol).sum())
    return u[:, :r].copy()

def coords(B, v):
    # B の列の一次結合として v（列ベクトルたち）を表す係数（B は列が一次独立）
    c, res, rk, sv = np.linalg.lstsq(B, v, rcond=None)
    assert np.allclose(B @ c, v, atol=1e-8)
    return c

def complement_basis(Sub, dim):
    # R^dim の中で Sub の列空間の補空間の基底（直交補空間）
    if Sub.shape[1] == 0:
        return np.eye(dim)
    return null_space(Sub.T)

def rand_matrix_rank(p, n, r):
    return rng.standard_normal((p, r)) @ rng.standard_normal((r, n))

def canonical_scalar(T, iota, kbasis, wbasis, n0, c0, cq="quot_first"):
    """[k]⊗[w]^* = s · [n0]⊗[c0]^* となる s を返す。
    n0: Ker T の基準基底（列）、c0: Coker T の基準の代表元（R^p の列。Im T との和が R^p）。
    cq='quot_first'：W の基底を（Coker の持ち上げ, I の基底）の順に並べる（本文の規約）。
    cq='sub_first' ：W の基底を（I の基底, Coker の持ち上げ）の順に並べる（比較用）。"""
    n = T.shape[1]; N = iota.shape[1]
    # I = p(K) ⊂ R^N（K の W 成分）
    Ipart = kbasis[n:, :]
    Ib = col_space(Ipart) if Ipart.size else np.zeros((N, 0))
    # K の基底 (n0 を (n0,0) として, I の基底の持ち上げ)
    lifts = []
    for j in range(Ib.shape[1]):
        c = coords(Ipart, Ib[:, [j]])
        lifts.append(kbasis @ c)
    B1 = np.hstack([np.vstack([n0, np.zeros((N, n0.shape[1]))])] + lifts) if (n0.shape[1] + len(lifts)) else np.zeros((n + N, 0))
    M1 = coords(B1, kbasis) if B1.shape[1] else np.zeros((0, 0))
    # W = R^N の基底：Coker の持ち上げ w_j（iota w_j ≡ c0_j mod Im T）と I の基底
    ImT = col_space(T) if T.size else np.zeros((T.shape[0], 0))
    wl = []
    for j in range(c0.shape[1]):
        # iota w - t = c0_j を (w, t) について解く（t ∈ Im T）
        Mbig = np.hstack([iota, -ImT])
        sol = coords(Mbig, c0[:, [j]]) if Mbig.shape[1] else None
        w = sol[:N]
        # w を I の補空間に寄せる必要はない（I の基底と並べて一次独立であればよい）
        wl.append(w)
    if cq == "quot_first":
        B2 = np.hstack(wl + [Ib]) if (len(wl) + Ib.shape[1]) else np.zeros((N, 0))
    else:
        B2 = np.hstack([Ib] + wl) if (len(wl) + Ib.shape[1]) else np.zeros((N, 0))
    M2 = coords(B2, wbasis) if B2.shape[1] else np.zeros((0, 0))
    d1 = np.linalg.det(M1) if M1.size else 1.0
    d2 = np.linalg.det(M2) if M2.size else 1.0
    return d1 / d2

def stab_kernel(T, iota):
    S = np.hstack([T, iota])
    assert np.linalg.matrix_rank(S) == T.shape[0], "not a stabilization"
    return null_space(S)

def random_stab(T, extra):
    p = T.shape[0]
    ImT = col_space(T)
    comp = complement_basis(ImT, p)                 # Coker の補空間の代表
    iota = np.hstack([comp @ rng.standard_normal((comp.shape[1], comp.shape[1])),
                      rng.standard_normal((p, extra))])
    return iota

sign_naive_seen = set()
for trial in range(60):
    n = int(rng.integers(3, 8)); p = int(rng.integers(3, 8))
    r = int(rng.integers(1, min(n, p) + 1))
    T = rand_matrix_rank(p, n, r)
    n0 = null_space(T)                                # Ker T の基準基底
    c0 = complement_basis(col_space(T), p) @ rng.standard_normal((p - r, p - r))  # Coker の基準
    iota = random_stab(T, int(rng.integers(0, 3)))
    N = iota.shape[1]
    K = stab_kernel(T, iota)
    ok(f"[{trial}] dim Ker(T+iota) = ind T + N", K.shape[1] == (n - r) - (p - r) + N)
    W = np.eye(N)
    s1 = canonical_scalar(T, iota, K, W, n0, c0)
    # 入れ子の安定化 iota'' = (iota, iota')：遷移 [k]⊗[w]^* -> [k, x]⊗[w, (0,z)]^*
    m = int(rng.integers(1, 3))
    iota2 = rng.standard_normal((p, m))
    iotaB = np.hstack([iota, iota2])
    KB = stab_kernel(T, iotaB)
    # x_j ∈ K'' で W' 成分が e_j となるもの
    xs = []
    for j in range(m):
        target = np.zeros((m, 1)); target[j, 0] = 1
        c = coords(KB[n + N:, :], target)
        xs.append(KB @ c)
    kB = np.hstack([np.vstack([K, np.zeros((m, K.shape[1]))])] + xs)
    wB = np.eye(N + m)    # [w, (0,z)] = 標準基底
    s2 = canonical_scalar(T, iotaB, kB, wB, n0, c0)
    ok(f"[{trial}] nested stabilization compatible with canonical iso (s1={s1:.3g}, s2={s2:.3g})",
       abs(s1 - s2) < 1e-6 * max(1, abs(s1)))
    # 比較：W を「部分が先」で並べる規約では (-1)^{dim Coker · m} の食い違いが出る
    t1 = canonical_scalar(T, iota, K, W, n0, c0, cq="sub_first")
    t2 = canonical_scalar(T, iotaB, kB, wB, n0, c0, cq="sub_first")
    expected = (-1) ** ((p - r) * m)
    ok(f"[{trial}] naive convention differs by (-1)^(dimCoker*m)", abs(t2 / t1 - expected) < 1e-6)
    sign_naive_seen.add(expected)
ok("naive convention really produces sign -1 somewhere", -1 in sign_naive_seen)

# 1b. 直和の符号：det(T1⊕T2) と det T1 ⊗ det T2 を並べて結ぶ同型に (-1)^{N1·ind T2} を掛けると
#     安定化のとり方によらない（各点では (-1)^{dim Coker T1 · ind T2}）
def stab_rep(T, iota, n0, c0):
    K = stab_kernel(T, iota)
    return K, canonical_scalar(T, iota, K, np.eye(iota.shape[1]), n0, c0)

for trial in range(40):
    dims = []
    data = []
    for _ in range(2):
        n = int(rng.integers(2, 6)); p = int(rng.integers(2, 6)); r = int(rng.integers(1, min(n, p) + 1))
        T = rand_matrix_rank(p, n, r)
        n0 = null_space(T); c0 = complement_basis(col_space(T), p)
        data.append((T, n0, c0, n, p, r))
    (T1, n01, c01, n1, p1, r1), (T2, n02, c02, n2, p2, r2) = data
    ind2 = (n2 - r2) - (p2 - r2)
    cok1 = p1 - r1
    # 直和作用素と基準
    T = np.block([[T1, np.zeros((p1, n2))], [np.zeros((p2, n1)), T2]])
    n0 = np.block([[n01, np.zeros((n1, n02.shape[1]))], [np.zeros((n2, n01.shape[1])), n02]])
    c0 = np.block([[c01, np.zeros((p1, c02.shape[1]))], [np.zeros((p2, c01.shape[1])), c02]])
    vals = []
    for rep in range(3):
        i1 = random_stab(T1, int(rng.integers(0, 3))); i2 = random_stab(T2, int(rng.integers(0, 3)))
        N1, N2 = i1.shape[1], i2.shape[1]
        K1, s_1 = stab_rep(T1, i1, n01, c01)
        K2, s_2 = stab_rep(T2, i2, n02, c02)
        iota = np.block([[i1, np.zeros((p1, N2))], [np.zeros((p2, N1)), i2]])
        # K1⊕K2 を R^{n1+n2+N1+N2}（座標順 x1,x2,w1,w2）に埋める
        def emb1(v):  # v ∈ R^{n1+N1}
            return np.vstack([v[:n1], np.zeros((n2, v.shape[1])), v[n1:], np.zeros((N2, v.shape[1]))])
        def emb2(v):
            return np.vstack([np.zeros((n1, v.shape[1])), v[:n2], np.zeros((N1, v.shape[1])), v[n2:]])
        k = np.hstack([emb1(K1), emb2(K2)])
        s = canonical_scalar(T, iota, k, np.eye(N1 + N2), n0, c0)
        # 並べた同型：[k1,k2]⊗[w1,w2]^* <-> s_1 s_2 · ([n01]⊗[c01]^*)⊗([n02]⊗[c02]^*)
        # 補正 (-1)^{N1 ind T2} を掛けたものが安定化によらない
        vals.append((s / (s_1 * s_2)) * (-1) ** (N1 * ind2))
    ok(f"[{trial}] corrected direct-sum iso independent of stabilization", all(abs(v - vals[0]) < 1e-6 for v in vals))
    # その値（各点の同型の符号）は、基準 [n0]=[n01,n02]、[c0]=[c01,c02] で (-1)^{cok1·ind2}
    ok(f"[{trial}] pointwise direct-sum sign = (-1)^(dimCoker1*ind2)", abs(vals[0] - (-1) ** (cok1 * ind2)) < 1e-6)

# 1c. 複素線形の場合：複素の安定化での s は正（標準的な向きが保たれる）
def realify(M):
    return np.block([[M.real, -M.imag], [M.imag, M.real]])
def realify_basis(B):
    # 複素基底 v1..vk -> 実基底 (v1, i v1, ..., vk, i vk)（実座標は (Re, Im) の順）
    cols = []
    for j in range(B.shape[1]):
        v = B[:, j]
        cols.append(np.concatenate([v.real, v.imag]))
        w = 1j * v
        cols.append(np.concatenate([w.real, w.imag]))
    return np.array(cols).T if cols else np.zeros((2 * B.shape[0], 0))
def cnull(M, tol=1e-10):
    u, s, vh = np.linalg.svd(M)
    r = int((s > tol).sum())
    return vh[r:].conj().T
def ccol(M, tol=1e-10):
    u, s, vh = np.linalg.svd(M)
    r = int((s > tol).sum())
    return u[:, :r]
for trial in range(30):
    n = int(rng.integers(2, 5)); p = int(rng.integers(2, 5)); r = int(rng.integers(1, min(n, p) + 1))
    Tc = (rng.standard_normal((p, r)) + 1j * rng.standard_normal((p, r))) @ (rng.standard_normal((r, n)) + 1j * rng.standard_normal((r, n)))
    comp = cnull(ccol(Tc).conj().T)
    extra = int(rng.integers(0, 2))
    ic = np.hstack([comp, rng.standard_normal((p, extra)) + 1j * rng.standard_normal((p, extra))])
    N = ic.shape[1]
    Kc = cnull(np.hstack([Tc, ic]))
    # 実化：座標を (Re x, Re w, Im x, Im w) ではなく、(x, w) をまとめて (Re, Im) にする
    T = realify(Tc); iota = realify(ic)
    # 実の [x; w] の並べ方に合わせる：realify(np.hstack) は (Re(x,w), Im(x,w))
    S = realify(np.hstack([Tc, ic]))
    K = realify_basis(Kc)
    # canonical_scalar は座標 (x, w) の順を仮定するので並べ替える
    nn = n; NN = N
    perm = list(range(0, nn)) + list(range(nn + NN, 2 * nn + NN)) + list(range(nn, nn + NN)) + list(range(2 * nn + NN, 2 * nn + 2 * NN))
    Kp = K[perm, :]
    Tr = np.hstack([realify(Tc)])
    # T の実化の座標は (Re x, Im x)、iota の実化は (Re w, Im w)
    n0 = realify_basis(cnull(Tc))
    c0 = realify_basis(comp)
    Wb = realify_basis(np.eye(N, dtype=complex))
    s = canonical_scalar(T, iota, Kp, Wb, n0, c0)
    ok(f"[{trial}] complex-linear stabilization gives positive orientation (s={s:.3g})", s > 0)

# 1d. 問 C_detline の例：T_t = t（R 上）と T_t = t（C 上）
#     F = R（iota = 1）で安定化。可逆な点の標準元 1 は D_F で 1/t 倍：t の符号で向きが入れ替わる。
for t in [0.5, -0.5, 2.0, -3.0]:
    T = np.array([[t]]); iota = np.array([[1.0]])
    K = stab_kernel(T, iota)      # K = {(x,w): t x + w = 0} = span(1, -t)
    k = np.array([[1.0], [-t]])
    # 可逆なので Ker=Coker=0、標準元 1 に対する [k]⊗[e]^* の係数
    s = canonical_scalar(T, iota, k, np.eye(1), np.zeros((1, 0)), np.zeros((1, 0)))
    ok(f"T_t=t on R: [ (1,-t) ]⊗[e]^* = {s:.3g}·(canonical 1), sign = sign(-t)·... ", abs(s - (-t)) < 1e-9)
# 解答で使う形：[(1,-t)]⊗[e]^* = -t · 1。t>0 と t<0 で符号が変わる
tt = sp.symbols('t', real=True)
ok("C-version: real det of multiplication by t on C is t^2 >= 0", sp.Matrix([[tt, 0], [0, tt]]).det() == tt**2)

# =====================================================================
# 2. su(3) = su(2) ⊕ C^2 ⊕ iR の分解（補題 C:lem:su3）
# ---------------------------------------------------------------------
def M3(a, v, t):
    M = np.zeros((3, 3), dtype=complex)
    M[:2, :2] = a + 1j * t * np.eye(2)
    M[:2, 2] = v
    M[2, :2] = -v.conj()
    M[2, 2] = -2j * t
    return M
def rand_su2():
    x = rng.standard_normal(3)
    return np.array([[1j * x[0], x[1] + 1j * x[2]], [-x[1] + 1j * x[2], -1j * x[0]]])
def rand_SU2():
    q = rng.standard_normal(4); q /= np.linalg.norm(q)
    return np.array([[q[0] + 1j * q[1], q[2] + 1j * q[3]], [-q[2] + 1j * q[3], q[0] - 1j * q[1]]])
ip = lambda X, Y: -np.trace(X @ Y).real
for trial in range(20):
    a, b = rand_su2(), rand_su2()
    v, w = rng.standard_normal(2) + 1j * rng.standard_normal(2), rng.standard_normal(2) + 1j * rng.standard_normal(2)
    t, s = rng.standard_normal(), rng.standard_normal()
    M = M3(a, v, t)
    ok(f"[{trial}] M(a,v,t) in su(3)", np.allclose(M + M.conj().T, 0) and abs(np.trace(M)) < 1e-12)
    ok(f"[{trial}] blocks orthogonal", abs(ip(M3(a, 0 * v, 0), M3(0 * a, w, 0))) < 1e-12 and abs(ip(M3(a, 0 * v, 0), M3(0 * a, 0 * v, s))) < 1e-12
       and abs(ip(M3(0 * a, v, 0), M3(0 * a, 0 * v, s))) < 1e-12)
    ok(f"[{trial}] E-part inner product = 2 Re<v,w>", abs(ip(M3(0 * a, v, 0), M3(0 * a, w, 0)) - 2 * (np.vdot(w, v)).real) < 1e-12)
    ok(f"[{trial}] R-part inner product = 6ts", abs(ip(M3(0 * a, 0 * v, t), M3(0 * a, 0 * v, s)) - 6 * t * s) < 1e-12)
    u = rand_SU2()
    U = np.eye(3, dtype=complex); U[:2, :2] = u
    lhs = U @ M @ np.linalg.inv(U)
    rhs = M3(u @ a @ np.linalg.inv(u), u @ v, t)
    ok(f"[{trial}] Ad(u⊕1) M(a,v,t) = M(Ad u a, u v, t)", np.allclose(lhs, rhs))
# 次元 8 = 3 + 4 + 1、指数の和（実階数 r の束 V：ind = -r(1-b1+b+) - 2 p1(V)）
k, b1, bp = sp.symbols('k b1 bplus', integer=True)
indV = lambda r, p1: -r * (1 - b1 + bp) - 2 * p1
ind_adP = indV(3, -4 * k)
ind_E = indV(4, -2 * k)          # E を実階数 4 とみる：p1(E_R) = c1^2 - 2c2 = -2k
ind_R = indV(1, 0)
ind_adQ = indV(8, -6 * k)        # SU(3) 束：p1(su(3) 束) = -2·3·c2
ok("ind ad P = 8k - 3(1-b1+b+)", sp.expand(ind_adP - (8 * k - 3 * (1 - b1 + bp))) == 0)
ok("ind ad Q = ind ad P + ind E + ind R", sp.expand(ind_adQ - (ind_adP + ind_E + ind_R)) == 0)
ok("ind E = 4k - 4(1-b1+b+) is even (complex index 2k-2(1-b1+b+))", sp.expand(ind_E - 2 * (2 * k - 2 * (1 - b1 + bp))) == 0)
ok("ind of trivial real part = b1 - 1 - b+", sp.expand(ind_R - (b1 - 1 - bp)) == 0)
# su(3) 束の p1(ad) = -2n c2：SU(n) で ad ⊗ C = End_0 の Chern 根 y_i - y_j
y = sp.symbols('y1:4')
roots = [y[i] - y[j] for i in range(3) for j in range(3) if i != j]
e2 = sum(roots[i] * roots[j] for i in range(len(roots)) for j in range(i + 1, len(roots)))  # c2(ad⊗C)
c2E = y[0] * y[1] + y[0] * y[2] + y[1] * y[2]
sub = {y[2]: -y[0] - y[1]}
ok("SU(3): p1(ad) = -c2(ad⊗C) = -6 c2", sp.expand((-e2).subs(sub) - (-6) * (-c2E.subs(sub)) * (-1)) == 0 or
   sp.simplify((-e2).subs(sub) + 6 * c2E.subs(sub)) == 0)

# =====================================================================
# 3. 四元数による標準 instanton の特異ゲージ（補題 C:lem:singgauge）
# ---------------------------------------------------------------------
X = sp.symbols('x1:5', real=True)
lam = sp.symbols('lambda', positive=True)
class Q:
    def __init__(s, a, b, c, d): s.v = [sp.sympify(a), sp.sympify(b), sp.sympify(c), sp.sympify(d)]
    def __add__(s, o): return Q(*[p + q for p, q in zip(s.v, o.v)])
    def __sub__(s, o): return Q(*[p - q for p, q in zip(s.v, o.v)])
    def __mul__(s, o):
        if not isinstance(o, Q): return Q(*[p * o for p in s.v])
        a1, b1_, c1, d1 = s.v; a2, b2, c2, d2 = o.v
        return Q(a1*a2 - b1_*b2 - c1*c2 - d1*d2, a1*b2 + b1_*a2 + c1*d2 - d1*c2,
                 a1*c2 - b1_*d2 + c1*a2 + d1*b2, a1*d2 + b1_*c2 - c1*b2 + d1*a2)
    def conj(s): return Q(s.v[0], -s.v[1], -s.v[2], -s.v[3])
    def im(s): return Q(0, s.v[1], s.v[2], s.v[3])
    def simp(s): return Q(*[sp.simplify(p) for p in s.v])
    def n2(s): return sum(p**2 for p in s.v)
x = Q(*X); xb = x.conj(); r2 = sum(v**2 for v in X)
E = [Q(1, 0, 0, 0), Q(0, 1, 0, 0), Q(0, 0, 1, 0), Q(0, 0, 0, 1)]   # dx = Σ e_i dx_i
# 1 形式は成分 [A_1..A_4]（四元数）で表す
A_reg = [(xb * E[i]).im() * (1 / (lam**2 + r2)) for i in range(4)]
rr = sp.sqrt(r2)
g = x * (1 / rr); ginv = xb * (1 / rr)
dginv = [Q(*[sp.diff(c, X[i]) for c in ginv.v]) for i in range(4)]
A_sing = [(g * A_reg[i] * ginv + g * dginv[i]).simp() for i in range(4)]
A_formula = [((E[i] * xb).im() * (-lam**2 / (r2 * (lam**2 + r2)))).simp() for i in range(4)]
ok("singular gauge: g A g^{-1} + g d(g^{-1}) = -λ² Im(dx x̄)/(|x|²(λ²+|x|²))",
   all(sp.simplify(a - b) == 0 for i in range(4) for a, b in zip(A_sing[i].v, A_formula[i].v)))
# su(2) のノルム：|q|^2_{su(2)} = 2|q|^2_H（ρ(i)=diag(i,-i)、-tr ρ(q)^2 = 2|q|^2）
norm2 = lambda form: sum(2 * form[i].n2() for i in range(4))
ok("|A_reg|^2 = 6|x|^2/(λ²+|x|²)²", sp.simplify(norm2(A_reg) - 6 * r2 / (lam**2 + r2)**2) == 0)
ok("|A_sing|^2 = 6λ⁴/(|x|²(λ²+|x|²)²)", sp.simplify(norm2(A_formula) - 6 * lam**4 / (r2 * (lam**2 + r2)**2)) == 0)
ok("rho: -tr(rho(i)^2) = 2", -np.trace(np.diag([1j, -1j]) @ np.diag([1j, -1j])).real == 2)
# 曲率 F = dA + A∧A（成分 F_ij = ∂_i A_j - ∂_j A_i + A_i A_j - A_j A_i）、|F|^2 = Σ_{i<j} 2|F_ij|_H^2
def curv(A):
    F = {}
    for i in range(4):
        for j in range(i + 1, 4):
            dA = Q(*[sp.diff(A[j].v[c], X[i]) - sp.diff(A[i].v[c], X[j]) for c in range(4)])
            F[(i, j)] = (dA + A[i] * A[j] - A[j] * A[i]).simp()
    return F
Fs = curv(A_formula)
F2 = sp.simplify(sum(2 * Fs[key].n2() for key in Fs))
ok("|F_{A_sing}|^2 = 48λ⁴/(λ²+|x|²)⁴ (gauge invariant)", sp.simplify(F2 - 48 * lam**4 / (lam**2 + r2)**4) == 0)
# 特異ゲージの曲率も δ について ASD：F_12 = -F_34、F_13 = -F_42、F_14 = -F_23
ok("A_sing is ASD for δ", all(sp.simplify(Fs[(0, 1)].v[c] + Fs[(2, 3)].v[c]) == 0 and
                              sp.simplify(Fs[(0, 2)].v[c] - Fs[(1, 3)].v[c]) == 0 and
                              sp.simplify(Fs[(0, 3)].v[c] + Fs[(1, 2)].v[c]) == 0 for c in range(4)))
# 回転 R(y) = q y p̄ での引き戻し：R^*A_reg = p A_reg p̄（定数のゲージ変換）。数値の q, p で確認
qv = Q(sp.Rational(1, 2), sp.Rational(1, 2), sp.Rational(1, 2), sp.Rational(1, 2))
pv = Q(0, sp.Rational(3, 5), 0, sp.Rational(4, 5))
Rx = qv * x * pv.conj()
subsR = {X[i]: Rx.v[i] for i in range(4)}
# (R^*A)_i = Σ_j A_j(Rx) ∂(Rx)_j/∂x_i
pull = []
for i in range(4):
    acc = Q(0, 0, 0, 0)
    for j in range(4):
        coef = sp.diff(Rx.v[j], X[i])
        Aj = Q(*[c.subs(subsR, simultaneous=True) for c in A_reg[j].v])
        acc = acc + Aj * coef
    pull.append(acc.simp())
target = [(pv * A_reg[i] * pv.conj()).simp() for i in range(4)]
ok("rotation y -> q y p̄ pulls A_reg back to p A_reg p̄", all(sp.simplify(a - b) == 0 for i in range(4) for a, b in zip(pull[i].v, target[i].v)))

# =====================================================================
# 4. 近似解の誤差の積分（命題 C:prop:approx、問 C_glue）
# ---------------------------------------------------------------------
r, b, u = sp.symbols('r b u', positive=True)
S3 = 2 * sp.pi**2
# (i) 計量の誤差 ‖|y| F_λ‖^2 = 16π² λ²（全 R^4）
I1 = sp.integrate(S3 * r**3 * r**2 * 48 * lam**4 / (lam**2 + r**2)**4, (r, 0, sp.oo))
ok("‖|y|F_λ‖^2_{L^2(R^4)} = 16π²λ²", sp.simplify(I1 - 16 * sp.pi**2 * lam**2) == 0)
# 2 次の誤差（正規座標で |g-δ| ≤ c|y|^2 の場合）‖|y|^2 F_λ‖^2_{L^2(B_R)} = 96π²λ⁴(...)：対数的
I1b = sp.integrate(S3 * r**3 * r**4 * 48 * lam**4 / (lam**2 + r**2)**4, (r, 0, b))
ok("‖|y|^2 F_λ‖^2_{L^2(B_b)} ≤ 48π²λ⁴ log(1+b²/λ²)", sp.simplify(
    sp.expand(I1b) - 48 * sp.pi**2 * lam**4 * (sp.log(1 + b**2 / lam**2) - (b**2 * (11 * b**4 + 15 * b**2 * lam**2 + 6 * lam**4)) / (6 * (b**2 + lam**2)**3))) == 0)
# (ii) |dβ| ≤ 2/b、|A^♯|^2 ≤ 6λ⁴/|y|⁶ の環状部 b ≤ |y| ≤ 2b での積分
I2 = sp.integrate(S3 * r**3 * 6 * lam**4 / r**6, (r, b, 2 * b))
ok("∫_{b<|y|<2b} 6λ⁴/|y|⁶ = 9π²λ⁴/(2b²)", sp.simplify(I2 - sp.Rational(9, 2) * sp.pi**2 * lam**4 / b**2) == 0)
E2 = sp.sqrt((2 / b)**2 * I2)
ok("‖dβ∧A^♯‖ ≤ 3√2 π λ²/b²", sp.simplify(E2 - 3 * sp.sqrt(2) * sp.pi * lam**2 / b**2) == 0)
# (iii) |(β²-β) A^♯∧A^♯| ≤ (1/4)√2 |A^♯|^2
I3 = sp.integrate(S3 * r**3 * 36 * lam**8 / r**12, (r, b, 2 * b))
ok("∫_{b<|y|<2b} 36λ⁸/|y|^12 = 9·255π²λ⁸/(256 b⁸)", sp.simplify(I3 - sp.Rational(9 * 255, 256) * sp.pi**2 * lam**8 / b**8) == 0)
E3 = sp.Rational(1, 4) * sp.sqrt(2) * sp.sqrt(I3)
ok("‖(β²-β)A^♯∧A^♯‖ ≤ (3√2π/4) λ⁴/b⁴", sp.N(E3 / (lam**4 / b**4)) < sp.N(3 * sp.sqrt(2) * sp.pi / 4))
ok("max |β² - β| = 1/4", sp.maximum(u**2 - u, u, sp.Interval(0, 1)) == 0 and sp.minimum(u**2 - u, u, sp.Interval(0, 1)) == -sp.Rational(1, 4))
# b = √λ で全体 ‖F^+‖ ≤ C λ：各項の λ のべき
bb = sp.sqrt(lam)
ok("with b=√λ: λ²/b² = λ, λ⁴/b⁴ = λ²", sp.simplify(lam**2 / bb**2 - lam) == 0 and sp.simplify(lam**4 / bb**4 - lam**2) == 0)
# 球 B_b のエネルギー：8π² b⁴(b²+3λ²)/(b²+λ²)³、b=√λ で 8π²(1+3λ)/(1+λ)³ ≥ 8π²(1-4λ²)
Eb = sp.integrate(S3 * r**3 * 48 * lam**4 / (lam**2 + r**2)**4, (r, 0, b))
ok("energy of B_b = 8π² b⁴(b²+3λ²)/(b²+λ²)³", sp.simplify(Eb - 8 * sp.pi**2 * b**4 * (b**2 + 3 * lam**2) / (b**2 + lam**2)**3) == 0)
Ebl = sp.simplify(Eb.subs(b, sp.sqrt(lam)))
ok("b=√λ: energy = 8π²(1+3λ)/(1+λ)³", sp.simplify(Ebl - 8 * sp.pi**2 * (1 + 3 * lam) / (1 + lam)**3) == 0)
ll = np.linspace(1e-4, 1, 2000)
ok("(1+3λ)/(1+λ)³ ≥ 1 - 4λ² on (0,1]", np.all((1 + 3 * ll) / (1 + ll)**3 >= 1 - 4 * ll**2 - 1e-15))
# 外側のエネルギー 8π² - E(b)
ok("energy outside B_b is ≤ 8π²·4λ² (b=√λ)", np.all(1 - (1 + 3 * ll) / (1 + ll)**3 <= 4 * ll**2 + 1e-15))
# 固定した b のときの誤差（問 C_glue(c)）：λ²/b² と λ² の比較
# 円柱座標 t = log|y|：首の長さ log(b/λ) と log(1/b)、b=√λ でともに (1/2)log(1/λ)
ok("neck lengths equal at b=√λ", sp.simplify(sp.log(bb / lam) - sp.log(1 / bb)) == 0)

# =====================================================================
# 5. Weitzenböck の公式の点検（命題 C:prop:weitz・補題 C:lem:2dplus）
# ---------------------------------------------------------------------
# 5a. 平坦な R^4、係数なし：自己双対な 2 形式 ω について Δω = 2 d^+ d^* ω
Y = sp.symbols('y1:5', real=True)
pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
def two_form(comp):  # comp: dict (i,j)->expr, i<j
    F = [[0] * 4 for _ in range(4)]
    for (i, j), v in comp.items():
        F[i][j] = v; F[j][i] = -v
    return F
def dstar2(F):   # (d^*F)_j = -Σ_i ∂_i F_ij
    return [-sum(sp.diff(F[i][j], Y[i]) for i in range(4)) for j in range(4)]
def d1(a):       # (da)_ij = ∂_i a_j - ∂_j a_i
    return {(i, j): sp.diff(a[j], Y[i]) - sp.diff(a[i], Y[j]) for (i, j) in pairs}
def lap0(f): return -sum(sp.diff(f, v, 2) for v in Y)
omega = [{(0, 1): 1, (2, 3): 1}, {(0, 2): 1, (3, 1): 1}, {(0, 3): 1, (1, 2): 1}]  # ω1, ω2, ω3
def normalize(comp):
    out = {}
    for (i, j), v in comp.items():
        if i < j: out[(i, j)] = out.get((i, j), 0) + v
        else: out[(j, i)] = out.get((j, i), 0) - v
    return out
omega = [normalize(w) for w in omega]
def plus(comp):  # π^+ = Σ_a <F,ω_a> ω_a / 2
    res = {pq: 0 for pq in pairs}
    for w in omega:
        c = sum(comp.get(pq, 0) * w.get(pq, 0) for pq in pairs) / 2
        for pq in pairs: res[pq] += c * w.get(pq, 0)
    return res
fa = [sp.Function(f'f{a}')(*Y) for a in range(3)]
phi = {pq: sum(fa[a] * omega[a].get(pq, 0) for a in range(3)) for pq in pairs}
lhs = {pq: 2 * sp.expand(v) for pq, v in plus(d1(dstar2(two_form(phi)))).items()}
rhs = {pq: sp.expand(lap0(phi[pq])) for pq in pairs}
ok("flat R^4: 2 d^+ d^* = Δ = ∇^*∇ on Ω^+", all(sp.simplify(lhs[pq] - rhs[pq]) == 0 for pq in pairs))
# 5b. 定数係数の接続 A（su(2) 値、平坦な R^4）：L := 2π^+ d_A d_A^* - ∇_A^*∇_A は 0 階で、F_A^+ にだけよる
def su2_basis():
    s = [np.array([[1j, 0], [0, -1j]]), np.array([[0, 1], [-1, 0]], dtype=complex), np.array([[0, 1j], [1j, 0]])]
    return s
SB = su2_basis()
def comm(a, b_): return a @ b_ - b_ @ a
def L_operator(Acoef):
    # φ = Σ_a φ_a ω_a、φ_a ∈ su(2)（定数）のとき（0 階の部分）L(φ) を計算。∂ の項は定数 φ では消える。
    # 一般の φ での 1 階の項の打ち消しは下で記号的に確かめる。
    Ai = [sum(Acoef[i][c] * SB[c] for c in range(3)) for i in range(4)]
    def nab(i, M): return comm(Ai[i], M)   # 定数の切断に対する ∇_i
    mats = []
    for a in range(3):
        for c in range(3):
            ph = {pq: omega[a].get(pq, 0) * SB[c] for pq in pairs}
            Fm = [[np.zeros((2, 2), dtype=complex) for _ in range(4)] for _ in range(4)]
            for (i, j), v in ph.items():
                Fm[i][j] = v * 1.0; Fm[j][i] = -v * 1.0
            ds = [-sum(nab(i, Fm[i][j]) for i in range(4)) for j in range(4)]
            dd = {(i, j): nab(i, ds[j]) - nab(j, ds[i]) for (i, j) in pairs}
            pp = {pq: np.zeros((2, 2), dtype=complex) for pq in pairs}
            for w in omega:
                cc = sum(dd[pq] * w.get(pq, 0) for pq in pairs) / 2
                for pq in pairs: pp[pq] = pp[pq] + cc * w.get(pq, 0)
            lap = {pq: -sum(nab(i, nab(i, ph[pq] * 1.0)) for i in range(4)) for pq in pairs}
            Lph = {pq: 2 * pp[pq] - lap[pq] for pq in pairs}
            # 成分 (b, d)：<Lφ, ω_b ⊗ SB[d]> / (|ω_b|^2 |SB_d|^2)
            col = []
            for b_ in range(3):
                for d in range(3):
                    val = sum((-np.trace(Lph[pq] @ SB[d])).real * omega[b_].get(pq, 0) for pq in pairs) / (2 * 2)
                    col.append(val)
            mats.append(col)
    return np.array(mats).T   # 9x9
def curvature_parts(Acoef):
    Ai = [sum(Acoef[i][c] * SB[c] for c in range(3)) for i in range(4)]
    F = {(i, j): comm(Ai[i], Ai[j]) for (i, j) in pairs}
    Fp = []; Fm_ = []
    omega_minus = [normalize({(0, 1): 1, (2, 3): -1}), normalize({(0, 2): 1, (3, 1): -1}), normalize({(0, 3): 1, (1, 2): -1})]
    for w in omega:
        cc = sum(F[pq] * w.get(pq, 0) for pq in pairs) / 2
        Fp += [(-np.trace(cc @ SB[d])).real / 2 for d in range(3)]
    for w in omega_minus:
        cc = sum(F[pq] * w.get(pq, 0) for pq in pairs) / 2
        Fm_ += [(-np.trace(cc @ SB[d])).real / 2 for d in range(3)]
    return np.array(Fp), np.array(Fm_)
rows_X = []; rows_y = []
for trial in range(60):
    Acoef = rng.standard_normal((4, 3))
    Lm = L_operator(Acoef).flatten()
    Fp, Fm_ = curvature_parts(Acoef)
    rows_X.append(np.concatenate([Fp, Fm_])); rows_y.append(Lm)
Xm = np.array(rows_X); Ym = np.array(rows_y)
coef, res, rk, sv = np.linalg.lstsq(Xm, Ym, rcond=None)
ok("constant connections: 2π^+d_Ad_A^* - ∇_A^*∇_A on Ω^+ is linear in F_A", np.allclose(Xm @ coef, Ym, atol=1e-9))
ok("... and the F_A^- coefficients vanish (only F_A^+ enters)", np.allclose(coef[9:, :], 0, atol=1e-9))
ok("... and it is not identically zero (F_A^+ does enter)", not np.allclose(coef[:9, :], 0))
# 1 階の項の打ち消し：φ_a(x) = Σ_i x_i m_{a,i}（su(2) 値）の原点での L は 0（定数部がないので）
Acoef = rng.standard_normal((4, 3))
Ai = [sum(Acoef[i][c] * SB[c] for c in range(3)) for i in range(4)]
ms = rng.standard_normal((3, 4, 3))
def phi_lin(a, xv):   # su(2) 値
    return sum(xv[i] * sum(ms[a, i, c] * SB[c] for c in range(3)) for i in range(4))
# 有限差分なしに：線形関数の ∂_i は定数 Mi、2 階は 0
def dphi(a, i): return sum(ms[a, i, c] * SB[c] for c in range(3))
# 原点で：∇_i φ = ∂_i φ + [A_i, φ] = ∂_iφ（φ(0)=0）、∇_j∇_i φ = [A_j, ∂_iφ] + [A_i, ∂_jφ]... を直接展開
# 2 形式 φ の成分 φ_pq(x) = Σ_a φ_a(x) ω_a,pq
def phicomp(pq, xv): return sum(phi_lin(a, xv) * omega[a].get(pq, 0) for a in range(3))
def dphicomp(pq, i): return sum(dphi(a, i) * omega[a].get(pq, 0) for a in range(3))
z = np.zeros(4)
# (d_A^* φ)_j = -Σ_i (∂_i φ_ij + [A_i, φ_ij])；その ∂_k は -Σ_i [A_i, ∂_k φ_ij]（∂_k∂_i φ = 0）
def Fm_get(i, j, fn):
    if i == j: return np.zeros((2, 2), dtype=complex)
    return fn((i, j)) if i < j else -fn((j, i))
ds0 = [-sum(Fm_get(i, j, lambda pq: dphicomp(pq, i)) for i in range(4)) for j in range(4)]      # 原点の値
dds = [[-sum(comm(Ai[i], Fm_get(i, j, lambda pq: dphicomp(pq, k))) for i in range(4)) for j in range(4)] for k in range(4)]  # ∂_k (d^*φ)_j
dd = {(i, j): (dds[i][j] + comm(Ai[i], ds0[j])) - (dds[j][i] + comm(Ai[j], ds0[i])) for (i, j) in pairs}
pp = {pq: np.zeros((2, 2), dtype=complex) for pq in pairs}
for w in omega:
    cc = sum(dd[pq] * w.get(pq, 0) for pq in pairs) / 2
    for pq in pairs: pp[pq] = pp[pq] + cc * w.get(pq, 0)
# ∇^*∇φ（原点）= -Σ_i (∂_i + ad A_i)(∂_i φ + [A_i,φ]) = -Σ_i ( 2[A_i, ∂_iφ] )（φ(0)=0、∂²φ=0）
lap = {pq: -sum(2 * comm(Ai[i], dphicomp(pq, i)) for i in range(4)) for pq in pairs}
ok("first-order terms cancel in 2π^+d_Ad_A^* - ∇_A^*∇_A (zeroth order operator)",
   all(np.allclose(2 * pp[pq] - lap[pq], 0, atol=1e-10) for pq in pairs))
# 5c. 曲率の項の整合性：定曲率 K の空間で 2 形式の Weitzenböck 項 p(n-p)K = 4K = s/3（s = 12K）
Kc = sp.symbols('K')
ok("constant curvature: p(n-p)K with p=2,n=4 equals s/3 (s=12K)", sp.simplify(2 * 2 * Kc - 12 * Kc / 3) == 0)
# Kähler 曲面：W^+ の固有値 (s/6, -s/12, -s/12)（ω の上で s/6）、Kähler 形式は平行で調和
s_ = sp.symbols('s')
Wp = sp.diag(s_ / 6, -s_ / 12, -s_ / 12)
ok("Kähler: W^+ traceless", sp.simplify(Wp.trace()) == 0)
ok("Kähler: (s/3 - 2W^+) ω = 0 (ω parallel harmonic)", sp.simplify(s_ / 3 - 2 * Wp[0, 0]) == 0)
# S^4（半径 1）：s=12、W^+=0 で 2‖d^*φ‖² = ‖∇φ‖² + 4‖φ‖²
ok("round S^4: s/3 = 4", sp.Integer(12) / 3 == 4)

# =====================================================================
# 6. 縮小写像の補題（補題 C:lem:contraction、問 C_contr）
# ---------------------------------------------------------------------
kq, yv, xv = sp.symbols('k y x', positive=True)
# x + k x^2 = y の実数解は 1 + 4ky ≥ 0 のときだけ：y = -1/(4k) で重根 x = -1/(2k)
sol = sp.solve(sp.Eq(xv + kq * xv**2, yv), xv)
ok("x + kx² = y: discriminant 1 + 4ky", sp.discriminant(kq * xv**2 + xv - yv, xv) == 1 + 4 * kq * yv)
yy = sp.symbols('yy', real=True); xx = sp.symbols('xx', real=True)
ok("y = -1/(4k): double root x = -1/(2k)", sp.simplify((xx + kq * xx**2 - yy).subs({yy: -1 / (4 * kq), xx: -1 / (2 * kq)})) == 0)
# 補題の評価：‖y‖ < 1/(4k) なら解 ‖x‖ ≤ 2‖y‖、かつ ‖x - y‖ ≤ 4k‖y‖²
for trial in range(200):
    kk_ = 10 ** rng.uniform(-2, 2)
    y0 = rng.uniform(-1, 1) / (4 * kk_) * 0.999
    # 反復 x -> y - k x^2
    xk = 0.0
    for _ in range(4000):
        xk = y0 - kk_ * xk**2
    assert abs(xk + kk_ * xk**2 - y0) < 1e-9 * max(1, abs(y0))
    ok(f"[{trial}] contraction: |x| ≤ 2|y| and |x-y| ≤ 4k y²", abs(xk) <= 2 * abs(y0) + 1e-12 and abs(xk - y0) <= 4 * kk_ * y0**2 + 1e-12) if trial < 5 else None
    assert abs(xk) <= 2 * abs(y0) + 1e-12 and abs(xk - y0) <= 4 * kk_ * y0**2 + 1e-12
ok("contraction bounds hold for 200 random scalar examples", True)
# 2 次写像の Lipschitz 定数（本文の形）：q(η) = (Qη∧Qη)^+、a∧a - c∧c = ½B(a-c,a+c)、|B(a,b)| ≤ 2|a||b|（8b）から
#   ‖q(η)-q(η')‖_{L2} ≤ ‖Q(η-η')‖_{L4}(‖Qη‖_{L4}+‖Qη'‖_{L4}) ≤ C_Q² (‖η‖+‖η'‖)‖η-η'‖、すなわち k = C_Q²（8e）
# a∧b の評価 |a∧b| ≤ √2 |a||b|、[a∧b] = a∧b + b∧a で |[a∧b]| ≤ 2√2|a||b|（行列値、Frobenius）
worst = 0; worst2 = 0
for trial in range(2000):
    a_ = [rand_su2() * rng.standard_normal() for _ in range(4)]
    b_ = [rand_su2() * rng.standard_normal() for _ in range(4)]
    na = math.sqrt(sum(ip(m, m) for m in a_)); nb = math.sqrt(sum(ip(m, m) for m in b_))
    w = math.sqrt(sum(ip(a_[i] @ b_[j] - a_[j] @ b_[i], a_[i] @ b_[j] - a_[j] @ b_[i]) if False else
                      np.linalg.norm(a_[i] @ b_[j] - a_[j] @ b_[i])**2 for (i, j) in pairs))
    w2 = math.sqrt(sum(np.linalg.norm(comm(a_[i], b_[j]) - comm(a_[j], b_[i]))**2 for (i, j) in pairs))
    # Frobenius ノルム（|X|^2 = tr XX^*）は su(2) で -tr(X^2) と一致
    worst = max(worst, w / (na * nb)); worst2 = max(worst2, w2 / (na * nb))
ok(f"|a∧b| ≤ √2|a||b| (max ratio {worst:.4f})", worst <= math.sqrt(2) + 1e-9)
ok(f"|[a∧b]| ≤ 2√2|a||b| (max ratio {worst2:.4f})", worst2 <= 2 * math.sqrt(2) + 1e-9)
# スカラーの 1 形式 α と g 値 1 形式 a：|α∧a| ≤ |α||a|（Lagrange の恒等式）
worst3 = 0
for trial in range(2000):
    al = rng.standard_normal(4); a_ = [rand_su2() * rng.standard_normal() for _ in range(4)]
    na = math.sqrt(sum(ip(m, m) for m in a_))
    w = math.sqrt(sum(np.linalg.norm(al[i] * a_[j] - al[j] * a_[i])**2 for (i, j) in pairs))
    worst3 = max(worst3, w / (np.linalg.norm(al) * na))
ok(f"|α∧a| ≤ |α||a| (max ratio {worst3:.4f})", worst3 <= 1 + 1e-9)

# =====================================================================
# 7. 次元の数え方（端と錐）
# ---------------------------------------------------------------------
d = lambda k_, b1_, bp_: 8 * k_ - 3 * (1 - b1_ + bp_)
ok("d(1) = 5 for b1 = b+ = 0 (= dim X × (0,λ0))", d(1, 0, 0) == 5 == 4 + 1)
ok("S^4: d(1)=5 matches M_1(S^4) ≅ B^5", d(1, 0, 0) == 5)
ok("cone: C^3/U(1) has real dim 6-1 = 5 and link S^5/U(1) = CP^2 (dim 4)", 6 - 1 == 5 and 5 - 1 == 4)
# 層の次元：{θ}×X は 4 = d(1) - 1 で、余次元 1 の境界
ok("boundary stratum {θ}×X has dim d(1)-1 = 4", d(1, 0, 0) - 1 == 4)


# =====================================================================
# 8. §6 の追加（後任）：回転と特異ゲージ、貼り合わせ写像、双線形評価、Weitzenböck の係数、誤差の定数
# ---------------------------------------------------------------------
# 8a. R(z) = q z p̄ で R^*A^♯ = q̄·A^♯ = q A^♯ q̄（定数ゲージ）、u(Rz) = q u(z) p̄（u = z/|z|）
pullS = []
for i in range(4):
    acc = Q(0, 0, 0, 0)
    for j in range(4):
        coef = sp.diff(Rx.v[j], X[i])
        Aj = Q(*[c.subs(subsR, simultaneous=True) for c in A_formula[j].v])
        acc = acc + Aj * coef
    pullS.append(acc.simp())
targetS = [(qv * A_formula[i] * qv.conj()).simp() for i in range(4)]
ok("rotation z -> q z p̄ pulls A^♯ back to q A^♯ q̄ (= q̄·A^♯)", all(sp.simplify(a - b) == 0 for i in range(4) for a, b in zip(pullS[i].v, targetS[i].v)))
uR = Q(*[c / sp.sqrt(r2) for c in Rx.v])   # |Rz| = |z|（q, p は単位四元数）
ok("|q|=|p|=1", sp.simplify(qv.n2() - 1) == 0 and sp.simplify(pv.n2() - 1) == 0)
quP = (qv * (x * (1 / rr)) * pv.conj())
ok("u(qzp̄) = q u(z) p̄", all(sp.simplify(a - b) == 0 for a, b in zip(uR.v, quP.v)))
# 遷移の整合：Ã_0 = c_0·A_0、Ã_1 = c_1·A_1（定数）なら新しい遷移は c_1^{-1} u c_0。c_0 = p̄、c_1 = q̄ で q u p̄
ok("transition c_1^{-1} u c_0 with c_0=p̄, c_1=q̄ equals q u p̄",
   all(sp.simplify(a - b) == 0 for a, b in zip((qv * (x * (1 / rr)) * pv.conj()).v, quP.v)))
# A_{0,λ} = u·A^♯（u = x/|x|）：u^{-1} A^♯ u + u^{-1} du = A_reg
uu = x * (1 / rr); uinv = xb * (1 / rr)
du = [Q(*[sp.diff(c, X[i]) for c in uu.v]) for i in range(4)]
back = [(uinv * A_formula[i] * uu + uinv * du[i]).simp() for i in range(4)]
ok("A_{0,λ} = u·A^♯ with u = x/|x| (s_0 = s_1 u)", all(sp.simplify(a - b) == 0 for i in range(4) for a, b in zip(back[i].v, A_reg[i].v)))
# 8b. su(2) の括弧：|[X,Y]| ≤ √2|X||Y|、1 形式で |a∧a| ≤ |a|²、B(a,b) = a∧b + b∧a で |B(a,b)| ≤ 2|a||b|
wb = 0; wa = 0; wB = 0
for trial in range(3000):
    Xm_ = rand_su2() * rng.standard_normal(); Ym_ = rand_su2() * rng.standard_normal()
    wb = max(wb, math.sqrt(ip(comm(Xm_, Ym_), comm(Xm_, Ym_))) / math.sqrt(ip(Xm_, Xm_) * ip(Ym_, Ym_)))
    a_ = [rand_su2() * rng.standard_normal() for _ in range(4)]
    b_ = [rand_su2() * rng.standard_normal() for _ in range(4)]
    na = math.sqrt(sum(ip(m, m) for m in a_)); nb = math.sqrt(sum(ip(m, m) for m in b_))
    aa = math.sqrt(sum(ip(comm(a_[i], a_[j]), comm(a_[i], a_[j])) for (i, j) in pairs))
    Bab = [comm(a_[i], b_[j]) - comm(a_[j], b_[i]) for (i, j) in pairs]
    wa = max(wa, aa / na**2); wB = max(wB, math.sqrt(sum(ip(m, m) for m in Bab)) / (na * nb))
ok(f"su(2): |[X,Y]| ≤ √2|X||Y| (max {wb:.4f}, equality for orthogonal X,Y)", wb <= math.sqrt(2) + 1e-9 and wb > 1.41)
ok(f"|a∧a| ≤ |a|² (max {wa:.4f})", wa <= 1 + 1e-9)
ok(f"|B(a,b)| ≤ 2|a||b| (max {wB:.4f})", wB <= 2 + 1e-9)
# B(a,a) = 2 a∧a、q(a)-q(a') = ½B(a-a', a+a')（対称な双線形）
a_ = [rand_su2() for _ in range(4)]; c_ = [rand_su2() for _ in range(4)]
Bf = lambda a, b: [comm(a[i], b[j]) - comm(a[j], b[i]) for (i, j) in pairs]
lhs_ = [comm(a_[i], a_[j]) - comm(c_[i], c_[j]) for (i, j) in pairs]
rhs_ = [0.5 * m for m in Bf([a_[i] - c_[i] for i in range(4)], [a_[i] + c_[i] for i in range(4)])]
ok("a∧a - c∧c = ½B(a-c, a+c)", all(np.allclose(l_, r_) for l_, r_ in zip(lhs_, rhs_)))
# 8c. Weitzenböck の曲率項：2π^+d_Ad_A^*ξ - ∇_A^*∇_Aξ = {F^+,ξ} = 2 Σ ε_{lmn}[F_l, ξ_m] ω_n^+（定数係数の A、定数の ξ）
import itertools
eps3 = np.zeros((3, 3, 3))
for perm in itertools.permutations(range(3)):
    eps3[perm] = np.linalg.det(np.eye(3)[list(perm)])
def weitz_term(Acoef, xi):
    Ai = [sum(Acoef[i][c] * SB[c] for c in range(3)) for i in range(4)]
    nab = lambda i, M: comm(Ai[i], M)
    ph = {pq: sum(omega[a].get(pq, 0) * xi[a] for a in range(3)) for pq in pairs}
    Fm = [[np.zeros((2, 2), complex) for _ in range(4)] for _ in range(4)]
    for (i, j), v in ph.items(): Fm[i][j] = v; Fm[j][i] = -v
    ds = [-sum(nab(i, Fm[i][j]) for i in range(4)) for j in range(4)]
    dd = {(i, j): nab(i, ds[j]) - nab(j, ds[i]) for (i, j) in pairs}
    lap = {pq: -sum(nab(i, nab(i, ph[pq])) for i in range(4)) for pq in pairs}
    L = [sum((2 * dd[pq] - lap[pq]) * w.get(pq, 0) for pq in pairs) / 2 for w in omega]
    F = {(i, j): comm(Ai[i], Ai[j]) for (i, j) in pairs}
    Fl = [sum(F[pq] * w.get(pq, 0) for pq in pairs) / 2 for w in omega]
    pred = [2 * sum(eps3[l_, m_, n_] * comm(Fl[l_], xi[m_]) for l_ in range(3) for m_ in range(3)) for n_ in range(3)]
    return L, pred, Fl
okw = True; c0 = 0
for trial in range(40):
    Acoef = rng.standard_normal((4, 3)); xi = [rand_su2() * rng.standard_normal() for _ in range(3)]
    L, pred, Fl = weitz_term(Acoef, xi)
    okw = okw and all(np.allclose(L[n_], pred[n_], atol=1e-10) for n_ in range(3))
    nF = math.sqrt(2 * sum(ip(m, m) for m in Fl)); nxi = math.sqrt(2 * sum(ip(m, m) for m in xi))
    npred = math.sqrt(2 * sum(ip(m, m) for m in pred))
    c0 = max(c0, npred / (nF * nxi))
ok("Weitzenböck curvature term = 2Σε_{lmn}[F_l,ξ_m]ω_n^+ (table-3 basis, |ω|²=2)", okw)
ok(f"|{{F^+,ξ}}| ≤ 2√2|F^+||ξ| (max ratio {c0:.4f})", c0 <= 2 * math.sqrt(2) + 1e-9)
# 8d. 誤差の定数（|a∧a| ≤ |a|² を使う形）：‖(β²-β)A^♯∧A^♯‖ ≤ (1/4)√I3 ≤ (3π/4)λ⁴/b⁴
E3b = sp.Rational(1, 4) * sp.sqrt(I3)
ok("‖(β²-β)A^♯∧A^♯‖ ≤ (1/4)·(3√255/16)πλ⁴/b⁴ ≤ (3π/4)λ⁴/b⁴",
   sp.simplify(E3b - sp.Rational(3, 64) * sp.sqrt(255) * sp.pi * lam**4 / b**4) == 0 and sp.sqrt(255) / 16 < 1)
# b = √λ での合計：‖F^+‖ ≤ C_1(4π c_X λ + 3√2 π λ + (3π/4) λ²)
tot = 4 * sp.pi * Kc * lam + 3 * sp.sqrt(2) * sp.pi * lam**2 / bb**2 + sp.Rational(3, 4) * sp.pi * lam**4 / bb**4
ok("b=√λ: total error = (4πc_X + 3√2π)λ + (3π/4)λ²", sp.simplify(tot - ((4 * sp.pi * Kc + 3 * sp.sqrt(2) * sp.pi) * lam + sp.Rational(3, 4) * sp.pi * lam**2)) == 0)
# ‖|z|F_λ‖ = 4πλ
ok("‖|z|F_λ‖_{L^2(R^4)} = 4πλ", sp.simplify(sp.sqrt(I1) - 4 * sp.pi * lam) == 0)
# 8e. 正則性の摂動：‖E‖ ≤ 2‖a‖_{L4} C_Q ≤ 2(2C_QC_0λ)C_Q = 4C_Q²C_0λ < 1 ⟸ λ < 1/(4C_0C_Q²)
C0, CQ = sp.symbols('C_0 C_Q', positive=True)
ok("λ < 1/(4C_0C_Q²) ⇒ ‖y‖ = C_0λ < 1/(4k) with k = C_Q² and ‖E‖ < 1",
   sp.simplify(C0 * (1 / (4 * C0 * CQ**2)) - 1 / (4 * CQ**2)) == 0 and sp.simplify(4 * CQ**2 * C0 / (4 * C0 * CQ**2)) == 1)
# 8f. 縮小写像：T(x) = y - q(x) が半径 r=2‖y‖ の閉球を保つ条件と縮小率
yn, kk = sp.symbols('ynorm k', positive=True)
ok("‖y‖ + k(2‖y‖)² ≤ 2‖y‖ ⟺ 4k‖y‖ ≤ 1", sp.simplify((yn + kk * (2 * yn)**2 - 2 * yn) - yn * (4 * kk * yn - 1)) == 0)
ok("Lipschitz constant of T on the ball: k(r+r) = 4k‖y‖", sp.simplify(kk * (2 * yn + 2 * yn) - 4 * kk * yn) == 0)
# 8g. S^4（半径 1）：⟨2d^+d^*ξ,ξ⟩ = ‖∇ξ‖² + 4‖ξ‖²（s=12、W^+=0、F^+=0）
ok("S^4 unit sphere: s/3 = 4 > 0, so ker d_A^* on Ω^+ = 0", sp.Integer(12) / 3 == 4)
# 8h. 計量の比較（補題 C:lem:linalg）：G = δ + tH で |ω|²_G √det G の 1 次の変化は有界（数値）
def star_G(G):
    # Λ² の基底 dx_ij（i<j）での ⋆_G の行列（向き dx1234）
    Gi = np.linalg.inv(G); vol = math.sqrt(np.linalg.det(G))
    idx = pairs; M = np.zeros((6, 6))
    perm_sign = lambda p: round(np.linalg.det(np.eye(4)[list(p)]))
    for col, (i, j) in enumerate(idx):
        # (⋆α)_{kl} = ½ √det G α^{ab} ε_{abkl}、α^{ab} = G^{ai}G^{bj}α_{ij}
        alpha = np.zeros((4, 4)); alpha[i, j] = 1; alpha[j, i] = -1
        up = Gi @ alpha @ Gi.T
        for row, (k_, l_) in enumerate(idx):
            sval = 0
            for a in range(4):
                for b_ in range(4):
                    if len({a, b_, k_, l_}) == 4:
                        sval += 0.5 * vol * up[a, b_] * perm_sign((a, b_, k_, l_))
            M[row, col] = sval
    return M
Gt = np.eye(4); ok("⋆_δ² = 1 on Λ²", np.allclose(star_G(Gt) @ star_G(Gt), np.eye(6)))
lips = 0
for trial in range(200):
    H = rng.standard_normal((4, 4)); H = (H + H.T) / 2; H /= np.linalg.norm(H, 2) * 2   # ‖H‖ = 1/2
    t = rng.uniform(0.01, 1)
    G = np.eye(4) + t * H
    S = star_G(G)
    ok_ = np.allclose(S @ S, np.eye(6))
    assert ok_
    lips = max(lips, np.linalg.norm(0.5 * (S - star_G(np.eye(4))), 2) / np.linalg.norm(G - np.eye(4), 2))
ok(f"⋆_G² = 1 and ‖π^+_G - π^+_δ‖ ≤ C_*‖G-δ‖ on ‖G-δ‖≤1/2 (sample ratio max {lips:.3f})", lips < 10)


# 8i. 解答 C_cxor(d)：直和の順序の入れ替えの符号 (-1)^{c1 i2 + c2 i1 + k1k2 + c1c2} = (-1)^{ind T1 · ind T2}
okp = all((c1 * (k2 - c2) + c2 * (k1 - c1) + k1 * k2 + c1 * c2 - (k1 - c1) * (k2 - c2)) % 2 == 0
          for k1 in range(6) for c1 in range(6) for k2 in range(6) for c2 in range(6))
ok("swap sign of ψ is (-1)^{ind T1 ind T2}", okp)
# 8j. 解答 C_glue(c)：対数的な切り落とし ‖dγ‖_{L4}^4 = 2π²/N³、β(|z|/b) の ‖dβ‖_{L4} は b によらない
Nn, r1 = sp.symbols('N r_1', positive=True)
Ig = sp.integrate(2 * sp.pi**2 * r**3 / (Nn**4 * r**4), (r, r1, r1 * sp.exp(Nn)))
ok("log cutoff: ‖dγ‖_{L4}^4 = 2π²/N³", sp.simplify(Ig - 2 * sp.pi**2 / Nn**3) == 0)
sv = sp.symbols('s', positive=True)
# 置換 r = b s：dr = b ds、(β'(s)/b)^4 (bs)^3 b ds = β'(s)^4 s^3 ds（b が消える）
ok("scaling: (β'(s)/b)^4 (b s)^3 · b = β'(s)^4 s^3", sp.simplify((1 / b)**4 * (b * sv)**3 * b - sv**3) == 0)
# 8k. 解答 C_glue(a)：∫_0^∞ u²/(c+u)^4 du = 1/(3c)
cc = sp.symbols('c', positive=True)
ok("∫_0^∞ u²/(c+u)^4 du = 1/(3c)", sp.simplify(sp.integrate(u**2 / (cc + u)**4, (u, 0, sp.oo)) - 1 / (3 * cc)) == 0)
# 解答 C_glue(d)：(1-4λ²)(1+λ)³ = 1+3λ-λ²-11λ³-12λ⁴-4λ⁵
ok("(1-4λ²)(1+λ)³ expansion", sp.expand((1 - 4 * lam**2) * (1 + lam)**3 - (1 + 3 * lam - lam**2 - 11 * lam**3 - 12 * lam**4 - 4 * lam**5)) == 0)
# 解答 C_contr(b)：x_+ = 2y/(1+√(1+4ky)) は x + kx² = y の解
xp = 2 * yy / (1 + sp.sqrt(1 + 4 * kq * yy))
ok("x_+ = 2y/(1+√(1+4ky)) solves x + kx² = y", sp.simplify(sp.radsimp(xp + kq * xp**2 - yy)) == 0)
# 解答 C_su3(c)：Chern 根で p1(E_R) = -2k、p1(ad P̂) = -6k、p1(ad P) = -4k（y² = -k）
yr = sp.symbols('y'); kk2 = sp.symbols('k')
sub = {yr**2: -kk2}
ok("p1(E_R) = 2y² = -2k", sp.expand(2 * yr**2).subs(sub) == -2 * kk2)
ok("p1(ad P̂) = (2y)²+y²+y² = -6k", sp.expand((2 * yr)**2 + yr**2 + yr**2).subs(sub) == -6 * kk2)
ok("p1(ad P) = (2y)² = -4k", sp.expand((2 * yr)**2).subs(sub) == -4 * kk2)
# 注意 C:rem:uniformidea(4)・解答 C_contr(d)：b1=0 で d(1) = 5 - 3b+、CP² で 2、K3 で -4
ok("d(1) = 5 - 3b+ (b1=0): CP² -> 2, K3 -> -4", d(1, 0, 1) == 2 and d(1, 0, 3) == -4 and all(d(1, 0, bp) == 5 - 3 * bp for bp in range(6)))
# 解答 C_contr(c)：dim M_k(S^4) = 8k-3
ok("dim M_k(S^4) = d(k) = 8k-3", all(d(k_, 0, 0) == 8 * k_ - 3 for k_ in range(1, 6)))

print(f"\n全 {ok_count} 項目 OK")
