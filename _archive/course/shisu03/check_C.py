# 検算（§5）：fractions と numpy だけを使う
from fractions import Fraction as Fr
import numpy as np, math

ok_all = True
def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(("OK  " if ok else "NG  ") + name)

# ---- 多項式（Fraction 係数、低次から）
def padd(p, q):
    n = max(len(p), len(q)); return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]
def pmul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): r[i + j] += a * b
    return r
def pder(p): return [i * p[i] for i in range(1, len(p))] or [Fr(0)]
def pev(p, x): return sum(c * x ** i for i, c in enumerate(p))
def pscale(p, c): return [c * a for a in p]

# 有理関数 N/D の微分
def rder(N, D): return (padd(pmul(pder(N), D), pscale(pmul(N, pder(D)), -1)), pmul(D, D))
def rev(N, D, x): return pev(N, x) / pev(D, x)

# kappa(z) = z + z^2/3 + z^3/5 + z^4/7, x0 = 1/2（kappa' > 0）
kap = [Fr(0), Fr(1), Fr(1, 3), Fr(1, 5), Fr(1, 7)]
k1 = pder(kap); k2 = pder(k1); k3 = pder(k2)
x0 = Fr(1, 2)

# Phi(x0,z) = int_0^1 kappa'(z + t(x0-z)) dt を z の多項式として厳密に
def Phi_poly(x):
    # kappa'(w) = sum c_i w^i、w = z + t(x-z) = (1-t) z + t x
    res = [Fr(0)]
    for i, c in enumerate(k1):
        # int_0^1 ((1-t) z + t x)^i dt = sum_j C(i,j) z^j x^{i-j} B(j+1, i-j+1)
        for j in range(i + 1):
            beta = Fr(math.factorial(j) * math.factorial(i - j), math.factorial(i + 1))
            coef = c * math.comb(i, j) * x ** (i - j) * beta
            res = padd(res, [Fr(0)] * j + [coef])
    return res
P = Phi_poly(x0)
report("Phi(x,x) = kappa'(x)", pev(P, x0) == pev(k1, x0))

def expansion_terms(power):
    """a = xi^power。e = Phi^{power+1}/kappa'(z) * eta^power、b_al = (1/al!) d_eta^al D_{y'}^al e."""
    N = [Fr(1)]
    for _ in range(power + 1): N = pmul(N, P)
    D = list(k1)
    terms = []
    cur = (N, D)
    for al in range(power + 1):
        val = rev(cur[0], cur[1], x0)            # (1/kappa' d/dz)^al F at z=x0
        # 係数：(1/al!) * power!/(power-al)! * (-i)^al * val、eta^{power-al}
        c = Fr(math.factorial(power), math.factorial(al) * math.factorial(power - al)) * val
        terms.append((c, al))                     # 実際の係数は c * (-i)^al
        dN, dD = rder(*cur)
        cur = (dN, pmul(dD, D))                   # 1/kappa' を掛ける
    return terms

k1v, k2v, k3v = pev(k1, x0), pev(k2, x0), pev(k3, x0)
# xi^2：b = kappa'^2 eta^2 - i kappa'' eta
t2 = expansion_terms(2)
exact2 = {0: k1v ** 2, 1: k2v, 2: Fr(0)}          # 係数（(-i)^al を除いたもの）
report("C_d2: b_0,b_1,b_2 と連鎖律の一致", all(t2[al][0] == exact2[al] for al in range(3)))
# xi^3：D^3(f∘kappa) = kappa'^3 D^3f - 3i kappa' kappa'' D^2 f - kappa''' D f
t3 = expansion_terms(3)
# (-i)^al c_al と比較：al=0: kappa'^3、al=1: -3i kappa'kappa''、al=2: -kappa'''、al=3: 0
exact3 = {0: k1v ** 3, 1: 3 * k1v * k2v, 2: k3v, 3: Fr(0)}
report("xi^3：展開の各項が連鎖律と一致（剰余 0）", all(t3[al][0] == exact3[al] for al in range(4)))
# 連鎖律そのもの：f = 多項式で d^2/dx^2 f(kappa) = kappa'^2 f''(kappa) + kappa'' f'(kappa)
f = [Fr(2), Fr(-1), Fr(3), Fr(1, 2), Fr(5)]
def compose(p, q):
    r = [Fr(0)]; pw = [Fr(1)]
    for c in p: r = padd(r, pscale(pw, c)); pw = pmul(pw, q)
    return r
fk = compose(f, kap)
lhs = pev(pder(pder(fk)), x0)
rhs = k1v ** 2 * pev(pder(pder(f)), pev(kap, x0)) + k2v * pev(pder(f), pev(kap, x0))
report("連鎖律 (f∘kappa)'' の確認", lhs == rhs)

