#!/usr/bin/env python3
"""担当 D（§6・§7）の計算の確かめ。numpy と fractions だけを使う。"""
import math, itertools, random
from fractions import Fraction as Fr
import numpy as np

ok = True
def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("NG:", msg)

def floor(q): return math.floor(q)
def ceil(q): return math.ceil(q)
def frac(q): return q - floor(q)

# ---------- 1. 定理 D:thm:large と相対指数定理（例 C:ex:dirac）----------
random.seed(1)
for trial in range(200):
    spec = sorted(Fr(random.randint(-40, 40), random.choice([1, 2, 3, 5])) for _ in range(12))
    mult = {}
    for m in spec: mult[m] = mult.get(m, 0) + 1
    h = mult.get(0, 0)
    nz = [abs(m) for m in mult if m != 0]
    delta = min(nz) if nz else Fr(1)
    eps = delta / 3
    I_minus_xi = Fr(random.randint(-5, 5))  # ind_eps = ∫ - ξ_A（整数）
    def ind_large(al):
        Np = sum(c for m, c in mult.items() if 0 <= m < -al)
        Nm = sum(c for m, c in mult.items() if -al < m < 0)
        return I_minus_xi + Np - Nm
    def ind_rel(al):
        # ind_eps を基準に相対指数定理で計算
        if al > eps:
            return I_minus_xi - sum(c for m, c in mult.items() if eps < -m < al)
        else:
            return I_minus_xi + sum(c for m, c in mult.items() if al < -m < eps)
    for _ in range(30):
        al = Fr(random.randint(-500, 500), 37)
        if -al in mult: continue
        check(ind_large(al) == ind_rel(al), f"large vs rel {al}")
    check(ind_large(-eps) - ind_large(eps) == h, "jump h")
    # 命題 D:prop:sf：sf(A+r)_{[p,q]} = #{p < -mu <= q} = ind_p - ind_q
    for _ in range(20):
        p, q = sorted(Fr(random.randint(-500, 500), 37) for _ in range(2))
        if p == q or -p in mult or -q in mult: continue
        # 固有値 mu+r の負→非負の横断を r の細かい格子で数える
        sf = 0
        for m, c in mult.items():
            if (m + p < 0) and (m + q >= 0): sf += c
        check(sf == ind_large(p) - ind_large(q), "sf = ind_p - ind_q")

# ---------- 2. 問 D_sf：円周の A_a ----------
for a in [Fr(n, 7) for n in range(-30, 31)]:
    xi = Fr(1, 2) - frac(a)            # 指数定理6 例 1.7
    I = Fr(random.randint(-3, 3)) + xi  # ∫Âch ≡ ξ (mod Z)：ind_eps = I - xi は整数
    spec = {Fr(k) + a: 1 for k in range(-60, 61)}
    for al in [Fr(n, 11) for n in range(-40, 41)]:
        if frac(a + al) == 0: continue
        Np = sum(1 for m in spec if 0 <= m < -al)
        Nm = sum(1 for m in spec if -al < m < 0)
        ind = I - xi + Np - Nm
        check(ind == I - Fr(1, 2) + a - floor(a + al), f"D_sf(a) a={a} al={al}")
        if al > 0: check(Nm == floor(a + al) - floor(a), "N_-")
        if al < 0: check(Np == floor(a) - floor(a + al), "N_+")
        xi_shift = Fr(1, 2) - frac(a + al)
        check(ind == I - xi_shift - al, "D_sf(c)")
    # 例 6.10：sf(A_b)_{b in [a0,a1]} = floor(a1) - floor(a0)
    for p in [Fr(n, 13) for n in range(-20, 21)]:
        for q in [Fr(n, 13) for n in range(-20, 21)]:
            if p >= q or frac(a + p) == 0 or frac(a + q) == 0: continue
            cnt = sum(1 for k in range(-80, 81) if p < -(k + a) <= q)
            check(cnt == floor(a + q) - floor(a + p), "ex 6.10")

