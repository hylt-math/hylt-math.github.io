"""担当 A（§1〜§2）の検算。numpy と fractions だけを使う。"""
import itertools
import numpy as np
from fractions import Fraction as F
from math import factorial, comb, pi, sqrt

rng = np.random.default_rng(0)
ok = True


def check(name, cond):
    global ok
    print(("OK  " if cond else "NG  ") + name)
    ok = ok and bool(cond)


def jp(x):
    return np.sqrt(1 + np.asarray(x) ** 2)


def ft1(fun, xi, L=60.0, N=600001):
    """数値 Fourier 変換 \\int e^{-ix xi} f(x) dx（1 次元、台形公式）"""
    x = np.linspace(-L, L, N)
    fx = fun(x)
    return np.array([np.trapezoid(np.exp(-1j * x * k) * fx, x) for k in np.atleast_1d(xi)])


# ---------------- §2 Gauss 関数 ----------------
x = np.linspace(-40, 40, 400001)
check("∫ e^{-x^2/2} = sqrt(2π)", abs(np.trapezoid(np.exp(-x**2 / 2), x) - sqrt(2 * pi)) < 1e-10)
# 補題の証明 (i)：I^2/4 = ∫_0^∞ dt/(1+t^2) = π/2
t = np.linspace(0, 1e4, 2000001)
check("∫_0^∞ dt/(1+t^2) ≈ π/2", abs(np.trapezoid(1 / (1 + t**2), t) + 1e-4 - pi / 2) < 1e-6)
for eps in [0.5, 1.0, 3.0]:
    xi = np.array([0.0, 0.7, 2.3])
    num = ft1(lambda x: np.exp(-eps * x**2 / 2), xi)
    exact = np.sqrt(2 * pi / eps) * np.exp(-xi**2 / (2 * eps))
    check(f"F(e^(-eps x^2/2)), eps={eps}", np.allclose(num, exact, atol=1e-9))

# 反転公式の近似 J_eps：Gauss 核の積分が 1
for eps in [0.1, 0.01]:
    y = np.linspace(-20, 20, 400001)
    check(f"(2π eps)^(-1/2) ∫ e^{{-y^2/2eps}} = 1, eps={eps}",
          abs(np.trapezoid((2 * pi * eps) ** -0.5 * np.exp(-y**2 / (2 * eps)), y) - 1) < 1e-9)

# 畳み込み定理：u=e^{-x^2/2}, v=e^{-x^2}（n=1）
xi = np.array([0.0, 0.5, 1.7])
uh = np.sqrt(2 * pi) * np.exp(-xi**2 / 2)
vh = np.sqrt(pi) * np.exp(-xi**2 / 4)
# u*v は e^{-x^2/3} の定数倍：∫e^{-(x-y)^2/2 - y^2}dy = sqrt(2π/3) e^{-x^2/3}
conv = lambda x: np.sqrt(2 * pi / 3) * np.exp(-x**2 / 3)
check("F(u*v) = û v̂（Gauss）", np.allclose(ft1(conv, xi), uh * vh, atol=1e-8))
# F(uv) = (2π)^{-1} û*v̂：uv = e^{-3x^2/2}
uvh = np.sqrt(2 * pi / 3) * np.exp(-xi**2 / 6)
eta = np.linspace(-40, 40, 400001)
conv_hat = np.array([np.trapezoid(np.sqrt(2 * pi) * np.exp(-(k - eta)**2 / 2) * np.sqrt(pi) * np.exp(-eta**2 / 4), eta)
                     for k in xi]) / (2 * pi)
check("F(uv) = (2π)^{-1} û*v̂（Gauss）", np.allclose(conv_hat, uvh, atol=1e-10))

# Plancherel：∫|û|^2 dξ/2π = ∫|u|^2
u = lambda x: (1 + x) * np.exp(-x**2 / 2)
xi = np.linspace(-15, 15, 3001)
uh = ft1(u, xi, L=30, N=120001)
lhs = np.trapezoid(np.abs(uh) ** 2, xi) / (2 * pi)
rhs = np.trapezoid(np.abs(u(x)) ** 2, x)
check(f"Plancherel（{lhs:.8f} vs {rhs:.8f}）", abs(lhs - rhs) < 1e-6)

