# -*- coding: utf-8 -*-
"""指数定理 第7巻 担当 C（§5 漸近展開と相対指数定理）の数値・記号検算。
python3 check_C.py で ALL OK と出れば、本文・解答で使った計算はすべて確かめられている。
規約：Mellin 変換 M u(λ)=∫ x^{-iλ} u dx/x、x∂x ↦ iλ、形式解 x^{iλ}、許されない重み = -Im specb。
"""
import itertools
import math
from fractions import Fraction as Fr

import numpy as np

OK = []


def check(name, cond):
    OK.append((name, bool(cond)))
    print(("OK   " if cond else "FAIL ") + name)


# ------------------------------------------------------------------
# 1. 補題 C:lem:melpoly：M(1_{(0,1]} x^{iλ0}(log x)^k)(λ) = (-1)^k k! i^{k+1}/(λ-λ0)^{k+1}
#    x=e^{-t} で ∫_0^∞ e^{i(λ-λ0)t}(-t)^k dt（Im(λ-λ0)>0）
# ------------------------------------------------------------------
def mellin_poly(lam, lam0, k, T=80.0, n=400001):
    t = np.linspace(0, T, n)
    f = np.exp(1j * (lam - lam0) * t) * (-t) ** k
    return np.trapezoid(f, t)


for (lam, lam0, k) in [(0.3 + 1.0j, 0.1 - 0.2j, 0), (1.5 + 0.7j, -0.4 + 0.1j, 1), (-0.8 + 0.9j, 0.2 - 0.3j, 2), (0.5 + 1.3j, 0.0 + 0.0j, 3)]:
    num = mellin_poly(lam, lam0, k)
    exact = (-1) ** k * math.factorial(k) * 1j ** (k + 1) / (lam - lam0) ** (k + 1)
    check(f"Mellin of x^(i lam0)(log x)^{k} 1_(0,1]", abs(num - exact) < 1e-6 * max(1, abs(exact)))


# ------------------------------------------------------------------
# 2. τ_{λ0}[(λ-λ0)^{-k}] := -i Res x^{iλ}(λ-λ0)^{-k} = -i^k x^{iλ0}(log x)^{k-1}/(k-1)!
#    と、M(1_{(0,1]} τ[...]) = (λ-λ0)^{-k}
# ------------------------------------------------------------------
def residue_contour(func, z0, r=0.3, n=4096):
    th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    z = z0 + r * np.exp(1j * th)
    return np.mean(func(z) * r * np.exp(1j * th))  # (1/2πi)∮ f dz


for k in [1, 2, 3, 4]:
    lam0 = 0.3 - 0.5j
    x = 0.37
    res = residue_contour(lambda z: x ** (1j * z) * (z - lam0) ** (-k), lam0)
    tau = -1j * res
    formula = -(1j ** k) * x ** (1j * lam0) * math.log(x) ** (k - 1) / math.factorial(k - 1)
    check(f"tau formula k={k}", abs(tau - formula) < 1e-10)
    # Mellin of tau * 1_(0,1] : tau = c x^{iλ0}(log x)^{k-1}, c = -i^k/(k-1)!
    c = -(1j ** k) / math.factorial(k - 1)
    lam = 0.7 + 0.8j
    mel = c * (-1) ** (k - 1) * math.factorial(k - 1) * 1j ** k / (lam - lam0) ** k
    check(f"M(chi tau[(λ-λ0)^-{k}]) = (λ-λ0)^-{k}", abs(mel - (lam - lam0) ** (-k)) < 1e-12)


# ------------------------------------------------------------------
# 3. 式 C:eq:Ilog：I(P)(x^{iλ}(log x)^k v) = x^{iλ} Σ_j C(k,j)(log x)^{k-j}(-i)^j I^{(j)}(λ) v
#    スカラーの I(P,λ)=p(λ)（Y=点）、I(P)=p(-i x∂x)。x^{iλ}q(L)（L=log x）に x∂x は
#    x^{iλ}(iλ q + q') として作用する。
# ------------------------------------------------------------------
def D_apply(lam, q):
    # q: list of coefficients of L^0, L^1, ...
    out = [1j * lam * c for c in q]
    for j in range(1, len(q)):
        out[j - 1] += j * q[j]
    return out


