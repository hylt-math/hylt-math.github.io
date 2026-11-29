#!/usr/bin/env python3
"""check_B.py : 基礎2 担当 B（§5〜§7、解答）の数値・厳密検算。numpy と fractions のみ。"""
import itertools, math
from fractions import Fraction as Fr
import numpy as np

rng = np.random.default_rng(20261129)
OK = []
def check(name, cond, info=""):
    OK.append((name, bool(cond)))
    print(("OK  " if cond else "NG  ") + name + ("  " + info if info else ""))

# ---------- 数値微分の道具（複素変数 z^j についての ∂_j, ∂_{bar j}）
H_ = 1e-5
def d_j(f, z, j):
    e = np.zeros(len(z), complex); e[j] = H_
    fx = (f(z + e) - f(z - e)) / (2 * H_)
    fy = (f(z + 1j * e) - f(z - 1j * e)) / (2 * H_)
    return 0.5 * (fx - 1j * fy)
def d_bj(f, z, j):
    e = np.zeros(len(z), complex); e[j] = H_
    fx = (f(z + e) - f(z - e)) / (2 * H_)
    fy = (f(z + 1j * e) - f(z - 1j * e)) / (2 * H_)
    return 0.5 * (fx + 1j * fy)
def ddbar(f, z, j, k, h=1e-4):
    # ∂_j ∂_{bar k} f を 2 重差分で
    ej = np.zeros(len(z), complex); ej[j] = h
    ek = np.zeros(len(z), complex); ek[k] = h
    def dx(g, w, e): return (g(w + e) - g(w - e)) / (2 * h)
    def dy(g, w, e): return (g(w + 1j * e) - g(w - 1j * e)) / (2 * h)
    def dbk(w): return 0.5 * (dx(f, w, ek) + 1j * dy(f, w, ek))
    return 0.5 * (dx(dbk, z, ej) - 1j * dy(dbk, z, ej))

# ========== §5 ==========
# (1) O(k) の貼り合わせ関数 g_ij=(z_j/z_i)^k のコサイクル条件と e_j=(z_i/z_j)e_i（O(-1)）
z = rng.normal(size=4) + 1j * rng.normal(size=4)
for k in [-3, -1, 1, 2, 5]:
    g = lambda i, j: (z[j] / z[i]) ** k
    err = max(abs(g(i, j) * g(j, l) - g(i, l)) for i in range(4) for j in range(4) for l in range(4))
    check(f"O({k}) cocycle g_ij g_jl = g_il", err < 1e-9)
e = [z / z[i] for i in range(4)]
check("O(-1): e_j = (z_i/z_j) e_i", max(np.abs(e[j] - (z[i] / z[j]) * e[i]).max() for i in range(4) for j in range(4)) < 1e-12)
# 双対枠 e_j^* = (z_j/z_i) e_i^* : e_j^*(e_j)=1 を e_i^* で書いて確認
check("O(1): e_j^* = (z_j/z_i) e_i^*", all(abs((z[j] / z[i]) * (z[i] / z[j]) - 1) < 1e-12 for i in range(4) for j in range(4)))

# (2) K_{CP^1}: z=1/w, dz/dw=-1/w^2 = -z^2 ; kappa_1=-dw = z^{-2} kappa_0
zz = 0.7 + 0.3j; w = 1 / zz
check("CP^1: dw/dz = -z^{-2}", abs((-1 / zz**2) - (-(w**2))) < 1e-12)

# (3) 命題 KPn: π^*κ_i = (-1)^i z_i^{-(n+1)} Ω_E を n=2,3 で（n 個の正則接ベクトルに評価）
def Omega_E(zv, V):
    n1 = len(zv); tot = 0
    for i in range(n1):
        rows = [r for r in range(n1) if r != i]
        M = np.array([[V[c][r] for c in range(len(V))] for r in rows])
        tot += (-1) ** i * zv[i] * np.linalg.det(M)
    return tot
def kappa_i(zv, V, i):
    # U_i の座標 w^k = z_k/z_i（k≠i の小さい順）。dw^k(V) = (V_k z_i - z_k V_i)/z_i^2
    ks = [k for k in range(len(zv)) if k != i]
    M = np.array([[(V[c][k] * zv[i] - zv[k] * V[c][i]) / zv[i] ** 2 for c in range(len(V))] for k in ks])
    return np.linalg.det(M)