# ---- C_lin：Op(a)(f∘kappa)(l(y)) = Op(b)f(y)、b(y,eta) = a(l(y), B eta)（n=1、数値）
B, c = 1.7, -0.4
a = lambda x, xi: np.exp(-x ** 2) * np.sqrt(1 + xi ** 2) + np.cos(x) * xi / np.sqrt(1 + xi ** 2)
f1 = lambda y: np.exp(-y ** 2 / 2) * (1 + 0.3 * y)
xs = np.linspace(-30, 30, 6001); dx = xs[1] - xs[0]
xis = np.linspace(-40, 40, 8001); dxi = xis[1] - xis[0]
def ft(vals):  # \hat u(xi) = int e^{-i x xi} u dx
    return np.array([np.sum(np.exp(-1j * xs * t) * vals) * dx for t in xis])
def Op(sym, uhat, x):
    return np.sum(np.exp(1j * x * xis) * sym(x, xis) * uhat) * dxi / (2 * np.pi)
uh = ft(f1(B * xs + c)); fh = ft(f1(xs))
err = 0
for y in [-1.0, 0.3, 2.0]:
    x = (y - c) / B
    lhs = Op(a, uh, x)
    rhs = Op(lambda yy, eta: a((yy - c) / B, B * eta), fh, y)
    err = max(err, abs(lhs - rhs))
report(f"C_lin（アフィン変換、数値誤差 {err:.1e}）", err < 1e-6)

# ---- 余ベクトルの変換：P = sum A_ij D_i D_j の主シンボル、kappa は 2 次元の非線形写像
def kapp2(x): return np.array([x[0] + 0.3 * x[1] ** 2, x[1] + 0.2 * np.sin(x[0])])
def jac(x): return np.array([[1.0, 0.6 * x[1]], [0.2 * np.cos(x[0]), 1.0]])
A = np.array([[2.0, 0.5], [0.5, 1.0]]); x = np.array([0.4, -0.7]); eta = np.array([0.8, 1.3])
t, h = 200.0, 1e-4
u = lambda z: np.exp(1j * t * eta @ kapp2(z))
H = np.zeros((2, 2), complex)
for i in range(2):
    for j in range(2):
        ei, ej = np.eye(2)[i] * h, np.eye(2)[j] * h
        H[i, j] = -(u(x + ei + ej) - u(x + ei - ej) - u(x - ei + ej) + u(x - ei - ej)) / (4 * h * h)
Pu = np.sum(A * H) / (t ** 2 * u(x))
xi = jac(x).T @ eta
report(f"主シンボルの変換 sigma(x, t-kappa' eta)（相対誤差 {abs(Pu - xi @ A @ xi) / abs(xi @ A @ xi):.1e}）",
       abs(Pu - xi @ A @ xi) / abs(xi @ A @ xi) < 2e-2)

# ---- C_torus：||rho u||_(s) <= 2^{|s|/2} sum <j>^{|s|}|rho^(j)| ||u||_(s)（1 次元）
rng = np.random.default_rng(0)
K = 40; ks = np.arange(-K, K + 1)
okt = True
for s in [-2.5, -1.0, 0.0, 0.7, 3.0]:
    for _ in range(20):
        rh = (rng.normal(size=ks.size) + 1j * rng.normal(size=ks.size)) * np.exp(-0.3 * np.abs(ks))
        uh2 = (rng.normal(size=ks.size) + 1j * rng.normal(size=ks.size)) / (1 + np.abs(ks)) ** 0.2
        conv = np.convolve(rh, uh2)                 # 係数 -2K..2K
        kk = np.arange(-2 * K, 2 * K + 1)
        jp = lambda k: np.sqrt(1 + k ** 2)
        lhs = np.sqrt(np.sum(jp(kk) ** (2 * s) * np.abs(conv) ** 2))
        rhs = 2 ** (abs(s) / 2) * np.sum(jp(ks) ** abs(s) * np.abs(rh)) * np.sqrt(np.sum(jp(ks) ** (2 * s) * np.abs(uh2) ** 2))
        okt &= lhs <= rhs * (1 + 1e-12)
report("C_torus：トーラス上の掛け算の評価", okt)

# ---- Peetre の定数の向き（C_torus で使う形）<k>^s <= 2^{|s|/2}<l>^s<k-l>^{|s|}
okp = True
for s in [-3, -0.5, 0.5, 2]:
    for k in range(-30, 31):
        for l in range(-30, 31):
            okp &= (1 + k * k) ** (s / 2) <= 2 ** (abs(s) / 2) * (1 + l * l) ** (s / 2) * (1 + (k - l) ** 2) ** (abs(s) / 2) * (1 + 1e-12)
report("Peetre の不等式（整数格子）", okp)

print("ALL OK" if ok_all else "SOME CHECK FAILED")