# ---------- 3. 点つき Riemann 面：定理 D:thm:RS と問 D_RS ----------
def rs_index(d, g, alphas): return d + 1 - g - sum(ceil(a) for a in alphas)
def h0_P1(k): return max(0, k + 1)
for d in range(-6, 7):
    for a1 in [Fr(n, 4) for n in range(-14, 15) if n % 4]:
        for a2 in [Fr(n, 3) for n in range(-10, 11) if n % 3]:
            m1, m2 = ceil(a1), ceil(a2)
            # 核：Laurent z^k で m1 <= k <= d - m2
            ker = sum(1 for k in range(-50, 51) if m1 <= k <= d - m2)
            # 余核：K⊗W^*，W = O(d - m1 - m2)，K = O(-2)
            coker = h0_P1(-2 - (d - m1 - m2))
            check(ker == h0_P1(d - m1 - m2), "ker")
            check(ker - coker == rs_index(d, 0, [a1, a2]), f"RS P1 d={d} a=({a1},{a2})")
            # 余核を Laurent で直接：J(w) = F dz/z，F = sum b_k z^k，0 で k >= 1-m1，
            # ∞ では K⊗V^* の枠で位数 >= -m2：dz/z = -dw/w，z^k = w^{-k}，e_1^* = w^{-d} e_2^*
            # → w^{-k-d} dw/w の位数 -k-d-1 >= -m2  ⇔ k <= m2 - d - 1
            coker_direct = sum(1 for k in range(-50, 51) if 1 - m1 <= k <= m2 - d - 1)
            check(coker_direct == coker, f"coker direct d={d}")

# 一般の種数：Gauss-Bonnet との整合（注意 D:rem:RSbAPS）
for g in range(0, 4):
    for N in range(1, 5):
        for d in range(-3, 4):
            lhs = rs_index(d, g, [Fr(1, 10)] * N)
            rhs = (d + Fr(1, 2) * (2 - 2 * g - N)) - Fr(N, 2)
            check(lhs == rhs, "RS vs bAPS")

# 例 D:ex:CP1（1 点）：§6 の定理と
for d in range(-5, 6):
    for al in [Fr(n, 5) for n in range(-23, 24) if n % 5]:
        m = ceil(al)
        ker = max(0, d - m + 1); coker = max(0, m - d - 1)
        Np = sum(1 for mu in range(-100, 101) if 0 <= mu < -al)
        Nm = sum(1 for mu in range(-100, 101) if -al < mu < 0)
        check(ker - coker == d + Np - Nm == d + 1 - m, "CP1 one point")

# ---------- 4. 平坦な対数計量（系 D:cor:flatlog，問 D_deg）----------
for trial in range(500):
    N = random.randint(1, 5)
    rs = [Fr(random.randint(-30, 30), random.choice([2, 3, 4, 7])) for _ in range(N - 1)]
    tot = random.randint(-4, 4)
    rs.append(Fr(tot) - sum(rs))            # deg V = Σ r_i は整数
    if any(frac(r) == 0 for r in rs): continue
    g = random.randint(0, 3)
    d = sum(rs)
    i1 = rs_index(d, g, rs)
    i2 = 1 - g - N + sum(frac(r) for r in rs)
    check(i1 == i2, "flatlog index")
    s = sum(frac(r) for r in rs)
    check(s.denominator == 1 and 1 <= s <= N - 1, "sum of fractional parts")
# CP^1, 0 と ∞，r と -r
for r in [Fr(n, 7) for n in range(-20, 21) if n % 7]:
    check(rs_index(0, 0, [r, -r]) == 0, "CP1 flat")

# ---------- 5. 捩れ Gauss-Bonnet の境界作用素（問 D_GB）----------
for a in [-1.0, -0.3, 0.0, 0.25, 1.0, 1.7]:
    ev_all = []
    for k in range(-5, 6):
        kap = k + a
        Dth = 1j * kap
        A = np.array([[0, Dth], [-Dth, 0]], dtype=complex)
        check(np.allclose(A, A.conj().T), "A self-adjoint")
        ev = np.sort(np.linalg.eigvalsh(A))
        check(np.allclose(ev, np.sort([kap, -kap])), "eigen ±(k+a)")
        ev_all += list(ev)
        # 指標族 σ(iλ+A)：根 λ = ±i(k+a)
        sig = np.diag([1, -1])
        for lam in [1j * kap, -1j * kap]:
            M = sig @ (1j * lam * np.eye(2) + A)
            check(abs(np.linalg.det(M)) < 1e-9, "indicial root")
    h = sum(1 for e in ev_all if abs(e) < 1e-12)
    check(h == (2 if abs(a - round(a)) < 1e-12 else 0), "h of GB")
    # η = 0（固有値が ±対称）
    check(np.allclose(np.sort(ev_all), -np.sort(ev_all)[::-1]), "eta=0 symmetric")