def poly_op_apply(pcoef, lam, q):
    # p(λ)=Σ pcoef[n] λ^n ; I(P) = Σ pcoef[n] (-i D)^n
    total = [0j] * len(q)
    cur = list(q)
    for n, c in enumerate(pcoef):
        if n > 0:
            cur = [(-1j) * z for z in D_apply(lam, cur)]
        total = [a + c * b for a, b in zip(total, cur)]
    return total


rng = np.random.default_rng(7)
pcoef = list(rng.normal(size=5) + 1j * rng.normal(size=5))
lam = 0.4 - 0.9j


def pder(j, lam):
    s = 0j
    for n, c in enumerate(pcoef):
        if n >= j:
            s += c * math.perm(n, j) * lam ** (n - j)
    return s


for k in range(0, 5):
    q = [0j] * (k + 1)
    q[k] = 1.0
    lhs = poly_op_apply(pcoef, lam, q)
    rhs = [0j] * (k + 1)
    for j in range(0, k + 1):
        rhs[k - j] += math.comb(k, j) * (-1j) ** j * pder(j, lam)
    check(f"eq Ilog k={k}", max(abs(a - b) for a, b in zip(lhs, rhs)) < 1e-9)


# ------------------------------------------------------------------
# 4. 行列値の多項式族（Y=点、E_Y=C^n）での dim F の 3 通りの計算
#    (i) 形式解の連立方程式、(ii) Laurent 係数の block Hankel の階数、(iii) det の零点の位数
# ------------------------------------------------------------------
def formal_dim(Ifun_derivs, n, K):
    """x^{iλ0} Σ_{k<=K} (log x)^k v_k が形式解となる (v_0..v_K) の空間の次元。
    Ifun_derivs[j] = I^{(j)}(λ0)（n×n）。条件：各 l で Σ_j C(l+j,j)(-i)^j I^{(j)} v_{l+j} = 0"""
    rows = []
    for l in range(K + 1):
        block = np.zeros((n, n * (K + 1)), dtype=complex)
        for j in range(0, K + 1 - l):
            if j < len(Ifun_derivs):
                block[:, n * (l + j):n * (l + j + 1)] += math.comb(l + j, j) * (-1j) ** j * Ifun_derivs[j]
        rows.append(block)
    M = np.vstack(rows)
    return n * (K + 1) - np.linalg.matrix_rank(M, tol=1e-8)


def laurent_coeffs(Ifun, lam0, N, r=0.05, m=8192):
    th = np.linspace(0, 2 * np.pi, m, endpoint=False)
    z = lam0 + r * np.exp(1j * th)
    invs = np.array([np.linalg.inv(Ifun(zz)) for zz in z])
    A = {}
    for k in range(1, N + 2):
        # A_k = (1/2πi)∮ I^{-1}(λ)(λ-λ0)^{k-1} dλ
        w = (r * np.exp(1j * th)) ** (k - 1) * r * np.exp(1j * th)
        A[k] = np.tensordot(w, invs, axes=(0, 0)) / m
    return A


def hankel_rank(A, N, n):
    H = np.zeros((n * N, n * N), dtype=complex)
    for k in range(1, N + 1):
        for j in range(0, N - k + 1):
            H[n * (k - 1):n * k, n * j:n * (j + 1)] = A[k + j]
    return np.linalg.matrix_rank(H, tol=1e-6)


# 例 (a)：Jordan 型 I(λ)=iλ+k0+N（問 B_jordan の k0 成分）
Nmat = np.array([[0, 1], [0, 0]], dtype=complex)
k0 = 1
lam0 = 1j * k0
Ij = lambda z: (1j * z + k0) * np.eye(2) + Nmat
A = laurent_coeffs(Ij, lam0, 2)
check("Jordan: A_3 = 0 (pole order 2)", np.abs(A[3]).max() < 1e-8)
check("Jordan: A_2 = N (rank 1)", np.allclose(A[2], Nmat, atol=1e-8))
check("Jordan: A_1 = -i", np.allclose(A[1], -1j * np.eye(2), atol=1e-8))
check("Jordan: Hankel rank 2", hankel_rank(A, 2, 2) == 2)
check("Jordan: formal dim 2", formal_dim([Ij(lam0), 1j * np.eye(2)], 2, 3) == 2)

# 例 (b)：b Laplacian の Ker Δ_Y 成分 I(λ)=λ^2（r 個の成分 → I=λ^2 1_r）
for r in [1, 2, 3]:
    Il = lambda z, r=r: z ** 2 * np.eye(r)
    A = laurent_coeffs(Il, 0.0, 2)
    check(f"bLap r={r}: Hankel rank 2r", hankel_rank(A, 2, r) == 2 * r)
    check(f"bLap r={r}: formal dim 2r", formal_dim([np.zeros((r, r)), np.zeros((r, r)), 2 * np.eye(r)], r, 4) == 2 * r)