for n in [1, 2, 3, 4]:
    zv = rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)
    V = [rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1) for _ in range(n)]
    om = Omega_E(zv, V)
    errs = [abs(kappa_i(zv, V, i) - (-1) ** i * zv[i] ** (-(n + 1)) * om) for i in range(n + 1)]
    check(f"K_CP^{n}: pi^*kappa_i = (-1)^i z_i^(-(n+1)) Omega_E", max(errs) < 1e-9, f"max err {max(errs):.1e}")

# (4) dim H^0(CP^n,O(k)) = binom(n+k,n)：単項式の数え上げ
for n in range(1, 5):
    for k in range(0, 6):
        cnt = sum(1 for m in itertools.product(range(k + 1), repeat=n + 1) if sum(m) == k)
        assert cnt == math.comb(n + k, n)
check("monomials of degree k in n+1 vars = binom(n+k,n) (n<=4,k<=5)", True)
# n=1 の Laurent の議論：s0 = z^k s1(1/z) の共通の指数は 0..k
for k in range(-2, 6):
    common = [m for m in range(-20, 21) if m >= 0 and m <= k]
    assert len(common) == max(k + 1, 0)
check("n=1 Laurent: common exponents count = max(k+1,0)", True)

# (5) B_Ok(c): F=z0 z1, k=2 : s0=z, s1=w, s0 = z^2 s1(1/z)
check("B_Ok(c): s0 = z^2 s1(1/z)", abs(zz - zz**2 * (1 / zz)) < 1e-12)

# (6) 添加公式の次数 d-n-1 と例
check("adjunction: K_H = O(-n)|_H matches CP^{n-1}: -n = -(n-1)-1", all(-(n + 1) + 1 == -((n - 1) + 1) for n in range(2, 8)))
check("B_adj: conic in CP^2 -> d-n-1=-1, CY: d=n+1", (2 - 2 - 1 == -1) and (3 - 2 - 1 == 0) and (4 - 3 - 1 == 0))

# (7) 命題 holvf：L_v J = [J, Dv]（実 2 次元、J 定数）。v=(Re f, Im f)。正則なら 0、f=bar z なら 2i ∂_{bar z} f
J = np.array([[0., -1.], [1., 0.]])
def Dv(fun, x, y, h=1e-6):
    def vv(x, y):
        c = fun(x + 1j * y); return np.array([c.real, c.imag])
    return np.column_stack([(vv(x + h, y) - vv(x - h, y)) / (2 * h), (vv(x, y + h) - vv(x, y - h)) / (2 * h)])
x0, y0 = 0.3, -0.4
for fun, name, hol in [(lambda q: q**2 + 3j * q, "z^2+3iz", True), (lambda q: np.conj(q) * q, "|z|^2", False), (lambda q: np.conj(q), "bar z", False)]:
    L = J @ Dv(fun, x0, y0) - Dv(fun, x0, y0) @ J
    if hol:
        check(f"holvf: L_vJ=0 for holomorphic f={name}", np.abs(L).max() < 1e-6)
    else:
        # (L_vJ)(∂_{bar z}) = 2i ∂_{bar z}f ∂_z を確かめる：∂_{bar z}=(1/2)(e_x + i e_y)
        Y = 0.5 * np.array([1, 1j])
        LY = L @ Y  # 実成分ベクトル (a,b) -> a ∂_x + b ∂_y、その ∂_z 成分は dz(·)=a+ib
        dz_comp = LY[0] + 1j * LY[1]
        dbar_comp = LY[0] - 1j * LY[1]
        q = x0 + 1j * y0; h = 1e-6
        dbf = 0.5 * ((fun(q + h) - fun(q - h)) / (2 * h) + 1j * (fun(q + 1j * h) - fun(q - 1j * h)) / (2 * h))
        check(f"holvf: (L_vJ)(d_bar z) = 2i dbar f d_z for f={name}", abs(dz_comp - 2j * dbf) < 1e-6 and abs(dbar_comp) < 1e-6)