# ---------------- 補題 jp：jp^{2k} = Σ c_{k,α} x^{2α} ----------------
good = True
for n, k in [(2, 3), (3, 2), (1, 4)]:
    for _ in range(5):
        xs = [F(int(rng.integers(-9, 10)), int(rng.integers(1, 7))) for _ in range(n)]
        lhs = (1 + sum(v * v for v in xs)) ** k
        rhs = F(0)
        for al in itertools.product(range(k + 1), repeat=n):
            if sum(al) > k:
                continue
            c = F(factorial(k), factorial(k - sum(al)) * np.prod([factorial(a) for a in al]))
            term = c
            for v, a in zip(xs, al):
                term *= v ** (2 * a)
            rhs += term
        good &= (lhs == rhs)
check("<x>^{2k} = Σ k!/((k-|α|)! α!) x^{2α}（厳密）", good)

# ---------------- §1 Leibniz 則（補題 A:lem:leibniz）を Q(i) 係数の多項式で厳密に ----------------
class GQ:
    """Q(i) の元 a+bi（a,b は Fraction）"""
    def __init__(self, a, b=0):
        self.a, self.b = F(a), F(b)
    def __add__(self, o):
        o = o if isinstance(o, GQ) else GQ(o)
        return GQ(self.a + o.a, self.b + o.b)
    __radd__ = __add__
    def __mul__(self, o):
        o = o if isinstance(o, GQ) else GQ(o)
        return GQ(self.a * o.a - self.b * o.b, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__
    def __eq__(self, o):
        o = o if isinstance(o, GQ) else GQ(o)
        return self.a == o.a and self.b == o.b
    def iszero(self):
        return self.a == 0 and self.b == 0

I = GQ(0, 1)
MI = GQ(0, -1)


def padd(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, GQ(0)) + v
    return {k: v for k, v in r.items() if not v.iszero()}


def pmul(p, q):
    r = {}
    for (k1, v1), (k2, v2) in itertools.product(p.items(), q.items()):
        k = tuple(a + b for a, b in zip(k1, k2))
        r[k] = r.get(k, GQ(0)) + v1 * v2
    return {k: v for k, v in r.items() if not v.iszero()}


def pscale(p, c):
    return {k: v * c for k, v in p.items() if not (v * c).iszero()}


def pdiff(p, var):
    r = {}
    for k, v in p.items():
        if k[var] > 0:
            kk = list(k); kk[var] -= 1
            r[tuple(kk)] = r.get(tuple(kk), GQ(0)) + v * k[var]
    return {k: v for k, v in r.items() if not v.iszero()}


def peq(p, q):
    return padd(p, pscale(q, -1)) == {}

# 変数の並び：(x_1..x_n, ξ_1..ξ_n)
def randpoly(n, deg_x, deg_xi, nterms=4):
    p = {}
    for _ in range(nterms):
        k = tuple(int(rng.integers(0, deg_x + 1)) for _ in range(n)) + tuple(int(rng.integers(0, deg_xi + 1)) for _ in range(n))
        p[k] = p.get(k, GQ(0)) + GQ(int(rng.integers(-3, 4)), int(rng.integers(-3, 4)))
    return {k: v for k, v in p.items() if not v.iszero()}


def Dx(p, j):  # D_{x_j} = -i ∂_{x_j}
    return pscale(pdiff(p, j), MI)


good = True
for n in [1, 2]:
    for _ in range(6):
        # P = Σ_β a_β(x) D^β：全シンボル p(x,ξ)（ξ について次数 2 以下）
        p = randpoly(n, 2, 2)
        q = randpoly(n, 3, 2)
        # 左辺：e^{-ixξ} P(e^{ixξ} q) = Σ_β a_β(x) (ξ+D_x)^β q
        lhs = {}
        for k, v in p.items():
            beta = k[n:]
            term = q
            for j in range(n):
                for _ in range(beta[j]):
                    # (ξ_j + D_{x_j}) term
                    xi_j = {tuple(1 if i == n + j else 0 for i in range(2 * n)): GQ(1)}
                    term = padd(pmul(xi_j, term), Dx(term, j))
            ax = {tuple(list(k[:n]) + [0] * n): v}
            lhs = padd(lhs, pmul(ax, term))
        # 右辺：Σ_α (1/α!) ∂_ξ^α p D_x^α q
        rhs = {}
        for al in itertools.product(range(3), repeat=n):
            dp = p
            dq = q
            for j in range(n):
                for _ in range(al[j]):
                    dp = pdiff(dp, n + j)
                    dq = Dx(dq, j)
            c = F(1, int(np.prod([factorial(a) for a in al])))
            rhs = padd(rhs, pscale(pmul(dp, dq), GQ(c)))
        good &= peq(lhs, rhs)
check("補題 A:lem:leibniz：P Op(q) の全シンボル = Σ (1/α!) ∂_ξ^α p D_x^α q（厳密）", good)

# ---------------- §1 問 A_resolv ----------------
xi = np.array([0.0, 0.3, 1.0, 2.5])
num = ft1(lambda x: np.exp(-np.abs(x)), xi, L=60, N=1200001)
check("A_resolv(a): F(e^{-|x|}) = 2/(1+ξ^2)", np.allclose(num, 2 / (1 + xi**2), atol=1e-6))


def bump(x):
    out = np.zeros_like(x)
    m = np.abs(x) < 1
    out[m] = np.exp(-1 / (1 - x[m] ** 2))
    return out


xg = np.linspace(-30, 30, 60001)
h = xg[1] - xg[0]
fv = bump(xg)
uv = 0.5 * np.array([np.trapezoid(np.exp(-np.abs(xx - xg)) * fv, xg) for xx in xg[::4]])
xs = xg[::4]
hs = xs[1] - xs[0]
upp = (uv[2:] - 2 * uv[1:-1] + uv[:-2]) / hs**2
res = uv[1:-1] - upp - bump(xs[1:-1])
check(f"A_resolv(b): u - u'' = f（差分、最大誤差 {np.max(np.abs(res)):.1e}）", np.max(np.abs(res)) < 1e-4)
check("A_resolv(d): u > 0 everywhere（格子上）", np.min(uv) > 0)
# (c)：û = <ξ>^{-2} f̂
xi = np.array([0.0, 0.8, 2.0])
fh = np.array([np.trapezoid(np.exp(-1j * k * xg) * fv, xg) for k in xi])
uh = np.array([np.trapezoid(np.exp(-1j * k * xs) * uv, xs) for k in xi])
check("A_resolv(c): û = <ξ>^{-2} f̂", np.allclose(uh, fh / (1 + xi**2), atol=1e-6))

# ---------------- Peetre の不等式 ----------------
good = True
for s in [-3.5, -1, -0.3, 0.5, 2, 4.2]:
    for n in [1, 2, 3]:
        a = rng.normal(size=(2000, n)) * 5
        b = rng.normal(size=(2000, n)) * 5
        L = jp(np.linalg.norm(a + b, axis=1)) ** s
        R = 2 ** (abs(s) / 2) * jp(np.linalg.norm(a, axis=1)) ** s * jp(np.linalg.norm(b, axis=1)) ** abs(s)
        good &= np.all(L <= R * (1 + 1e-12))
check("Peetre：<ξ+η>^s ≤ 2^{|s|/2}<ξ>^s<η>^{|s|}（乱数）", good)
# A_peetre(b)：sup <ξ+η>^2/(<ξ>^2<η>^2) = 4/3（同じ向きで a,b の格子）
aa, bb = np.meshgrid(np.linspace(0, 5, 1001), np.linspace(0, 5, 1001))
ratio = (1 + (aa + bb) ** 2) / ((1 + aa**2) * (1 + bb**2))
check(f"A_peetre(b): sup = 4/3（格子 {ratio.max():.6f}）", abs(ratio.max() - 4 / 3) < 1e-4 and ratio.max() <= 4 / 3 + 1e-12)
a0 = 1 / sqrt(2)
check("A_peetre(b): 等号 a=b=1/√2", abs((1 + (2 * a0) ** 2) / (1 + a0**2) ** 2 - 4 / 3) < 1e-14)
# 厳密：4(1+a^2)(1+b^2) - 3(1+(a+b)^2) - (1-2ab)^2 = (a-b)^2
good = True
for _ in range(20):
    a_, b_ = F(int(rng.integers(0, 20)), int(rng.integers(1, 9))), F(int(rng.integers(0, 20)), int(rng.integers(1, 9)))
    good &= 4 * (1 + a_**2) * (1 + b_**2) - 3 * (1 + (a_ + b_) ** 2) - (1 - 2 * a_ * b_) ** 2 == (a_ - b_) ** 2
check("A_peetre(b): 差 = (1-2ab)^2 + (a-b)^2（厳密）", good)

# ---------------- A_delta ----------------
xi = np.linspace(-1e5, 1e5, 4000001)
v = np.trapezoid(1 / (1 + xi**2), xi) / (2 * pi)
check(f"A_delta(a): ||δ||_{{-1}}^2 = 1/2（{v:.6f}）", abs(v - 0.5) < 1e-4)
# (c)：n=1, s=1 で sup|φ(0)|/||φ||_1 = C_{1,0} = sqrt(1/2)、極値は φ = e^{-|x|}/2
xi = np.linspace(-2e4, 2e4, 4000001)
phih = 1 / (1 + xi**2)
norm1 = np.sqrt(np.trapezoid((1 + xi**2) * phih**2, xi) / (2 * pi))
check("A_delta(c): φ=e^{-|x|}/2 で φ(0)/||φ||_1 = sqrt(1/2)", abs(0.5 / norm1 - sqrt(0.5)) < 1e-4)
# (b)：||e^{-|x|}||_s^2 = (2π)^{-1}∫4<ξ>^{2s-4}：s=0 で 1（= ∫e^{-2|x|}）、s=1 で 2
for s, val in [(0, 1.0), (1, 2.0)]:   # s=1：||u||^2+||u'||^2 = 1+1
    I_ = np.trapezoid(4 * (1 + xi**2) ** (s - 2), xi) / (2 * pi)
    check(f"A_delta(b): ||e^(-|x|)||_{s}^2 = {val}（{I_:.5f}）", abs(I_ - val) < 1e-4)

# ---------------- A_sign ----------------
for eps in [0.5, 1.3]:
    xi = np.array([0.4, 1.0, -2.0])
    num = ft1(lambda x: np.exp(-eps * np.abs(x)) * np.sign(x), xi, L=80, N=1600001)
    check(f"A_sign(a): eps={eps}", np.allclose(num, -2j * xi / (eps**2 + xi**2), atol=1e-6))
phi = lambda z: np.exp(-(z - 1) ** 2)
z = np.linspace(1e-9, 40, 4000001)
psi = (phi(z) - phi(-z)) / z
pv = np.trapezoid(psi, z)
for eps in [1e-2, 1e-3]:
    val = np.trapezoid(z**2 / (eps**2 + z**2) * psi, z)
    check(f"A_sign(b): 正則化の極限 → p.v.（eps={eps}, 差 {abs(val - pv):.1e}）", abs(val - pv) < 5 * eps)
# (d)：<ξ p.v.(1/ξ), φ> = ∫φ
check("A_sign(d): ∫_0^∞ (φ(ξ)+φ(-ξ)) dξ = ∫φ", abs(np.trapezoid(phi(z) + phi(-z), z) - sqrt(pi)) < 1e-6)

# ---------------- 掛け算の評価（命題 A:prop:multsob(a)）：n=1、Gauss ----------------
def sob_norm_gauss_prod(s, alpha):
    """u = e^{-alpha x^2/2} の ||u||_s（û = sqrt(2π/alpha) e^{-ξ^2/(2alpha)}）"""
    xi = np.linspace(-200, 200, 400001)
    uh = np.sqrt(2 * pi / alpha) * np.exp(-xi**2 / (2 * alpha))
    return np.sqrt(np.trapezoid(jp(xi) ** (2 * s) * uh**2, xi) / (2 * pi))


good = True
for s in [-2, -0.5, 1, 2.5]:
    a_f, a_u = 1.0, 0.3   # f = e^{-x^2/2}, u = e^{-0.3 x^2/2}, fu = e^{-1.3 x^2/2}
    zeta = np.linspace(-200, 200, 400001)
    fh = np.sqrt(2 * pi) * np.exp(-zeta**2 / 2)
    cs = (2 * pi) ** -1 * 2 ** (abs(s) / 2) * np.trapezoid(jp(zeta) ** abs(s) * fh, zeta)
    good &= sob_norm_gauss_prod(s, a_f + a_u) <= cs * sob_norm_gauss_prod(s, a_u)
check("命題 multsob(a)：||fu||_s ≤ c_s(f)||u||_s（Gauss）", good)

# ---------------- 補間の不等式 ----------------
good = True
for (r, s_, th) in [(-1, 2, 0.3), (0, 3, 0.5), (-2.5, 1, 0.8)]:
    tt = th * r + (1 - th) * s_
    for al in [0.2, 1.0, 5.0]:
        nt, nr, ns = (sob_norm_gauss_prod(q, al) for q in (tt, r, s_))
        good &= nt <= nr**th * ns ** (1 - th) * (1 + 1e-9)
        for eps in [0.1, 1, 10]:
            good &= nt <= eps * ns + eps ** (-(1 - th) / th) * nr + 1e-12
check("補間の不等式と ε 版（Gauss）", good)

# ---------------- トーラスとの比較（命題 A:prop:fourierseries）：n=1 ----------------
xg = np.linspace(-np.pi, np.pi, 200001)
uu = bump(xg / 2.0)   # 台は [-2,2] ⊂ (-π,π)
m = np.arange(-400, 401)
uhat_m = np.array([np.trapezoid(np.exp(-1j * k * xg) * uu, xg) for k in m])
a_u = uhat_m / (2 * pi)
xi = np.linspace(-400, 400, 80001)
uhat_xi = np.array([np.trapezoid(np.exp(-1j * k * xg) * uu, xg) for k in xi[::10]])
xi_s = xi[::10]
for s in [0, 1, -1, 2]:
    R = np.sqrt(np.trapezoid(jp(xi_s) ** (2 * s) * np.abs(uhat_xi) ** 2, xi_s) / (2 * pi))
    T = np.sqrt(2 * pi) * np.sqrt(np.sum(jp(m) ** (2 * s) * np.abs(a_u) ** 2))
    if s == 0:
        check(f"トーラス比較 s=0：(2π)^(1/2)||a_u|| = ||u||_L2（{T:.8f} vs {R:.8f}）", abs(T - R) < 1e-6)
    else:
        check(f"トーラス比較 s={s}：比 {T / R:.4f} は 1 に近い有界値", 0.5 < T / R < 2)

# ---------------- Rellich の反例（問 A_rellich） ----------------
xi = np.linspace(-30, 30, 600001)
G = jp(xi) ** 2 * np.exp(-xi**2)   # t=1、û = sqrt(2π) e^{-ξ^2/2} の |û|^2 の定数倍
vals = [abs(np.trapezoid(G * np.exp(-1j * mm * xi), xi)) for mm in [1, 5, 20, 50]]
check("A_rellich(a): ∫ G e^{-imξ} → 0", vals[-1] < 1e-6 and vals[0] > vals[-1])
bound = [np.trapezoid(np.abs(np.gradient(G, xi)), xi) / mm for mm in [1, 5, 20, 50]]
check("A_rellich(a): |∫G e^{-imξ}| ≤ ||∂G||_1/|m|", all(v <= b + 1e-9 for v, b in zip(vals, bound)))

# ---------------- §1 Szegő 射影と Toeplitz ----------------
def hfun(xx):
    def sm(t):
        return np.where(t > 0, np.exp(-1 / np.maximum(t, 1e-300)), 0.0)
    t = (xx + 2 / 3) * 3   # 0 at ξ=-2/3, 1 at ξ=-1/3
    return sm(t) / (sm(t) + sm(1 - t))


k = np.arange(-6, 7)
check("Szegő：h(k) = 1 (k≥0), 0 (k≤-1)", np.allclose(hfun(k.astype(float)), (k >= 0).astype(float)))
# T_f T_g - T_{fg} は三角多項式なら有限階数：f = z^{-2}+3z、g = 2z^{-1}+z^2
Nn = 40
def toep(coefs):
    T = np.zeros((Nn, Nn), complex)
    for j in range(Nn):
        for kk, c in coefs.items():
            if 0 <= j + kk < Nn:
                T[j + kk, j] += c
    return T
fco = {-2: 1, 1: 3}
gco = {-1: 2, 2: 1}
fg = {}
for a_, c1 in fco.items():
    for b_, c2 in gco.items():
        fg[a_ + b_] = fg.get(a_ + b_, 0) + c1 * c2
Dm = (toep(fco) @ toep(gco) - toep(fg))[:Nn - 5, :Nn - 5]
check(f"T_fT_g - T_fg の階数（切り捨て）= {np.linalg.matrix_rank(Dm)} ≤ 2", np.linalg.matrix_rank(Dm) <= 2)

print("ALL OK" if ok else "SOME NG")