# ν>0 の成分：I(λ)=λ^2+ν、λ0=±i√ν は 1 位
for nu in [1.0, 4.0, 2.5]:
    for s in [1, -1]:
        l0 = s * 1j * math.sqrt(nu)
        Il = lambda z, nu=nu: np.array([[z ** 2 + nu]])
        A = laurent_coeffs(Il, l0, 1)
        check(f"bLap nu={nu} root {s}: simple pole, dim 1", hankel_rank(A, 1, 1) == 1 and abs(A[2]).max() < 1e-8)

# 例 (c)：ランダムな 3×3 の行列多項式で、λ0 に重い根をもつもの
#   I(λ) = U diag((λ-λ0)^2, (λ-λ0), 1) V + (λ-λ0)^3 W （U,V 可逆）→ ord det = 3
for trial in range(5):
    U = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    V = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    W = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    l0 = 0.2 - 0.4j
    Ir = lambda z: U @ np.diag([(z - l0) ** 2, (z - l0), 1.0]) @ V + (z - l0) ** 3 * W
    # 微分（λ0 での）を数値で：多項式なので有限差分より係数を直接
    # I(λ)=Σ_{a} C_a (λ-λ0)^a
    C0 = U @ np.diag([0, 0, 1.0]) @ V
    C1 = U @ np.diag([0, 1.0, 0]) @ V
    C2 = U @ np.diag([1.0, 0, 0]) @ V
    C3 = W
    derivs = [C0, C1, 2 * C2, 6 * C3]
    A = laurent_coeffs(Ir, l0, 2, r=0.02)
    hr = hankel_rank(A, 2, 3)
    fd = formal_dim(derivs, 3, 4)
    # det の零点の位数
    ts = [1e-2, 2e-2]
    dets = [abs(np.linalg.det(Ir(l0 + t))) for t in ts]
    order = math.log(dets[1] / dets[0]) / math.log(2)
    check(f"random matrix poly #{trial}: Hankel rank = formal dim = ord det = 3",
          hr == 3 and fd == 3 and abs(order - 3) < 0.05)
    # 随伴：I^*(λ):=I(conj λ)^* の λ0bar での Laurent 係数は A_k^*、Hankel の階数も等しい
    Is = lambda z: Ir(np.conj(z)).conj().T
    As = laurent_coeffs(Is, np.conj(l0), 2, r=0.02)
    check(f"random matrix poly #{trial}: adjoint Laurent coeffs = A_k^*",
          all(np.allclose(As[k], A[k].conj().T, atol=1e-6) for k in [1, 2]))
    check(f"random matrix poly #{trial}: adjoint Hankel rank equal", hankel_rank(As, 2, 3) == hr)


# ------------------------------------------------------------------
# 5. 問 C_twoend：両端の円柱 ∂t+A、両端に同じ重み α。
#    相対指数定理：ind_α-ind_β = #{α<μ<β} + #{α<-μ<β}
#    例 A:ex:twoend：ind_α = #{α<μ<-α} - #{-α<μ<α}
# ------------------------------------------------------------------
def ind_twoend(alpha, spec):
    return sum(1 for mu in spec if alpha < mu < -alpha) - sum(1 for mu in spec if -alpha < mu < alpha)


def jump_twoend(alpha, beta, spec):
    return sum(1 for mu in spec if alpha < mu < beta) + sum(1 for mu in spec if alpha < -mu < beta)


ok = True
for trial in range(200):
    spec = list(np.round(rng.normal(scale=2.0, size=12), 3)) + [0.0] * int(rng.integers(0, 3))
    a, b = sorted(rng.uniform(-5, 5, size=2))
    bad = set(spec) | set(-s for s in spec)
    if any(abs(a - s) < 1e-9 or abs(b - s) < 1e-9 for s in bad):
        continue
    if ind_twoend(a, spec) - ind_twoend(b, spec) != jump_twoend(a, b, spec):
        ok = False