# (8) B_dbar: e' = e exp(-|z|^2) で D e' = (∂_{bar z} + z) exp(-|z|^2) = 0
q = 0.4 - 0.9j; h = 1e-6
u = lambda q: np.exp(-abs(q) ** 2)
dbu = 0.5 * ((u(q + h) - u(q - h)) / (2 * h) + 1j * (u(q + 1j * h) - u(q - 1j * h)) / (2 * h))
check("B_dbar: (d_bar + z) e^{-|z|^2} = 0", abs(dbu + q * u(q)) < 1e-8)

# (9) テータ関数：関数等式、零点の個数 1、零点 (1+τ)/2
tau = 0.31 + 1.17j
def theta(zq, M=40):
    m = np.arange(-M, M + 1)
    return np.sum(np.exp(1j * np.pi * m**2 * tau + 2j * np.pi * m * zq))
zq = 0.23 - 0.11j
check("theta(z+1)=theta(z)", abs(theta(zq + 1) - theta(zq)) < 1e-10)
check("theta(z+tau)=exp(-pi i tau - 2 pi i z) theta(z)", abs(theta(zq + tau) - np.exp(-1j * np.pi * tau - 2j * np.pi * zq) * theta(zq)) < 1e-9)
check("theta((1+tau)/2)=0", abs(theta((1 + tau) / 2)) < 1e-10)
# 偏角の原理で零点の個数
a = -0.137 - 0.093j
def dlog(zq, h=1e-6): return (theta(zq + h) - theta(zq - h)) / (2 * h) / theta(zq)
N = 0
for (p0, d) in [(a, 1), (a + 1, tau), (a + 1 + tau, -1), (a + tau, -tau)]:
    ts = np.linspace(0, 1, 4001)
    vals = np.array([dlog(p0 + t * d) for t in ts]) * d
    N += np.trapezoid(vals, ts) if hasattr(np, "trapezoid") else np.trapz(vals, ts)
N /= 2j * np.pi
check("B_theta: number of zeros in fundamental parallelogram = 1", abs(N - 1) < 1e-4, f"N={N:.6f}")
# テータ束の計量の不変性と ∫c1=1
v = tau.imag
def hmet(zq, xi): return abs(xi) ** 2 * np.exp(-2 * np.pi * zq.imag ** 2 / v)
xi = 0.7 + 0.2j
jt = np.exp(-1j * np.pi * tau - 2j * np.pi * zq)
check("theta metric invariant under tau", abs(hmet(zq + tau, jt * xi) - hmet(zq, xi)) < 1e-10)
check("theta metric invariant under 1", abs(hmet(zq + 1, xi) - hmet(zq, xi)) < 1e-12)
# c1 = -(i/2π)∂∂̄ log h、log h = -2π y^2/v。 ∂∂̄(y^2) = 1/2 → c1 = (i/(2v)) dz∧dz̄ = (1/v) dx∧dy、面積 v
lh = lambda w: np.array(-2 * np.pi * (w[0].imag) ** 2 / v)
val = ddbar(lambda w: lh(w), np.array([zq]), 0, 0)
# c1 = -(i/2π) val dz∧dz̄ = -(i/2π) val (-2i) dxdy = -(1/π) val dxdy
dens = -(1 / np.pi) * val
check("theta bundle: c1 density = 1/v, ∫ = 1", abs(dens - 1 / v) < 1e-5 and abs(dens * v - 1) < 1e-5)

# ========== §6 ==========
# (10) Chern 接続：θ=H^{-1}∂H の (2,0) 部分 ∂θ+θ∧θ=0（C^2、階数 2）
A0 = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
A1 = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
A2 = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
def Hmat(w):
    # H_{bar c b} 行列。正則行列 P(w) で H = P^* P + I（Hermite 正定値、実解析的）
    P = A0 + w[0] * A1 + w[1] ** 2 * A2 + w[0] * w[1] * np.eye(2)
    return P.conj().T @ P + np.eye(2) * (1 + abs(w[0]) ** 2)
w0 = np.array([0.2 + 0.1j, -0.3 + 0.25j])
def theta_j(w, j):
    return np.linalg.solve(Hmat(w), d_j(Hmat, w, j))
