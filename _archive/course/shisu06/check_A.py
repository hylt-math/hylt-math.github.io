#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""指数定理 第6巻 担当 A（§1〜§2）の検算。

実行：python3 check_A.py   （numpy と標準ライブラリだけを使う）

確かめること
 [1] 襟の上の Clifford 代数：sigma = c(∂_u)、gamma(v) = c(v) sigma の関係式（命題 A:prop:bdryop）、
     体積元の式 gamma(f_1)...gamma(f_{n-1}) = i^{-m} Gamma（補題 A:lem:vol）。
     外積代数 Λ R^n（c(v) = v∧ - ι_v、ĉ(v) = v∧ + ι_v）で n = 2, 4, 6, 8 について。
 [2] 符号数作用素の境界作用素（命題 A:prop:sign）：
     Φ(φ) = (φ + Γφ)/√2 で Λ^*R^{n-1} と E^+ を同一視すると、
     Φ^{-1} gamma(f_j) Φ = (-1)^l ⋆_Y τ c_Y(f_j)   （n = 4l、τ = (-1)^{q(q+1)/2} on Λ^q）。
     偶数次 Λ^{2p} 上では (-1)^{l+p+1}(⋆ ext_j - ext_j ⋆)、すなわち B^ev の記号。
     J = Φ^{-1} ĉ(ν) Φ は gamma と可換で偶奇を入れ替える。
 [3] 2 次元の Λ^{0,•}（指数定理1 命題 3.27）：A = -i d/dθ（例 A:ex:dbar）。
 [4] 円柱の例（例 A:ex:cyl、問 A_jump、A_cyl）：
     APS の右辺 (a1-a0) - ξ(A_{a0}) - ξ(-A_{a1}) と ⌊a1⌋-⌊a0⌋-[a1∈Z]、
     モードごとの指数の和、核の次元。
 [5] η(A_a)(0) = 1-2a（0<a<1）を Σ sign(λ) erfc(|λ|√t) の t→0 で数値的に確かめる
     （指数定理1 例 7.13 の値。§1 で引用する）。
 [6] 平坦な T^3 の B^ev のシンボルの固有値（問 A_sign）：±|m|、対称なので η=0。
 [7] 1 次元の跡の不等式 μ|g(0)|^2 ≤ ∫(|g'|^2+μ^2|g|^2)（補題 A:lem:trace1d）と、
     e^{-μu} で等号。半円柱の L^2 ノルム Σ|h|^2/(2λ)。
 [8] S^1 の固有値の個数と Sobolev ノルムの同値の定数（問 A_count）。
"""
import itertools
import math
from fractions import Fraction

import numpy as np

OK = True


def check(cond, msg):
    global OK
    if not cond:
        OK = False
        print("  NG:", msg)
    return cond


# ---------------------------------------------------------------------------
# 外積代数 Λ R^n（複素係数）。基底は {1..n} の部分集合（昇順タプル）。
# ---------------------------------------------------------------------------
class Ext:
    def __init__(self, n):
        self.n = n
        self.basis = []
        for p in range(n + 1):
            for I in itertools.combinations(range(1, n + 1), p):
                self.basis.append(I)
        self.idx = {I: k for k, I in enumerate(self.basis)}
        self.N = len(self.basis)

    def deg(self, k):
        return len(self.basis[k])

    def ext(self, i):
        """e^i ∧"""
        M = np.zeros((self.N, self.N), dtype=complex)
        for k, I in enumerate(self.basis):
            if i in I:
                continue
            J = tuple(sorted(I + (i,)))
            s = (-1) ** sum(1 for a in I if a < i)
            M[self.idx[J], k] = s
        return M

    def iota(self, i):
        """ι_{e_i}（e^i∧ の随伴）"""
        return self.ext(i).conj().T

    def c(self, i):
        return self.ext(i) - self.iota(i)

    def chat(self, i):
        return self.ext(i) + self.iota(i)

    def star(self, order=None):
        """Hodge 星。order は正の向きの番号の並び（既定 1..n）。e^I ∧ ⋆e^I = vol。"""
        if order is None:
            order = list(range(1, self.n + 1))
        pos = {a: k for k, a in enumerate(order)}
        M = np.zeros((self.N, self.N), dtype=complex)
        for k, I in enumerate(self.basis):
            Ic = tuple(a for a in range(1, self.n + 1) if a not in I)
            perm = [pos[a] for a in I + Ic]
            M[self.idx[Ic], k] = perm_sign(perm)
        return M

    def degop(self):
        return np.diag([self.deg(k) for k in range(self.N)])


def perm_sign(p):
    p = list(p)
    s = 1
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                s = -s
    return s


def close(A, B, tol=1e-10):
    return np.allclose(A, B, atol=tol)


# ---------------------------------------------------------------------------
print("[1] 襟の Clifford 代数と体積元")
for n in (2, 4, 6, 8):
    m = n // 2
    L = Ext(n)
    I = np.eye(L.N)
    c = {i: L.c(i) for i in range(1, n + 1)}
    # Clifford 関係式 c(v)^2 = -|v|^2、c は歪 Hermite
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            check(close(c[i] @ c[j] + c[j] @ c[i], -2 * (i == j) * I), "Clifford relation")
        check(close(c[i].conj().T, -c[i]), "skew")
    # 正の向きの正規直交枠 (e_1,...,e_n)、e_1 = ν = 外向き単位法線 = -∂_u
    Gamma = (1j) ** m * np.linalg.multi_dot([c[i] for i in range(1, n + 1)])
    check(close(Gamma @ Gamma, I), "Gamma^2 = 1")
    sigma = -c[1]  # c(∂_u)
    check(close(sigma @ sigma, -I), "sigma^2=-1")
    check(close(sigma.conj().T, -sigma), "sigma^*=-sigma")
    check(close(sigma @ Gamma, -Gamma @ sigma), "sigma odd")
    gam = {j: c[j] @ sigma for j in range(2, n + 1)}  # gamma(f_j)、f_j = e_j
    for j in range(2, n + 1):
        check(close(gam[j], -sigma @ c[j]), "gamma = -sigma c")
        check(close(gam[j] @ Gamma, Gamma @ gam[j]), "gamma even")
        check(close(gam[j].conj().T, -gam[j]), "gamma skew")
        for k in range(2, n + 1):
            check(close(gam[j] @ gam[k] + gam[k] @ gam[j], -2 * (j == k) * I), "gamma Clifford")
    vol = np.linalg.multi_dot([gam[j] for j in range(2, n + 1)]) if n > 2 else gam[2]
    check(close(vol, (1j) ** (-m) * Gamma), "vol formula")
    print(f"  n={n}: gamma(f_1)...gamma(f_(n-1)) = i^(-m) Gamma  OK")

# ---------------------------------------------------------------------------
print("[2] 符号数作用素の境界作用素")
for n in (4, 8):
    l = n // 4
    m = n // 2
    L = Ext(n)
    I = np.eye(L.N)
    c = {i: L.c(i) for i in range(1, n + 1)}
    star = L.star()
    D = L.degop()
    # 指数定理1 命題 3.25(c)：Γ = i^{p(p-1)+m} ⋆ が i^m c_1...c_n と一致すること
    Gamma = (1j) ** m * np.linalg.multi_dot([c[i] for i in range(1, n + 1)])
    Gst = np.diag([(1j) ** (L.deg(k) * (L.deg(k) - 1) + m) for k in range(L.N)]) @ np.eye(L.N)
    Gamma2 = star @ np.diag([(1j) ** (L.deg(k) * (L.deg(k) - 1) + m) for k in range(L.N)])
    check(close(Gamma, Gamma2), "Gamma = i^{p(p-1)+m} star")
    sigma = -c[1]
    # ν を含まない形式 Λ^*Y（Y = span(e_2..e_n)、向き (e_2,...,e_n)）
    Yidx = [k for k, Ib in enumerate(L.basis) if 1 not in Ib]
    Ynu = [k for k, Ib in enumerate(L.basis) if 1 in Ib]
    P = np.zeros((len(Yidx), L.N))
    for a, k in enumerate(Yidx):
        P[a, k] = 1
    Phi = (I + Gamma) @ P.T / math.sqrt(2)  # Λ^*Y -> E^+
    check(close(Gamma @ Phi, Phi), "Phi lands in E^+")
    check(close(Phi.conj().T @ Phi, np.eye(len(Yidx))), "Phi isometric")
    Phinv = Phi.conj().T
    # Y の外積代数（番号 2..n を 1..n-1 に読み替える）
    LY = Ext(n - 1)
    starY = LY.star()
    tauY = np.diag([(-1) ** (LY.deg(k) * (LY.deg(k) + 1) // 2) for k in range(LY.N)])
    # Yidx の並びと LY.basis の並びを合わせる
    mapY = np.zeros((LY.N, len(Yidx)))
    for a, k in enumerate(Yidx):
        J = tuple(x - 1 for x in L.basis[k])
        mapY[LY.idx[J], a] = 1
    for j in range(2, n + 1):
        gj = c[j] @ sigma
        pulled = mapY @ (Phinv @ gj @ Phi) @ mapY.T
        cY = LY.c(j - 1)
        formula = (-1) ** l * starY @ tauY @ cY
        check(close(pulled, formula), f"A symbol formula j={j}")
        # 偶数次 2p 上で (-1)^{l+p+1}(⋆ ext - ext ⋆)
        extY = LY.ext(j - 1)
        for k in range(LY.N):
            q = LY.deg(k)
            if q % 2 == 0:
                p = q // 2
                v = np.zeros(LY.N)
                v[k] = 1
                lhs = pulled @ v
                rhs = (-1) ** (l + p + 1) * (starY @ extY @ v - extY @ starY @ v)
                check(close(lhs, rhs), "B^ev symbol")
    # J = Φ^{-1} ĉ(ν) Φ（ν = e_1）
    Jop = mapY @ (Phinv @ L.chat(1) @ Phi) @ mapY.T
    check(close(Jop @ Jop, np.eye(LY.N)), "J^2=1")
    Jform = np.diag([(1j) ** (LY.deg(k) * (LY.deg(k) - 1) + m) * (-1) ** LY.deg(k) for k in range(LY.N)])
    check(close(Jop, starY @ Jform), "J formula = i^{q(q-1)+m}(-1)^q ⋆_Y")
    for j in range(2, n + 1):
        gj = mapY @ (Phinv @ (c[j] @ sigma) @ Phi) @ mapY.T
        check(close(Jop @ gj, gj @ Jop), "J commutes with gamma")
    # ⋆_X(ν∧β) = ⋆_Y β と ⋆_X β = (-1)^q ν∧⋆_Y β
    nu = L.ext(1)
    for a, k in enumerate(Yidx):
        q = L.deg(k)
        v = np.zeros(L.N)
        v[k] = 1
        lhs = star @ (nu @ v)
        rhs = P.T @ mapY.T @ (starY @ (mapY @ P @ v))
        check(close(lhs, rhs), "star(nu^beta)")
        lhs2 = star @ v
        rhs2 = (-1) ** q * nu @ (P.T @ mapY.T @ (starY @ (mapY @ P @ v)))
        check(close(lhs2, rhs2), "star beta")
    # Y 上で d* の記号 -ι と ⋆ ext ⋆ の関係（奇数次元 Y、偶数次 q）：⋆ ext_j ⋆ = -ι_j ・ (-1)^{?}
    for j in range(1, n):
        extY = LY.ext(j)
        iotY = LY.iota(j)
        for k in range(LY.N):
            q = LY.deg(k)
            v = np.zeros(LY.N)
            v[k] = 1
            # ⋆⋆ = 1（奇数次元）
            check(close(starY @ starY @ v, v), "starstar")
            if q % 2 == 0:
                # d^* = ⋆ d ⋆ on even forms in odd dim  ⟺  -ι = ⋆ ext ⋆
                check(close(-iotY @ v, starY @ extY @ starY @ v), "d* = star d star (even)")
    print(f"  n={n} (l={l}): Φ^-1 γ(f_j) Φ = (-1)^l ⋆_Y τ c_Y(f_j)、偶数次で B^ev の記号、J の式  OK")

# ---------------------------------------------------------------------------
print("[3] 2 次元の Λ^{0,•}：A = -i d/dθ")
# 局所座標 x1 = ρ（外向き）、x2 = θ、z = ρ + iθ。基底 1 ∈ Λ^{0,0}、ε = dz̄/√2 ∈ Λ^{0,1}。
# Hermite 内積：|dx|=|dy|=1、dz̄ = dx - i dy なので |dz̄|^2 = 2。
# (dx)^{0,1} = dz̄/2、(dy)^{0,1} = i dz̄/2。c(v) = √2((v^♭)^{0,1}∧ - ι((v^♭)^{0,1}))。
# ι(β) は β∧ の随伴：ι(β)ε = <ε, β>（第 1 成分で線形）。
def c2(beta01):  # beta01 = (0,1) 部分の dz̄ の係数 b（β = b dz̄）
    b = beta01
    # 基底 (1, ε)。β∧1 = b dz̄ = b√2 ε。ι(β)ε = <ε, b dz̄> = conj(b)·<dz̄/√2, dz̄> = conj(b)·2/√2
    wedge = np.array([[0, 0], [b * math.sqrt(2), 0]], dtype=complex)
    iot = np.array([[0, np.conj(b) * 2 / math.sqrt(2)], [0, 0]], dtype=complex)
    return math.sqrt(2) * (wedge - iot)


c_rho = c2(0.5)  # (dx)^{0,1} = dz̄/2
c_th = c2(0.5j)  # (dy)^{0,1} = i dz̄/2
I2 = np.eye(2)
check(close(c_rho @ c_rho, -I2) and close(c_th @ c_th, -I2), "2D Clifford")
check(close(c_rho @ c_th + c_th @ c_rho, 0 * I2), "2D anticommute")
check(close(c_rho @ np.array([1, 0]), np.array([0, 1])), "c(∂_ρ)1 = ε")
sigma2 = -c_rho  # ∂_u = -∂_ρ
gam_th = c_th @ sigma2
check(close(gam_th[0, 0], -1j), "gamma(∂_θ) = -i on Λ^{0,0}")
# D^+ f = √2 (∂̄ f) = (∂_ρ + i ∂_θ) f ε = σ(∂_u + A) f  ⇒  A = -i ∂_θ
# 記号で確かめる：∂_ρ → iξ_ρ、∂_θ → iξ_θ
for xr, xt in [(1.0, 0.0), (0.3, -0.7), (-2.0, 1.5)]:
    lhs = (1j * xr + 1j * 1j * xt)  # (∂_ρ + i∂_θ) の記号（ε 成分）
    # σ(∂_u + A)：∂_u = -∂_ρ、A = -i∂_θ、σ 1 = -ε
    rhs = -1 * (-(1j * xr) + (-1j) * (1j * xt))
    check(abs(lhs - rhs) < 1e-12, "dbar boundary operator")
print("  γ(∂_θ) = -i、A = -i ∂_θ  OK")

# ---------------------------------------------------------------------------
print("[4] 円柱 [0,1]×S^1 の例")


def frac(a):
    return a - math.floor(a)


def xi(a):  # ξ(A_a) = (h + η)/2 = 1/2 - {a}
    return Fraction(1, 2) - (a - (a.numerator // a.denominator))


def floorF(a):
    return a.numerator // a.denominator


def isint(a):
    return a.denominator == 1


def mode_index(a0, a1):
    """ind = Σ_k (1 - [k+a0 ≥ 0] - [k+a1 ≤ 0])（条件の数で 1 から引く）"""
    lo = -int(abs(a0) + abs(a1)) - 5
    hi = int(abs(a0) + abs(a1)) + 5
    s = 0
    for k in range(lo, hi + 1):
        s += 1 - (1 if k + a0 >= 0 else 0) - (1 if k + a1 <= 0 else 0)
    return s


def kernel_dim(a0, a1):
    lo = -int(abs(a0) + abs(a1)) - 5
    hi = int(abs(a0) + abs(a1)) + 5
    return sum(1 for k in range(lo, hi + 1) if k + a0 < 0 < k + a1)


import random

random.seed(1)
vals = [Fraction(random.randint(-30, 30), random.choice([1, 2, 3, 4, 7])) for _ in range(300)]
for _ in range(2000):
    a0, a1 = random.choice(vals), random.choice(vals)
    h1 = 1 if isint(a1) else 0
    rhs_aps = (a1 - a0) - xi(a0) - (h1 - xi(a1))  # ξ(-A) = h - ξ(A)
    closed = floorF(a1) - floorF(a0) - h1
    check(rhs_aps == closed, f"APS RHS {a0} {a1}")
    check(mode_index(a0, a1) == closed, f"mode index {a0} {a1}")
    if a0 < a1:
        check(kernel_dim(a0, a1) == closed, f"kernel {a0} {a1}")
    if a0 == a1:
        check(closed == -h1, "constant a: ind = -h")
print("  APS の右辺 = ⌊a1⌋-⌊a0⌋-[a1∈Z] = モードごとの指数の和（2000 組）  OK")

# ---------------------------------------------------------------------------
print("[5] η(A_a)(0) = 1-2a の数値確認")
for a in (0.1, 0.25, 0.5, 0.8):
    for t in (1e-4, 1e-6):
        s = 0.0
        K = int(10 / math.sqrt(t)) + 10
        for k in range(-K, K + 1):
            lam = k + a
            s += math.copysign(1.0, lam) * math.erfc(abs(lam) * math.sqrt(t))
        check(abs(s - (1 - 2 * a)) < 1e-2, f"eta a={a} t={t} got {s}")
    print(f"  a={a}: Σ sign erfc(|λ|√t) ≈ {s:.6f}、1-2a = {1-2*a:.6f}")

# ---------------------------------------------------------------------------
print("[6] 平坦な T^3 の B^ev（l=1）のシンボルの固有値")
LY = Ext(3)
starY = LY.star()
ev_idx = [k for k in range(LY.N) if LY.deg(k) % 2 == 0]
for msamp in [(1, 0, 0), (1, 2, -1), (0, 3, 4), (2, -2, 1)]:
    # d → i Σ m_j e^j∧、⋆ は定数
    Sd = sum(1j * msamp[j - 1] * LY.ext(j) for j in (1, 2, 3))
    # B^ev φ = (-1)^{l+p+1}(⋆ d - d ⋆)φ、l=1
    B = np.zeros((LY.N, LY.N), dtype=complex)
    for k in ev_idx:
        p = LY.deg(k) // 2
        v = np.zeros(LY.N)
        v[k] = 1
        B[:, k] = (-1) ** (1 + p + 1) * (starY @ Sd @ v - Sd @ starY @ v)
    Bev = B[np.ix_(ev_idx, ev_idx)]
    check(close(Bev, Bev.conj().T), "B^ev Hermitian symbol")
    norm = math.sqrt(sum(x * x for x in msamp))
    check(close(Bev @ Bev, norm ** 2 * np.eye(len(ev_idx))), "B^2 = |m|^2")
    w = np.sort(np.linalg.eigvalsh(Bev))
    check(close(w, np.array([-norm, -norm, norm, norm])), "eigs ±|m| twice")
print("  B^ev のシンボルは Hermite、2 乗は |m|^2、固有値 ±|m|（各 2 重）  OK")

# ---------------------------------------------------------------------------
print("[7] 1 次元の跡の不等式と半円柱の L^2 ノルム")
u = np.linspace(0, 40, 400001)
du = u[1] - u[0]


def integ(f):
    return float(np.sum((f[1:] + f[:-1]) / 2) * du)


for mu in (1.0, 2.5, 7.0):
    g = np.exp(-mu * u)
    lhs = mu * 1.0
    rhs = integ(mu ** 2 * g ** 2 + (mu * g) ** 2)
    check(abs(lhs - rhs) < 1e-4, "equality e^{-mu u}")
    for test in [np.exp(-u) * np.cos(3 * u), (1 + u) * np.exp(-2 * u), 1 / (1 + u) ** 2]:
        gp = np.gradient(test, du)
        check(mu * abs(test[0]) ** 2 <= integ(np.abs(gp) ** 2 + mu ** 2 * np.abs(test) ** 2) + 1e-6, "trace ineq")
    lam = mu
    check(abs(integ(np.exp(-2 * lam * u)) - 1 / (2 * lam)) < 1e-6, "L2 norm e^{-λu}")
print("  μ|g(0)|^2 ≤ ∫(|g'|^2+μ^2|g|^2)、e^{-μu} で等号、∫e^{-2λu} = 1/(2λ)  OK")

# ---------------------------------------------------------------------------
print("[8] S^1 の固有値の個数と Sobolev ノルムの同値")
for a in (0.0, 0.3, -1.7, 2.5):
    for Lam in (0.2, 1.0, 3.3, 10.0, 57.5):
        cnt = sum(1 for k in range(-200, 201) if abs(k + a) <= Lam)
        check(cnt <= 2 * Lam + 1, f"count a={a} Λ={Lam}")
    for k in range(-500, 501):
        lam = k + a
        r1 = (1 + lam ** 2) / (1 + k ** 2)
        check(r1 <= 2 * (1 + a * a) + 1e-12 and 1 / r1 <= 2 * (1 + a * a) + 1e-12, "Peetre constants")
print("  #{|k+a| ≤ Λ} ≤ 2Λ+1、(1+(k+a)^2) ≤ 2(1+a^2)(1+k^2) と逆向き  OK")

# ---------------------------------------------------------------------------
print("[9] 問 A_sign(c)：T^3 の B^ev = iK、K(c,v)=(-m·v, cm+m×v)、(iK)^2=|m|^2、固有値 ±|m| が 2 重")
rng = np.random.default_rng(7)
for _ in range(50):
    m = rng.integers(-4, 5, size=3).astype(float)
    cross = np.array([[0, -m[2], m[1]], [m[2], 0, -m[0]], [-m[1], m[0], 0]])
    K = np.zeros((4, 4))
    K[0, 1:] = -m
    K[1:, 0] = m
    K[1:, 1:] = cross
    M = 1j * K
    check(np.allclose(M, M.conj().T), "iK Hermitian")
    check(np.allclose(M @ M, (m @ m) * np.eye(4)), "(iK)^2=|m|^2")
    ev = np.sort(np.linalg.eigvalsh(M))
    r = np.sqrt(m @ m)
    check(np.allclose(ev, [-r, -r, r, r]), "eigs ±|m| x2")
    # 微分形式で直接：φ=c e^{imx}, β=⋆v e^{imx} として (a) の式を計算し K と比べる
    c = rng.normal() + 1j * rng.normal(); v = rng.normal(size=3) + 1j * rng.normal(size=3)
    first = -1j * (m @ v)                      # -⋆dβ = -i m·v
    second = 1j * c * m + 1j * np.cross(m, v)  # ⋆dφ + d⋆β を ⋆ で 1 形式に戻したもの
    check(np.allclose(np.concatenate([[first], second]), M @ np.concatenate([[c], v])), "B^ev = iK")
print("  OK")

print()
print("ALL OK" if OK else "SOME CHECKS FAILED")