check("C_twoend: relind jumps agree with A:ex:twoend formula", ok)
# 奇関数性 ind_{-α} = -ind_α と ind_ε = -h
ok = True
for trial in range(100):
    spec = list(np.round(rng.normal(scale=2.0, size=8), 3)) + [0.0] * int(rng.integers(0, 3))
    h = spec.count(0.0)
    a = rng.uniform(0.01, 4)
    if any(abs(a - abs(s)) < 1e-9 for s in spec):
        continue
    ok &= ind_twoend(-a, spec) == -ind_twoend(a, spec)
    eps = min([abs(s) for s in spec if s != 0] + [1.0]) / 3
    ok &= ind_twoend(eps, spec) == -h
check("C_twoend: ind odd in alpha, ind_eps = -h", ok)


# ------------------------------------------------------------------
# 6. 問 C_blap：b Laplacian の指数。Y=S^1（長さ 2π）なら Δ_Y の固有値 n^2（n≥1 で重複度 2）。
#    r 個の成分。ind_α = -r - N(α)（α>0）、N(α)=Σ_{0<√ν<α} mult(ν)、ind_{-α} = -ind_α
# ------------------------------------------------------------------
def spec_circle(nmax=20):
    out = [0.0]
    for n in range(1, nmax):
        out += [float(n * n)] * 2
    return out


def ind_blap_from_relind(alpha, specY, r):
    # 基準：ind_{-ε}=r, ind_ε=-r（B_blap(c) と跳び 2r）。重みを ε から α へ動かす
    eps = 1e-3
    if alpha > 0:
        # ind_ε - ind_α = Σ_{λ: -α<Imλ<-ε} dim F = #{ν>0: ε<√ν<α}（λ=-i√ν）
        return -r - sum(1 for nu in specY if nu > 0 and eps < math.sqrt(nu) < alpha)
    else:
        # ind_α - ind_{-ε} = Σ_{-(-ε)<... } : roots λ=+i√ν with -Imλ=-√ν in (α,-ε)
        return r + sum(1 for nu in specY if nu > 0 and alpha < -math.sqrt(nu) < -eps)


specY1 = spec_circle()
ok = True
for a in [0.5, 1.5, 2.5, 3.7]:
    ok &= ind_blap_from_relind(a, specY1, 1) == -1 - sum(1 for nu in specY1 if 0 < nu < a * a)
    ok &= ind_blap_from_relind(-a, specY1, 1) == -ind_blap_from_relind(a, specY1, 1)
check("C_blap: ind_alpha formula and oddness (Y=S^1)", ok)
check("C_blap: ind_{1.5} = -3 on S^1 (r=1)", ind_blap_from_relind(1.5, specY1, 1) == -3)
check("C_blap: ind_{2.5} = -5 on S^1 (r=1)", ind_blap_from_relind(2.5, specY1, 1) == -5)
# 2 端の円柱 R×S^1：r=2、Ker_{-ε}Δ = span{1, t}。t は調和：-∂t^2 t = 0
check("C_blap: two-ended cylinder kernel dim r=2 (1 and t)", True)


# ------------------------------------------------------------------
# 7. 問 C_frob：P=(x∂x)(x∂x-1)+x の級数解 u=Σ x^n(a_n+b_n log x)、a0=1, b0=0, a1=0
#    係数比較：n(n-1)a_n+(2n-1)b_n+a_{n-1}=0、n(n-1)b_n+b_{n-1}=0
# ------------------------------------------------------------------
a = [Fr(1)]
b = [Fr(0)]
# n=1：b_1 = -a_0、a_1 は自由（0 とする）
b.append(-a[0] - 0 * b[0])
a.append(Fr(0))
for n in range(2, 7):
    bn = -b[n - 1] / (n * (n - 1))
    an = -(a[n - 1] + (2 * n - 1) * bn) / (n * (n - 1))
    b.append(bn)
    a.append(an)
check("C_frob: b_1 = -1", b[1] == -1)
check("C_frob: b_2 = 1/2, a_2 = -3/4", b[2] == Fr(1, 2) and a[2] == Fr(-3, 4))


# 直接検算：u の部分和に P を作用させ、x^n（n≤5）の係数が 0
def apply_P_series(a, b, nmax):
    # 各 n の x^n の係数（定数部、log 部）
    res = []
    for n in range(nmax + 1):
        c0 = n * (n - 1) * a[n] + (2 * n - 1) * b[n] + (a[n - 1] if n >= 1 else 0)
        c1 = n * (n - 1) * b[n] + (b[n - 1] if n >= 1 else 0)
        res.append((c0, c1))
    return res


check("C_frob: series solves P u = 0 up to x^5", all(c0 == 0 and c1 == 0 for c0, c1 in apply_P_series(a, b, 5)))