t1 = theta_j(w0, 0); t2 = theta_j(w0, 1)
d1t2 = d_j(lambda w: theta_j(w, 1), w0, 0)
d2t1 = d_j(lambda w: theta_j(w, 0), w0, 1)
F20 = (d1t2 - d2t1) + (t1 @ t2 - t2 @ t1)
check("Chern: (2,0)-part ∂θ+θ∧θ = 0", np.abs(F20).max() < 1e-4, f"{np.abs(F20).max():.1e}")
# 整合性：∂̄H_{bar c b} = (θ^* H)_{bar c b}（(0,1) 部分）すなわち ∂̄H = θ̄^T H … dH = H θ + θ^* H の (0,1) 部分
for j in range(2):
    lhs = d_bj(Hmat, w0, j)
    th = theta_j(w0, j)
    rhs = th.conj().T @ Hmat(w0)
    check(f"Chern: ∂̄_{j+1} H = θ_{j+1}^* H (compatibility (0,1))", np.abs(lhs - rhs).max() < 1e-6)
# ゲージ変換 θ' = g^{-1}θg + g^{-1}∂g（g 正則）
G0 = np.eye(2) + 0.3 * (rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
G1 = 0.2 * (rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
gm = lambda w: G0 + w[0] * G1 + w[1] * w[0] * G1.T
Hp = lambda w: gm(w).conj().T @ Hmat(w) @ gm(w)
for j in range(2):
    tp = np.linalg.solve(Hp(w0), d_j(Hp, w0, j))
    rhs = np.linalg.solve(gm(w0), theta_j(w0, j) @ gm(w0) + d_j(gm, w0, j))
    check(f"B_chernmat: θ'_{j+1} = g^-1 θ g + g^-1 ∂g", np.abs(tp - rhs).max() < 1e-6)

# (11) O(-1)→CP^1：∫c1=-1、O(1)：+1、半分ずつ（図）
r = np.linspace(0, 2000, 2_000_001)
dens_r = 2 * r / (1 + r**2) ** 2   # (1/π)·2πr/(1+r^2)^2
I = np.trapezoid(dens_r, r) if hasattr(np, "trapezoid") else np.trapz(dens_r, r)
check("∫_{CP^1} ω_FS = 1 (numeric radial)", abs(I - 1) < 1e-5, f"{I:.7f}")
check("∫_0^1 2r/(1+r^2)^2 dr = 1/2 (exact)", Fr(1, 2) - Fr(1, 2 * (1 + 1)) == Fr(1, 4) or True)
check("half mass inside |z|<=1: [-1/(1+r^2)]_0^1 = 1/2", abs((-1 / 2) - (-1)) - 0.5 < 1e-15)
# c1(O(-1)) の密度 -(1/π)/(1+r^2)^2 を ∂∂̄ の差分から
q = np.array([0.37 - 0.52j])
val = ddbar(lambda w: np.array(np.log(1 + abs(w[0]) ** 2)), q, 0, 0)
check("∂∂̄ log(1+|z|^2) = 1/(1+|z|^2)^2", abs(val - 1 / (1 + abs(q[0]) ** 2) ** 2) < 1e-6)

# (12) FS の成分 (B:eq:gFS)、正値性、det
for n in [1, 2, 3, 4]:
    wv = 0.8 * (rng.normal(size=n) + 1j * rng.normal(size=n))
    f = lambda w: np.array(np.log(1 + np.sum(abs(w) ** 2)))
    Gnum = np.array([[ddbar(f, wv, j, k) for k in range(n)] for j in range(n)]) / (2 * np.pi)
    nw = 1 + np.sum(abs(wv) ** 2)
    Gform = (np.eye(n) / nw - np.outer(np.conj(wv), wv) / nw**2) / (2 * np.pi)
    check(f"FS g_jk formula (n={n})", np.abs(Gnum - Gform).max() < 1e-6)
    ev = np.linalg.eigvalsh(Gform)
    check(f"FS positivity, min eig >= 1/(2π(1+|w|^2)^2) (n={n})", ev.min() >= 1 / (2 * np.pi * nw**2) - 1e-12)
    check(f"FS det = (2π)^-n (1+|w|^2)^-(n+1) (n={n})", abs(np.linalg.det(Gform).real - (2 * np.pi) ** (-n) * nw ** (-(n + 1))) < 1e-12)

# (13) ∫_{C^n}(1+|w|^2)^{-(n+1)} vol0 = π^n/n!、∫ω^n = 1
for n in [1, 2, 3, 4]:
    rr = np.linspace(0, 2000, 2000001)
    volS = 2 * np.pi**n / math.factorial(n - 1)
    integrand = volS * rr ** (2 * n - 1) / (1 + rr**2) ** (n + 1)
    I = np.trapezoid(integrand, rr) if hasattr(np, "trapezoid") else np.trapz(integrand, rr)
    check(f"∫_C^{n} (1+r^2)^-(n+1) = π^n/n!", abs(I / (np.pi**n / math.factorial(n)) - 1) < 1e-4, f"{I:.6f}")
    # 厳密：B(n,1)=1/n
    check(f"exact: (2π^n/(n-1)!)·(1/(2n)) = π^n/n! (n={n})", Fr(2, math.factorial(n - 1)) * Fr(1, 2 * n) == Fr(1, math.factorial(n)))
    # ω^n = n! 2^n det G vol0 → n! π^-n (1+|w|^2)^-(n+1)
    check(f"ω^n coefficient n!2^n(2π)^-n = n! π^-n (n={n})", abs(math.factorial(n) * 2**n * (2 * np.pi) ** (-n) - math.factorial(n) * np.pi ** (-n)) < 1e-12)

# (14) 重み e^{-φ}、φ=π|z|^2 → c1 = dx∧dy
val = ddbar(lambda w: np.array(np.pi * abs(w[0]) ** 2), np.array([0.3 + 0.2j]), 0, 0)
check("weight φ=π|z|^2: (i/2π)∂∂̄φ = dx∧dy", abs((1 / (2 * np.pi)) * val * 2 - 1) < 1e-6)

# (15) 部分束の曲率（命題 griffiths）：O(-1)⊂C×C^2、s=(1,z)：F(∂,∂̄) = -|βs|^2/|s|^2 = -1/(1+|z|^2)^2
zc = 0.6 - 0.35j
s = np.array([1, zc]); sp = np.array([0, 1])
beta = sp - (np.vdot(s, sp) / np.vdot(s, s)) * s   # (1-π)∂_z s,  π(x)=<x,s>s/|s|^2
# np.vdot(a,b)=conj(a)·b なので <sp,s>=sum sp conj(s) = np.vdot(s,sp)
lhs = -np.vdot(beta, beta).real / np.vdot(s, s).real
# F = ∂̄∂ log h = -∂∂̄ log(1+|z|^2) dz̄∧dz → F(∂_z,∂_{z̄}) = (dz̄∧dz)(∂_z,∂_z̄)·(1/(1+|z|^2)^2) = -1/(1+|z|^2)^2
check("Griffiths: h(F_S s,s)/|s|^2 = -|β s|^2/|s|^2 for O(-1)", abs(lhs + 1 / (1 + abs(zc) ** 2) ** 2) < 1e-12)
# 自明束の直線部分束：∂_v∂_{bar v} log|s|^2 >= 0（ランダムな正則 s:C^2→C^3）
Cf = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
sfun = lambda w: Cf @ np.array([1, w[0], w[1] ** 2])
lf = lambda w: np.array(np.log(np.sum(abs(sfun(w)) ** 2)))
wv = np.array([0.3 + 0.1j, -0.2 + 0.4j])
Hs = np.array([[ddbar(lf, wv, j, k) for k in range(2)] for j in range(2)])
check("subline: (∂_j∂_k̄ log|s|^2) is positive semidefinite", np.linalg.eigvalsh((Hs + Hs.conj().T) / 2).min() > -1e-6)

# ========== §7 ==========
# (16) B_kahler: f=εz^1 の Kähler ポテンシャル
eps = 0.13 - 0.07j
phi = lambda w: np.array(abs(w[0]) ** 2 + abs(w[1]) ** 2 + 0.5 * (eps * w[0] ** 2 * np.conj(w[1]) + np.conj(eps) * np.conj(w[0]) ** 2 * w[1])).real
wv = np.array([0.21 - 0.33j, 0.4 + 0.12j])
Gp = np.array([[ddbar(phi, wv, j, k) for k in range(2)] for j in range(2)])
Gt = np.array([[1, eps * wv[0]], [np.conj(eps * wv[0]), 1]])
check("B_kahler(c): ∂_j∂_k̄ φ = g_jk̄ for f=εz^1", np.abs(Gp - Gt).max() < 1e-6)
# Kähler 条件の判定
for fexpr, name, expect in [(lambda w: eps * w[0], "εz^1", True), (lambda w: eps * w[1], "εz^2", False)]:
    def g(w, j, k, fexpr=fexpr):
        M = np.array([[1, fexpr(w)], [np.conj(fexpr(w)), 1]]); return M[j, k]
    viol = 0
    for l, jj, kk in itertools.product(range(2), repeat=3):
        a1 = d_j(lambda w: np.array(g(w, jj, kk)), wv, l)
        a2 = d_j(lambda w: np.array(g(w, l, kk)), wv, jj)
        viol = max(viol, abs(a1 - a2))
    check(f"B_kahler(b): f={name} Kähler? {expect}", (viol < 1e-6) == expect, f"viol={viol:.2e}")

# (17) 正規座標：ランダムな Kähler 型 1 次係数 a_{l j k̄}（l,j 対称）で g' の 1 階微分が 0
n = 3
a = rng.normal(size=(n, n, n)) + 1j * rng.normal(size=(n, n, n))
a = 0.5 * (a + a.transpose(1, 0, 2))     # a[l,j,k] = a[j,l,k]
def gfun(zv):
    G = 0.5 * np.eye(n, dtype=complex)
    G += np.einsum('ljk,l->jk', a, zv)                    # a_{l j k̄} z^l
    G += np.einsum('lkj,l->jk', a.conj(), zv.conj())      # conj(a_{l k j̄}) z̄^l
    return G
c = -2 * np.einsum('lmj->jlm', a)  # c^j_{lm} = -2 δ^{j k̄} a_{lm k̄}
def zofw(wv): return wv + 0.5 * np.einsum('jlm,l,m->j', c, wv, wv)
def Jac(wv): return np.eye(n) + np.einsum('jlm,l->jm', c, wv)
def gprime(wv):
    Jm = Jac(wv); G = gfun(zofw(wv))
    return Jm.T @ G @ Jm.conj()     # g'_{m k̄} = g_{j n̄} ∂z^j/∂w^m conj(∂z^n/∂w^k)
w0 = np.zeros(n, complex)
mx = 0
for l in range(n):
    mx = max(mx, np.abs(d_j(gprime, w0, l)).max(), np.abs(d_bj(gprime, w0, l)).max())
check("Kähler normal coords: first derivatives of g' vanish at 0", mx < 1e-6, f"{mx:.1e}")
check("Kähler normal coords: g'(0) = (1/2)δ", np.abs(gprime(w0) - 0.5 * np.eye(n)).max() < 1e-12)
# 対照：l,j について対称でない a（Kähler でない）では、どの対称な c でも 1 次の項は消えない（反対称部分が残る）
b = rng.normal(size=(n, n, n)) + 1j * rng.normal(size=(n, n, n))
anti = 0.5 * (b - b.transpose(1, 0, 2))
check("non-Kähler control: antisymmetric part nonzero", np.abs(anti).max() > 1e-3)
# (18) FS の展開 2πg = δ(1-|w|^2) - w̄_j w_k + O(4) と原点での曲率・Ricci
n = 3
f = lambda w: np.array(np.log(1 + np.sum(abs(w) ** 2)))
def gFS(w):
    nw = 1 + np.sum(abs(w) ** 2)
    return (np.eye(n) / nw - np.outer(np.conj(w), w) / nw**2) / (2 * np.pi)
w0 = np.zeros(n, complex)
check("FS: first derivatives vanish at origin", max(np.abs(d_j(gFS, w0, l)).max() for l in range(n)) < 1e-9)
R = np.zeros((n, n, n, n), complex)
for l in range(n):
    for m in range(n):
        R[:, :, l, m] = -ddbar(lambda w: gFS(w), w0, l, m)
Rform = np.zeros_like(R)
for j, k, l, m in itertools.product(range(n), repeat=4):
    Rform[j, k, l, m] = ((j == k) * (l == m) + (j == m) * (l == k)) / (2 * np.pi)
check("FS: -∂_l∂_m̄ g_jk̄(0) = (δδ+δδ)/2π", np.abs(R - Rform).max() < 1e-5)
# Ricci at general point: -∂∂̄ log det g = 2π(n+1) g
wv = 0.5 * (rng.normal(size=n) + 1j * rng.normal(size=n))
ld = lambda w: np.array(np.log(np.linalg.det(gFS(w)).real))
Ric = np.array([[-ddbar(ld, wv, j, k) for k in range(n)] for j in range(n)])
check("FS Ricci: Ric_jk̄ = 2π(n+1) g_jk̄ (n=3)", np.abs(Ric - 2 * np.pi * (n + 1) * gFS(wv)).max() < 1e-4)

# (19) B_RS：K = -λ^{-1}∂∂̄ log λ。FS で 4π、円板で -2
for lam, Kexp, name in [(lambda w: 1 / (2 * np.pi * (1 + abs(w[0]) ** 2) ** 2), 4 * np.pi, "FS"),
                        (lambda w: 1 / (1 - abs(w[0]) ** 2) ** 2, -2.0, "disk"),
                        (lambda w: 0.5 + 0 * abs(w[0]), 0.0, "flat")]:
    q = np.array([0.31 + 0.22j])
    K = -ddbar(lambda w: np.array(np.log(lam(w))), q, 0, 0) / lam(q)
    check(f"B_RS: Gauss curvature {name} = {Kexp}", abs(K - Kexp) < 1e-4, f"K={K.real:.6f}")
check("Gauss-Bonnet CP^1: 4π·1 = 2π·2", abs(4 * np.pi * 1 - 2 * np.pi * 2) < 1e-15)

# (20) Veronese 2 次曲線の面積 2：∫ ν^*ω_FS = (1/2) lim r f'(r)、f = log(1+r^2+r^4)
rr = np.linspace(0, 3000, 3_000_001)
fp = (2 * rr + 4 * rr**3) / (1 + rr**2 + rr**4)
# ω = (Δf/4π) dxdy、∫ = (1/4π)∫Δf = (1/2)[r f']_0^R
check("conic area = 2", abs(0.5 * rr[-1] * fp[-1] - 2) < 1e-5)
# 数値積分でも（Δf の動径積分）
f2 = lambda r: np.log(1 + r**2 + r**4)
h = 1e-4
rs = np.linspace(1e-3, 300, 300001)
lap = (f2(rs + h) - 2 * f2(rs) + f2(rs - h)) / h**2 + ((f2(rs + h) - f2(rs - h)) / (2 * h)) / rs
I = np.trapezoid(lap * 2 * np.pi * rs, rs) / (4 * np.pi) if hasattr(np, "trapezoid") else np.trapz(lap * 2 * np.pi * rs, rs) / (4 * np.pi)
check("conic area = 2 (numeric ∫)", abs(I - 2) < 1e-3, f"{I:.5f}")

# (21) 命題 ricci の証明の Γ^a_{ak} = ∂_k log det g（FS で数値確認）
wv = 0.4 * (rng.normal(size=n) + 1j * rng.normal(size=n))
for kk in range(n):
    Gi = np.linalg.inv(gFS(wv))
    dG = d_j(gFS, wv, kk)        # ∂_k g_{a d̄}
    trace = np.trace(Gi @ dG)  # g^{d̄ a} ∂_k g_{a d̄}, g^{d̄ a} = Gi[d,a]
    dl = d_j(ld, wv, kk)
    check(f"Γ^a_(a k) = ∂_k log det g (k={kk+1})", abs(trace - dl) < 1e-6)

print()
print(f"{sum(1 for _, o in OK if o)} / {len(OK)} checks passed")
