# 検算（担当 B：§3 シンボルと振動積分、§4 記号計算と有界性）。fractions / numpy のみ。
# 実行: python3 check_B.py
from fractions import Fraction as Fr
from itertools import product
from math import factorial, ceil, floor
import numpy as np

rng = np.random.default_rng(20261212)
ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(("OK  " if ok else "NG  ") + name)


# ---------------------------------------------------------------
# 0. Gauss 有理数 a+bi（a,b ∈ Q）と、x, ξ の多項式（係数 Gauss 有理数）
#    多項式は {(xexp, xiexp): (re, im)} の辞書。D_j = -i ∂_j。
# ---------------------------------------------------------------
def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


ZERO = (Fr(0), Fr(0))
MINUS_I = (Fr(0), Fr(-1))


def padd(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = cadd(r.get(k, ZERO), v)
    return {k: v for k, v in r.items() if v != ZERO}


def pscale(p, c):
    return {k: cmul(v, c) for k, v in p.items() if cmul(v, c) != ZERO}


def pmul(p, q):
    r = {}
    for (kx, kxi), v in p.items():
        for (lx, lxi), w in q.items():
            key = (tuple(a + b for a, b in zip(kx, lx)), tuple(a + b for a, b in zip(kxi, lxi)))
            r[key] = cadd(r.get(key, ZERO), cmul(v, w))
    return {k: v for k, v in r.items() if v != ZERO}


def pdiff(p, var, j):
    """var='x' または 'xi' の j 番目の変数で偏微分（∂）。"""
    r = {}
    for (kx, kxi), v in p.items():
        e = list(kx if var == 'x' else kxi)
        if e[j] == 0:
            continue
        c = e[j]
        e[j] -= 1
        key = (tuple(e), kxi) if var == 'x' else (kx, tuple(e))
        r[key] = cadd(r.get(key, ZERO), (v[0] * c, v[1] * c))
    return {k: v for k, v in r.items() if v != ZERO}


def pD(p, var, alpha):
    """D^alpha = (-i ∂)^alpha。"""
    for j, a in enumerate(alpha):
        for _ in range(a):
            p = pscale(pdiff(p, var, j), MINUS_I)
    return p


def pdel(p, var, alpha):
    for j, a in enumerate(alpha):
        for _ in range(a):
            p = pdiff(p, var, j)
    return p


def pconj(p):
    return {k: (v[0], -v[1]) for k, v in p.items()}


def multi_indices(n, maxdeg):
    return [a for a in product(range(maxdeg + 1), repeat=n) if sum(a) <= maxdeg]


def afact(a):
    r = 1
    for t in a:
        r *= factorial(t)
    return r


def apply_op(p, u, n):
    """全シンボル p(x,ξ)=Σ c_α(x) ξ^α の微分作用素 Σ c_α(x) D^α を x の多項式 u に作用させる。"""
    r = {}
    for (kx, kxi), v in p.items():
        coef = {(kx, (0,) * n): v}
        r = padd(r, pmul(coef, pD(u, 'x', kxi)))
    return r


def sharp(a, b, n, deg):
    """a#b = Σ_{|γ|≤deg} (1/γ!) ∂_ξ^γ a · D_x^γ b（a は ξ について deg 次以下）。"""
    r = {}
    for g in multi_indices(n, deg):
        t = pmul(pdel(a, 'xi', g), pD(b, 'x', g))
        r = padd(r, pscale(t, (Fr(1, afact(g)), Fr(0))))
    return r


def star(a, n, deg):
    """a* = Σ (1/γ!) ∂_ξ^γ D_x^γ a†（スカラーなので † は複素共役）。"""
    ad = pconj(a)
    r = {}
    for g in multi_indices(n, deg):
        r = padd(r, pscale(pdel(pD(ad, 'x', g), 'xi', g), (Fr(1, afact(g)), Fr(0))))
    return r


def rand_poly(n, degx, degxi, terms):
    p = {}
    for _ in range(terms):
        kx = tuple(int(t) for t in rng.integers(0, degx + 1, n))
        kxi = tuple(int(t) for t in rng.integers(0, degxi + 1, n))
        if sum(kxi) > degxi:
            continue
        p[(kx, kxi)] = (Fr(int(rng.integers(-5, 6)), int(rng.integers(1, 4))),
                        Fr(int(rng.integers(-5, 6)), int(rng.integers(1, 4))))
    return {k: v for k, v in p.items() if v != ZERO}


def rand_xpoly(n, deg, terms):
    return {k: v for k, v in rand_poly(n, deg, 0, terms).items()}


# ---------------------------------------------------------------
# 1. 合成の公式 = Leibniz 則（微分作用素、厳密計算）
#    P(Q u) を直接計算したものと Op(p#q)u を比べる。
# ---------------------------------------------------------------
ok = True
for n in (1, 2):
    for trial in range(6):
        p = rand_poly(n, 3, 3, 6)
        q = rand_poly(n, 3, 2, 6)
        pq = sharp(p, q, n, 3)
        for _ in range(3):
            u = rand_xpoly(n, 6, 5)
            lhs = apply_op(p, apply_op(q, u, n), n)
            rhs = apply_op(pq, u, n)
            ok &= (lhs == rhs)
report("合成：P∘Q の作用 = Op(Σ(1/γ!)∂_ξ^γ p D_x^γ q) の作用（n=1,2、厳密）", ok)

# 1'. 符号の確認：D_j∘f = f D_j + (D_j f)（n=1, f=x^2）
n = 1
xi1 = {((0,), (1,)): (Fr(1), Fr(0))}
f = {((2,), (0,)): (Fr(1), Fr(0))}
lhs = sharp(xi1, f, n, 1)
rhs = padd(pmul(f, xi1), pD(f, 'x', (1,)))
report("符号：ξ#x^2 = x^2 ξ - 2i x（D∘x^2 = x^2 D + D(x^2)）", lhs == rhs and rhs[((1,), (0,))] == (Fr(0), Fr(-2)))

# ---------------------------------------------------------------
# 2. 随伴の公式 = 部分積分（形式的随伴 Σ D^α ∘ conj(a_α)）
# ---------------------------------------------------------------
ok = True
for n in (1, 2):
    for trial in range(6):
        p = rand_poly(n, 3, 3, 6)
        ps = star(p, n, 3)
        for _ in range(3):
            v = rand_xpoly(n, 6, 5)
            # 直接：Σ_α D^α( conj(a_α) v )
            lhs = {}
            for (kx, kxi), c in p.items():
                coef = {(kx, (0,) * n): (c[0], -c[1])}
                lhs = padd(lhs, pD(pmul(coef, v), 'x', kxi))
            rhs = apply_op(ps, v, n)
            ok &= (lhs == rhs)
report("随伴：Σ D^α(conj(a_α)v) = Op(Σ(1/γ!)∂_ξ^γ D_x^γ p†)v（n=1,2、厳密）", ok)

# 2'. 代数関係：(p#q)* = q*#p*、(p*)* = p（多項式、厳密）
ok = True
for n in (1, 2):
    for trial in range(4):
        p = rand_poly(n, 2, 2, 5)
        q = rand_poly(n, 2, 2, 5)
        ok &= star(sharp(p, q, n, 2), n, 4) == sharp(star(q, n, 2), star(p, n, 2), n, 2)
        ok &= star(star(p, n, 2), n, 2) == p
        r = rand_poly(n, 2, 2, 5)
        ok &= sharp(sharp(p, q, n, 2), r, n, 4) == sharp(p, sharp(q, r, n, 2), n, 2)
report("B:cor:algebra：(p#q)*=q*#p*、(p*)*=p、結合律（多項式、厳密）", ok)

# 2''. 交換子：p#q - q#p の最高次の部分 = -i{p,q} の最高次の部分
ok = True
for n in (1, 2):
    for trial in range(4):
        p = rand_poly(n, 2, 2, 5)
        q = rand_poly(n, 2, 2, 5)
        dp = max(sum(k[1]) for k in p)
        dq = max(sum(k[1]) for k in q)
        c = padd(sharp(p, q, n, 2), pscale(sharp(q, p, n, 2), (Fr(-1), Fr(0))))
        pb = {}
        for j in range(n):
            e = tuple(1 if i == j else 0 for i in range(n))
            pb = padd(pb, pmul(pdel(p, 'xi', e), pdel(q, 'x', e)))
            pb = padd(pb, pscale(pmul(pdel(p, 'x', e), pdel(q, 'xi', e)), (Fr(-1), Fr(0))))
        target = pscale(pb, MINUS_I)
        top = dp + dq - 1
        cut = lambda P: {k: v for k, v in P.items() if sum(k[1]) >= top}
        ok &= cut(c) == cut(target)
report("B:cor:comm：[Op(p),Op(q)] のシンボル ≡ -i{p,q}（最高次、厳密）", ok)

# ---------------------------------------------------------------
# 3. 問 B_leib(a) の二項係数の等式と、問 B_expo(a)：Σ(1/α!)∂^α g ζ^α = g(ξ+ζ)（多項式 g、厳密）
# ---------------------------------------------------------------
ok = True
for n in (1, 2):
    for trial in range(5):
        g = {((0,) * n, k[1]): v for k, v in rand_poly(n, 0, 4, 6).items()}
        zeta = [Fr(int(rng.integers(-3, 4)), int(rng.integers(1, 3))) for _ in range(n)]
        lhs = {}
        for a in multi_indices(n, 4):
            za = Fr(1)
            for z, t in zip(zeta, a):
                za *= z ** t
            lhs = padd(lhs, pscale(pdel(g, 'xi', a), (za / afact(a), Fr(0))))
        # g(ξ+ζ) を展開
        rhs = {}
        for (kx, kxi), v in g.items():
            term = {((0,) * n, (0,) * n): v}
            for j, e in enumerate(kxi):
                lin = {((0,) * n, tuple(1 if i == j else 0 for i in range(n))): (Fr(1), Fr(0)),
                       ((0,) * n, (0,) * n): (zeta[j], Fr(0))}
                for _ in range(e):
                    term = pmul(term, lin)
            rhs = padd(rhs, term)
        ok &= lhs == rhs
report("問 B_expo(b)：g#e_ζ の展開 = e_ζ × (g(ξ+ζ) の Taylor 展開)（多項式で厳密）", ok)

# ---------------------------------------------------------------
# 4. 形式的随伴の等式 (Pu,v)=(u,P*v) を数値積分で（n=1、u,v は多項式×Gauss）
# ---------------------------------------------------------------
xs = np.linspace(-12, 12, 24001)
dx = xs[1] - xs[0]


def ev_xpoly(P, x):
    s = np.zeros_like(x, dtype=complex)
    for (kx, kxi), v in P.items():
        s += (float(v[0]) + 1j * float(v[1])) * x ** kx[0]
    return s


def apply_num(P, f_derivs):
    """P=Σ c_k(x) ξ^k、f_derivs[k] = ∂^k f の値。D^k f = (-i)^k ∂^k f。"""
    s = 0
    for (kx, kxi), v in P.items():
        s = s + (float(v[0]) + 1j * float(v[1])) * xs ** kx[0] * (-1j) ** kxi[0] * f_derivs[kxi[0]]
    return s


def gauss_derivs(c0, K):
    """f(x) = e^{-x^2/2 + c0 x} の 0..K 階導関数（Hermite 型の漸化式）。"""
    f = np.exp(-xs ** 2 / 2 + c0 * xs)
    # f^{(k)} = H_k(x) f、H_{k+1} = H_k' + (c0 - x) H_k
    H = np.polynomial.Polynomial([1.0])
    out = []
    for k in range(K + 1):
        out.append(H(xs) * f)
        H = H.deriv() + np.polynomial.Polynomial([c0, -1.0]) * H
    return out


p = {((1,), (2,)): (Fr(1), Fr(2)), ((0,), (1,)): (Fr(3), Fr(-1)), ((2,), (0,)): (Fr(0), Fr(1))}
ps = star(p, 1, 2)
ud = gauss_derivs(0.3, 4)
vd = gauss_derivs(-0.2, 4)
lhs = np.sum(np.conj(vd[0]) * apply_num(p, ud)) * dx
rhs = np.sum(np.conj(apply_num(ps, vd)) * ud[0]) * dx
report("(Pu,v)=(u,P*v) を数値積分で（P = (1+2i)xD^2 + (3-i)D + i x^2）", abs(lhs - rhs) < 1e-9 * max(1, abs(lhs)))

# ---------------------------------------------------------------
# 5. 問 B_comm(a)：[Op(a),x]u = Op(D_ξ a)u（n=1、数値積分）
#    a(x,ξ) = cos(x)/(1+ξ^2) + sin(2x) ξ/(1+ξ^2)、u = e^{-x^2/2}
# ---------------------------------------------------------------
xi = np.linspace(-40, 40, 160001)
dxi = xi[1] - xi[0]
uh = np.sqrt(2 * np.pi) * np.exp(-xi ** 2 / 2)          # û
xuh = -1j * xi * np.sqrt(2 * np.pi) * np.exp(-xi ** 2 / 2)  # (x u)^ = -D_ξ û = i ∂_ξ û


def a_sym(x, k):
    return np.cos(x) / (1 + k ** 2) + np.sin(2 * x) * k / (1 + k ** 2)


def Dxi_a(x, k):
    d = np.cos(x) * (-2 * k) / (1 + k ** 2) ** 2 + np.sin(2 * x) * (1 - k ** 2) / (1 + k ** 2) ** 2
    return -1j * d


def Op_at(sym, x, fh):
    return np.sum(np.exp(1j * x * xi) * sym(x, xi) * fh) * dxi / (2 * np.pi)


ok = True
for x0 in (-1.3, 0.0, 0.7, 2.1):
    lhs = Op_at(a_sym, x0, xuh) - x0 * Op_at(a_sym, x0, uh)
    rhs = Op_at(Dxi_a, x0, uh)
    ok &= abs(lhs - rhs) < 1e-8
report("問 B_comm(a)：Op(a)(xu) - x Op(a)u = Op(D_ξ a)u（数値）", ok)

# ---------------------------------------------------------------
# 6. 問 B_expo(b)：g = <ξ>^m の Taylor 剰余 r_N ~ <ξ>^{m-N}（n=1）
# ---------------------------------------------------------------
def jp_derivs(s2, K, k):
    """(1+ξ^2)^{s2} の 0..K 階導関数：f^{(j)} = P_j(ξ)(1+ξ^2)^{s2-j}。"""
    P = np.polynomial.Polynomial([1.0])
    out = []
    for j in range(K + 1):
        out.append(P(k) * (1 + k ** 2) ** (s2 - j))
        P = P.deriv() * np.polynomial.Polynomial([1.0, 0.0, 1.0]) + 2 * (s2 - j) * np.polynomial.Polynomial([0.0, 1.0]) * P
    return out


ok = True
m, zeta = 1.5, 0.8
for N in (1, 2, 3, 4):
    ratios = []
    for k in (40.0, 80.0, 160.0):
        d = jp_derivs(m / 2, N, k)
        taylor = sum(d[j] * zeta ** j / factorial(j) for j in range(N))
        exact = (1 + (k + zeta) ** 2) ** (m / 2)
        rN = exact - taylor
        ratios.append(abs(rN) * (1 + k ** 2) ** ((N - m) / 2))
    bound = (1 / factorial(N)) * 2 ** abs(m - N) * zeta ** N * (1 + zeta ** 2) ** (abs(m - N) / 2)
    ok &= all(r > 0 for r in ratios) and max(ratios) / min(ratios) < 1.3
    # 剰余評価（|g|_N ≥ sup |g^{(N)}|<ξ>^{N-m} を数値で見積もって確認）
    kk = np.linspace(-200, 200, 40001)
    gN = np.max(np.abs(jp_derivs(m / 2, N, kk)[N]) * (1 + kk ** 2) ** ((N - m) / 2))
    ok &= max(ratios) <= bound * gN * 1.0001
report("問 B_expo(b)：<ξ+ζ>^m の Taylor 剰余は <ξ>^{m-N} の程度で、評価式以下", ok)

# ---------------------------------------------------------------
# 7. 問 B_norm(c)：c = e^{ix} g(ξ) の随伴は e^{-ix} conj(g(ξ-1))（n=1、数値積分）
#    (Op(c)u, v) と (u, Op(d)v) を Fourier 側で直接計算
# ---------------------------------------------------------------
g = lambda k: (1 + 1j * k) / (1 + k ** 2)          # S^{-1} の元（複素数値）
uh = np.sqrt(2 * np.pi) * np.exp(-(xi - 0.4) ** 2 / 2)          # u = e^{0.4ix}e^{-x^2/2}
vh = np.sqrt(2 * np.pi) * np.exp(-(xi + 0.3) ** 2 / 2) * np.exp(-1j * 0.5 * xi)  # v は平行移動・変調
X = np.linspace(-15, 15, 6001)
dX = X[1] - X[0]


def Op_c(x):  # Op(c)u(x) = e^{ix} ∫ e^{ixξ} g(ξ) û(ξ) đξ
    return np.exp(1j * x) * np.sum(np.exp(1j * x * xi) * g(xi) * uh) * dxi / (2 * np.pi)


def Op_d(x):  # Op(d)v(x) = e^{-ix} ∫ e^{ixξ} conj(g(ξ-1)) v̂(ξ) đξ
    return np.exp(-1j * x) * np.sum(np.exp(1j * x * xi) * np.conj(g(xi - 1)) * vh) * dxi / (2 * np.pi)


def inv_ft(fh, x):
    return np.sum(np.exp(1j * x * xi) * fh) * dxi / (2 * np.pi)


xi_c = xi[::20]
uh_c = uh[::20]
vh_c = vh[::20]
dxi_c = dxi * 20
E = np.exp(1j * np.outer(X, xi_c))
u_x = E @ uh_c * dxi_c / (2 * np.pi)
v_x = E @ vh_c * dxi_c / (2 * np.pi)
Opc_x = np.exp(1j * X) * (E @ (g(xi_c) * uh_c)) * dxi_c / (2 * np.pi)
Opd_x = np.exp(-1j * X) * (E @ (np.conj(g(xi_c - 1)) * vh_c)) * dxi_c / (2 * np.pi)
lhs = np.sum(np.conj(v_x) * Opc_x) * dX
rhs = np.sum(np.conj(Opd_x) * u_x) * dX
report("問 B_norm(c)：(Op(e^{ix}g)u, v) = (u, Op(e^{-ix}conj g(ξ-1))v)（数値）", abs(lhs - rhs) < 1e-8 and abs(lhs) > 1e-3)

# ---------------------------------------------------------------
# 8. 問 B_norm(b)：‖Op(a)u‖ = √2 ‖u‖ > sup|a| ‖u‖（n=1、数値）
# ---------------------------------------------------------------
def bump(t):
    out = np.zeros_like(t)
    m_ = (t > 0) & (t < 1)
    out[m_] = np.exp(-1 / (t[m_] * (1 - t[m_])))
    return out


def g1(k):  # (-1/4,3/4) に台、[0,1/2] で 1 となる滑らかな関数（数値用に構成）
    def step(t):  # t<=0 で 0、t>=1 で 1
        a_ = np.where(t > 0, np.exp(-1 / np.maximum(t, 1e-300)), 0.0)
        b_ = np.where(t < 1, np.exp(-1 / np.maximum(1 - t, 1e-300)), 0.0)
        return a_ / (a_ + b_)
    return step((k + 0.25) / 0.25) * step((0.75 - k) / 0.25)


h = lambda k: bump(2 * k) * (1 + 0.5 * np.sin(7 * k))   # [0,1/2] に台
kk = np.linspace(-3, 3, 600001)
dk = kk[1] - kk[0]
uh = h(kk) + h(kk + 1)
amp_uh_0 = g1(kk) * uh               # Op(a)u の Fourier 側：g1(ξ)û(ξ) + [e^{ix} g1(ξ+1) û(ξ)] の平行移動
amp_uh_1 = np.interp(kk - 1, kk, g1(kk + 1) * uh, left=0, right=0)  # e^{ix} を掛けると ξ → ξ+1 の平行移動
OpU_hat = amp_uh_0 + amp_uh_1
norm_u = np.sqrt(np.sum(np.abs(uh) ** 2) * dk / (2 * np.pi))
norm_Au = np.sqrt(np.sum(np.abs(OpU_hat) ** 2) * dk / (2 * np.pi))
sup_a = np.max(np.abs(g1(kk)) + np.abs(g1(kk + 1)))  # 台が交わらないので |a| の上限
report("問 B_norm(b)：‖Op(a)u‖/‖u‖ = √2、sup|a| = 1（数値：%.6f, %.6f）" % (norm_Au / norm_u, sup_a),
       abs(norm_Au / norm_u - np.sqrt(2)) < 1e-6 and abs(sup_a - 1) < 1e-9
       and np.max(g1(kk) * g1(kk + 1)) == 0)

# ---------------------------------------------------------------
# 9. 振動積分：Os[h(y)] = h(0)、Os[η h(y)] = Os[D_y h] = -i h'(0)（n=1、Gauss 正則化）
#    ∫ φ(εη) e^{-iyη} đη = K_ε(y) = (ε√(2π))^{-1} e^{-y^2/(2ε^2)}（φ(t)=e^{-t^2/2}）
# ---------------------------------------------------------------
hfun = lambda y: np.cos(y) / (1 + y ** 2) + 0.3 * y
dh0 = 0.3
ys = np.linspace(-30, 30, 3000001)
dy = ys[1] - ys[0]
errs0, errs1 = [], []
for eps in (0.1, 0.03, 0.01):
    K = np.exp(-ys ** 2 / (2 * eps ** 2)) / (eps * np.sqrt(2 * np.pi))
    dK = -ys / eps ** 2 * K
    phi_y = np.exp(-(eps * ys) ** 2 / 2)
    val0 = np.sum(hfun(ys) * phi_y * K) * dy
    # ∫ η φ(εη) e^{-iyη} đη = i ∂_y K_ε(y)
    val1 = np.sum(hfun(ys) * phi_y * 1j * dK) * dy
    errs0.append(abs(val0 - hfun(np.array([0.0]))[0]))
    errs1.append(abs(val1 - (-1j * dh0)))
report("B:prop:osprop(c)(d)：Os[h(y)]→h(0)、Os[ηh(y)]→-ih'(0)（誤差 %.1e, %.1e）" % (errs0[-1], errs1[-1]),
       errs0[-1] < 1e-3 and errs1[-1] < 1e-3 and errs0[-1] < errs0[0] and errs1[-1] < errs1[0])

# ---------------------------------------------------------------
# 10. B:lem:L2neg：核の評価の定数（⟨z⟩^{2N} の係数和 = (1+n)^N）と κ の漸化式、K(n)
# ---------------------------------------------------------------
ok = True
for n in range(1, 7):
    N0 = n // 2 + 1
    ok &= (2 * N0 > n) and (2 * N0 <= n + 2)
    # (1+|z|^2)^N を単項式 z^{2α} で展開した係数の和
    s = sum(factorial(N0) // (factorial(j) * factorial(N0 - j)) * sum(
        factorial(j) // afact(a) for a in product(range(j + 1), repeat=n) if sum(a) == j)
        for j in range(N0 + 1))
    ok &= s == (1 + n) ** N0
report("B:lem:L2neg：⟨z⟩^{2N0} の係数和 = (1+n)^{N0}、n < 2N0 ≤ n+2（n=1..6）", ok)

ok = True
rows = []
for n in range(1, 13):
    j = 0
    while 2 ** j <= n:
        j += 1
    kap = n + 2
    for i in range(j - 1, -1, -1):
        kap = 2 * kap + 4 * n + 4 + 2 ** i
    Kn = 24 * n * n + 28 * n + 6
    ok &= kap < 2 ** j * (6 * n + 6) <= 12 * n * n + 12 * n
    ok &= 2 * kap + 4 * n + 7 <= 24 * n * n + 28 * n + 5 < Kn
    rows.append((n, kap, 2 * kap + 4 * n + 7, Kn))
report("B:thm:L2：κ_0 < 2^j(6n+6) ≤ 12n^2+12n、2κ_0+4n+7 < K(n)（n=1..12）", ok)
print("    (n, κ_0, 2κ_0+4n+7, K(n)) =", rows[:6])

# 第 2 段の添字：(e*-ē)#e は 2(k+n+1)+2n+5 = 2k+4n+7、ē#e-ēe は k+n+2, 2k+n+3
ok = True
for n in range(1, 7):
    for k in range(0, 50):
        adj_idx = 3 * 1 + 2 * (k + n + 1) + 2 * n + 2     # B:thm:adj(b)：N=1、m=0、k → k+n+1
        comp_b = 2 * k + n + 1 + 1                        # B:thm:comp(a)：m1=-1
        comp_r1 = (1 + k + n + 1, 2 * 1 + 2 * k + n + 1)  # B:thm:comp(c)：N=1、m1=0
        ok &= max(adj_idx, comp_b, *comp_r1) == 2 * k + 4 * n + 7
report("B:thm:L2 第 2 段：セミノルムの添字 2k+4n+7", ok)

# B:lem:L2half の添字：|a*|_{κ'+n+1} は |a|_{2(κ'+n+1)+2n+2+⌈|μ|⌉}
ok = True
for n in range(1, 6):
    for kp in range(0, 30):
        for mu in (-0.5, -1, -2, -3.5):
            idx_adj = 2 * (kp + n + 1) + 2 * n + 2 + ceil(abs(mu))
            idx_comp = 2 * kp + n + 1 + ceil(abs(mu))
            ok &= max(idx_adj, idx_comp) == 2 * kp + 4 * n + 4 + ceil(abs(mu))
report("B:lem:L2half：κ = 2κ'+4n+4+⌈|μ|⌉", ok)

print()
print("ALL OK" if ok_all else "SOME CHECK FAILED")