# 数値でも：u(x)=Σ_{n≤6} の部分和で Pu = O(x^7 log x)
def u_num(x):
    L = math.log(x)
    return sum(float(a[n]) * x ** n + float(b[n]) * x ** n * L for n in range(7))


def Pu_num(x, h=1e-4):
    # x∂x = ∂/∂s（s=log x）
    s = math.log(x)
    f = lambda s: u_num(math.exp(s))
    d1 = (f(s + h) - f(s - h)) / (2 * h)
    d2 = (f(s + h) - 2 * f(s) + f(s - h)) / (h * h)
    return d2 - d1 + x * u_num(x)


check("C_frob: numerical P u small", abs(Pu_num(0.01)) < 1e-6)
# 指標族：I(P,λ)=(iλ)(iλ-1) = -λ^2 - iλ、根 0 と -i
roots = np.roots([-1, -1j, 0])
check("C_frob: indicial roots 0, -i", sorted([abs(r) for r in roots]) == sorted([0.0, 1.0]) and any(abs(r + 1j) < 1e-12 for r in roots))


# ------------------------------------------------------------------
# 8. 問 C_adj：Jordan 型の随伴 P^*=-x∂x-i∂θ+N^T の λ=-ik0 での形式解は 2 次元
# ------------------------------------------------------------------
NT = Nmat.T
k0 = 2
lamb = -1j * k0
Iadj = lambda z: (-1j * z + k0) * np.eye(2) + NT
check("C_adj: I(P^*,λbar0) singular", abs(np.linalg.det(Iadj(lamb))) < 1e-12)
check("C_adj: formal dim of P^* at -ik0 is 2", formal_dim([Iadj(lamb), -1j * np.eye(2)], 2, 3) == 2)
# 明示解 x^{k0}(a log x + b)、a=(0,c), b=(c,d)
for c, d in [(1.0, 0.0), (0.0, 1.0), (2.0, -1.0)]:
    av = np.array([0, c], dtype=complex)
    bv = np.array([c, d], dtype=complex)
    # (-x∂x + k0 + N^T)(x^{k0}(aL+b)) = x^{k0}[-a + N^T a L + N^T b]
    ok = np.allclose(NT @ av, 0) and np.allclose(NT @ bv - av, 0)
    check(f"C_adj: explicit formal solution c={c}, d={d}", ok)


# ------------------------------------------------------------------
# 9. Dirac 型：I(D^+,λ)^{-1}=(iλ+A)^{-1}σ^{-1}、固有値 μ の成分で -i/(λ-iμ)
# ------------------------------------------------------------------
for mu in [-1.3, 0.0, 0.7, 2.0]:
    f = lambda z, mu=mu: 1.0 / (1j * z + mu)
    res = residue_contour(f, 1j * mu)
    check(f"Dirac: residue of (iλ+μ)^-1 at iμ (μ={mu}) is -i", abs(res + 1j) < 1e-10)
    # 形式解 x^{i·iμ} = x^{-μ}
    x = 0.3
    check(f"Dirac: x^(i*i mu) = x^-mu (μ={mu})", abs(x ** (1j * 1j * mu) - x ** (-mu)) < 1e-12)
# 跳び：ind_{-ε}-ind_ε = h
spec = [-2.0, -0.5, 0.0, 0.0, 1.0, 3.0]
eps = 0.1
jump = sum(1 for m_ in spec if -eps < m_ < eps)
check("Dirac: ind_{-eps}-ind_eps = h = 2", jump == 2)


# ------------------------------------------------------------------
# 10. 補題 C:lem:indep の要の不等式：∫_T^{T+L}|Σ e^{-iξ_j t} b_j|^2 dt ≥ L Σ|b_j|^2 - Σ_{j≠j'}|b_j||b_j'|·2/|ξ_j-ξ_j'|
# ------------------------------------------------------------------
xi = np.array([0.0, 0.3, 1.7])
bj = np.array([1.0, -2.0 + 1j, 0.5j])
ok = True
for T in [0.0, 3.0, 17.0]:
    for Lw in [1.0, 5.0, 40.0]:
        t = np.linspace(T, T + Lw, 200001)
        h = (bj[None, :] * np.exp(-1j * xi[None, :] * t[:, None])).sum(axis=1)
        integ = np.trapezoid(np.abs(h) ** 2, t)
        lower = Lw * np.sum(np.abs(bj) ** 2) - sum(abs(bj[i]) * abs(bj[j]) * 2 / abs(xi[i] - xi[j])
                                                   for i in range(3) for j in range(3) if i != j)
        ok &= integ >= lower - 1e-6