# 微分作用素の行列：(f,g) -> (p,q) を Fourier 成分 f=e^{ikθ}x^{iλ} で確かめる
for k in range(-3, 4):
    a = 0.37
    lam = 0.8 + 0.3j
    ds = 1j * lam   # ∂_s = x∂_x の作用
    Dth = 1j * (k + a)
    Mat = np.array([[ds, Dth], [Dth, -ds]])
    A = np.array([[0, Dth], [-Dth, 0]])
    sig = np.diag([1, -1])
    check(np.allclose(Mat, sig @ (ds * np.eye(2) + A)), "GB = σ(x∂x + A)")

# ---------- 6. 極座標の公式（命題 D:prop:logb, D:prop:local）----------
def num_check_polar():
    f = lambda z: np.exp(0.3 * z) * (1 + z * np.conj(z)) + z**2 * np.conj(z)
    z0 = 0.6 * np.exp(0.7j); hh = 1e-6
    dz = (f(z0 + hh) - f(z0 - hh)) / (2 * hh) / 2 - 1j * (f(z0 + 1j * hh) - f(z0 - 1j * hh)) / (2 * hh) / 2
    dzb = (f(z0 + hh) - f(z0 - hh)) / (2 * hh) / 2 + 1j * (f(z0 + 1j * hh) - f(z0 - 1j * hh)) / (2 * hh) / 2
    r0, t0 = abs(z0), np.angle(z0)
    F = lambda r, t: f(r * np.exp(1j * t))
    rdr = r0 * (F(r0 + hh, t0) - F(r0 - hh, t0)) / (2 * hh)
    dth = (F(r0, t0 + hh) - F(r0, t0 - hh)) / (2 * hh)
    check(abs(z0 * dz - 0.5 * (rdr - 1j * dth)) < 1e-5, "z∂z = (r∂r - i∂θ)/2")
    check(abs(np.conj(z0) * dzb - 0.5 * (rdr + 1j * dth)) < 1e-5, "zb∂zb")
    check(abs((z0 * dz + np.conj(z0) * dzb) - rdr) < 1e-5, "2Re z∂z = r∂r")
    check(abs(1j * (z0 * dz - np.conj(z0) * dzb) - dth) < 1e-5, "2Re(i z∂z) = ∂θ")
    # \bar z ∂_{\bar z} x^r = (r/2) x^r
    for r in [-1.3, 0.4, 2.0]:
        g = lambda z: abs(z)**r
        val = np.conj(z0) * ((g(z0 + hh) - g(z0 - hh)) / (2 * hh) / 2 + 1j * (g(z0 + 1j * hh) - g(z0 - 1j * hh)) / (2 * hh) / 2)
        check(abs(val - r / 2 * abs(z0)**r) < 1e-5, "zb∂zb x^r")
num_check_polar()

# ---------- 7. 重み x^α での Laurent 単項式の可積分性 ----------
for k in range(-3, 4):
    for al in [-2.5, -0.5, 0.5, 1.5]:
        # ∫_0^{1/2} x^{2k-2α-1} dx 有限 ⇔ k > α
        check(((2 * k - 2 * al) > 0) == (k > al), "Laurent weight")

# ---------- 8. 系 D:cor:bAPS の符号 ----------
for eta in [Fr(n, 6) for n in range(-12, 13)]:
    for h in range(0, 4):
        I = Fr(5)
        ind_p = I - (eta + h) / 2; ind_m = I - (eta - h) / 2
        check(ind_m - ind_p == h, "sign of bAPS")
        # D^-：ind_{±ε} D^- = -ind_{∓ε} D^+
        check(-ind_m == -I + (eta - h) / 2, "D^- formula")

print("check_D: all OK" if ok else "check_D: FAILURES")