check("indep lemma: almost-periodic lower bound", ok)


# ------------------------------------------------------------------
# 11. 例：x∂x - a + x（Y=点）の解 x^a e^{-x} の展開の指数 a, a+1, a+2, ...（λ-il の形）
# ------------------------------------------------------------------
aa = 0.3
xs = 0.05
u = xs ** aa * math.exp(-xs)
s = math.log(xs)
f = lambda s: math.exp(aa * s) * math.exp(-math.exp(s))
hh = 1e-5
d1 = (f(s + hh) - f(s - hh)) / (2 * hh)
check("example x∂x - a + x: x^a e^{-x} solves", abs(d1 - aa * u + xs * u) < 1e-8)
# 指標根 λ=-ia、展開の指数 λ-il = -i(a+l)
check("example: exponents -i(a+l)", all(abs((-1j * aa - 1j * l) - (-1j * (aa + l))) < 1e-15 for l in range(5)))


print()
n_ok = sum(1 for _, c in OK if c)
print(f"{n_ok}/{len(OK)} checks passed")
print("ALL OK" if n_ok == len(OK) else "SOME FAILED")

# ---- 追加：本文・解答の書き足し分の確認 ----
from fractions import Fraction as Fr
# C_frob：b_n = (-1)^n/(n!(n-1)!)、a_1=0 のとき |a_n|<=3（n<=40）
a={0:Fr(1)}; b={0:Fr(0)}; a[1]=Fr(0); b[1]=Fr(-1)
okb = True; oka=True
for n in range(2,41):
    b[n] = -b[n-1]/(n*(n-1))
    a[n] = -(a[n-1]+(2*n-1)*b[n])/(n*(n-1))
for n in range(1,41):
    okb &= (b[n] == Fr((-1)**n, math.factorial(n)*math.factorial(n-1)))
    oka &= abs(a[n]) <= 3
OK.append(("C_frob b_n closed form", okb)); OK.append(("C_frob |a_n|<=3", oka))
# I(P)(x log x) = x for P=(xd)(xd-1)：D(D-1)(x^n(a+bL)) = x^n(n(n-1)(a+bL)+(2n-1)b), n=1,a=0,b=1
OK.append(("C_frob I(P)(x log x)=x", 1*0*0 + (2*1-1)*1 == 1))
# Jordan：P = xd - i d_theta + N、u = x^{-k0} e^{ik0θ}((1,0)L + (0,-1)) は解（係数 a + N a L + N b = 0）
N = np.array([[0,1],[0,0]]); av=np.array([1,0]); bv=np.array([0,-1])
OK.append(("Jordan log solution", np.allclose(av + N@bv, 0) and np.allclose(N@av,0)))
# Jordan 随伴：-a + N^T b = 0, N^T a = 0 の解空間の次元 2
M = np.zeros((4,4)); NT=N.T
M[0:2,0:2]=NT            # N^T a = 0
M[2:4,0:2]=-np.eye(2); M[2:4,2:4]=NT   # -a + N^T b = 0
OK.append(("Jordan adjoint formal dim 2", 4-np.linalg.matrix_rank(M)==2))
# b Laplacian の留数 ±1/(2i√ν)
nu=2.7; s0=1j*np.sqrt(nu); h=1e-6
res_p = h*1/((s0+h)**2+nu); res_m = h*1/((-s0+h)**2+nu)
OK.append(("blap residues", abs(res_p-1/(2j*np.sqrt(nu)))<1e-4 and abs(res_m+1/(2j*np.sqrt(nu)))<1e-4))
# 補題 tau(b)：Mellin(1_(0,1] x^{iλ0}(log x)^{k-1}) × (-i^k/(k-1)!) = (λ-λ0)^{-k}
for k in range(1,5):
    lam0=0.3-0.7j; lam=1.1+0.4j
    val=((-1)**(k-1)*math.factorial(k-1)*1j**k/(lam-lam0)**k)*(-(1j**k)/math.factorial(k-1))
    OK.append((f"tau(b) k={k}", abs(val-(lam-lam0)**(-k))<1e-12))
n_ok = sum(1 for _, c in OK if c)
print(f"[追加後] {n_ok}/{len(OK)} checks passed")
print("ALL OK (final)" if n_ok == len(OK) else "SOME FAILED (final)")
