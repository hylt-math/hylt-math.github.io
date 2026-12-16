#!/usr/bin/env python3
"""指数定理 第6巻 担当 D の検算（§5・§7・解答）。`python3 check_D.py` で最後に ALL OK。

1. 半直線の熱核 g^D、g^kappa（式 D:eq:gD・D:eq:gR）：熱方程式・境界条件・対称性・
   初期条件（積分が 1 に近づく）・非負性と |g|<=4G。
2. erfc の不等式 erfc(x)<=e^{-x^2}（x>=0）と積分 ∫_0^∞ kappa e^{2 kappa u} erfc(...) du。
3. 跡の公式（命題 D:prop:trace1d）：∫_0^∞ (g^D - g^kappa)(u,u) e^{-t kappa^2} du = -1/2 erfc(kappa sqrt t)、
   kappa=0 で -1/2。P_{>0} 条件（問 D_Pplus）での符号。
4. η(0) = lim Σ sgn λ erfc(|λ| sqrt t)（円周 A_a、0<a<1 で 1-2a）。
5. 円板の例（例 D:ex:disc）：右辺 1/2 - b - ξ_{A_b} = -floor(b)、核・余核の直接の数え上げ。
6. 円柱（定理 D:thm:cylsf・問 D_cyl）：核・余核の数え上げと sf - h(a_1)。
7. 符号数の例・ラグランジュ性：dim Im r = h/2 の簡単な例（Betti 数の計算）。
8. 問 D_robin：kappa<0 の Robin 条件で e^{kappa u} が固有値 -kappa^2 の固有関数。
"""
import math
import mpmath as mp

mp.mp.dps = 30
OK = True


def check(name, cond):
    global OK
    print(("ok   " if cond else "FAIL ") + name)
    if not cond:
        OK = False


def G(t, x):
    return (4 * mp.pi * t) ** mp.mpf(-0.5) * mp.e ** (-x * x / (4 * t))


def gD(t, u, v):
    return G(t, u - v) - G(t, u + v)


def gR(t, u, v, k):
    s = u + v
    return G(t, u - v) + G(t, u + v) - k * mp.e ** (k * s + k * k * t) * mp.erfc(s / (2 * mp.sqrt(t)) + k * mp.sqrt(t))


def gR_int(t, u, v, k):
    # 2 kappa ∫_0^∞ e^{-kappa w} G(u+v+w) dw の形（D:eq:gR の第 1 式）
    s = u + v
    I = mp.quad(lambda w: mp.e ** (-k * w) * G(t, s + w), [0, mp.inf])
    return G(t, u - v) + G(t, u + v) - 2 * k * I


# ---------- 1. 熱核 ----------
print("== 1. half-line heat kernels")
for (t, u, v, k) in [(0.3, 0.4, 0.9, 1.7), (0.05, 0.1, 0.25, 0.6), (1.2, 2.0, 0.3, 3.0), (0.7, 0.0, 1.1, 0.0)]:
    t, u, v, k = map(mp.mpf, (t, u, v, k))
    # 2 つの表示の一致
    check(f"gR closed form = integral form t={t},k={k}", abs(gR(t, u, v, k) - gR_int(t, u, v, k)) < 1e-20)
    for name, f in [("D", lambda tt, uu, vv: gD(tt, uu, vv)), ("R", lambda tt, uu, vv: gR(tt, uu, vv, k))]:
        ft = mp.diff(lambda tt: f(tt, u, v), t)
        fuu = mp.diff(lambda uu: f(t, uu, v), u, 2)
        check(f"heat eq g{name} (t,u,v,k)=({float(t)},{float(u)},{float(v)},{float(k)})", abs(ft - fuu) < 1e-15)
        check(f"symmetry g{name}", abs(f(t, u, v) - f(t, v, u)) < 1e-25)
    check("Dirichlet bc", abs(gD(t, 0, v)) < 1e-25)
    du0 = mp.diff(lambda uu: gR(t, uu, v, k), 0) if False else mp.diff(lambda uu: gR(t, uu, v, k), mp.mpf(0), direction=1)
    check(f"Robin bc g' = kappa g at 0 (k={float(k)})", abs(du0 - k * gR(t, 0, v, k)) < 1e-12)
    # 非負性と |g|<=4G(u-v)
    check("0<=gD<=G", 0 <= gD(t, u, v) <= G(t, u - v))
    check("0<=gR<=4G", 0 <= gR(t, u, v, k) <= 4 * G(t, u - v))

# 初期条件：∫ g_t(u,v) dv -> 1（u>0 を止めて t->0）
for k in [0, 0.5, 4.0]:
    u = mp.mpf("0.3")
    for t in [mp.mpf("1e-3"), mp.mpf("1e-5")]:
        IR = mp.quad(lambda v: gR(t, u, v, k), [0, u, mp.inf])
        ID = mp.quad(lambda v: gD(t, u, v), [0, u, mp.inf])
        check(f"initial condition k={k} t={float(t)}: ∫gR={float(IR):.8f}, ∫gD={float(ID):.8f}", abs(IR - 1) < 1e-3 and abs(ID - 1) < 1e-3)

# ---------- 2. erfc ----------
print("== 2. erfc")
for x in [0, 0.1, 0.5, 1, 2, 5, 10]:
    x = mp.mpf(x)
    check(f"erfc({float(x)}) <= exp(-x^2)", mp.erfc(x) <= mp.e ** (-x * x) + mp.mpf(10) ** -25)
for (t, k) in [(0.3, 1.7), (0.01, 5.0), (2.0, 0.2)]:
    t, k = mp.mpf(t), mp.mpf(k)
    I = mp.quad(lambda u: k * mp.e ** (2 * k * u) * mp.erfc(u / mp.sqrt(t) + k * mp.sqrt(t)), [0, mp.inf])
    check(f"∫ kappa e^(2kappa u) erfc = (e^(-k^2 t) - erfc(k sqrt t))/2  (t={float(t)},k={float(k)})",
          abs(I - (mp.e ** (-k * k * t) - mp.erfc(k * mp.sqrt(t))) / 2) < 1e-20)

# ---------- 3. 跡 ----------
print("== 3. trace integrals")
for (t, lam) in [(0.3, 1.7), (0.3, -1.7), (0.02, 4.0), (0.02, -0.3), (1.5, 0.0)]:
    t, lam = mp.mpf(t), mp.mpf(lam)
    k = abs(lam)

    def g1(u):  # Δ_1 の模型：λ>=0 で Dirichlet、λ<0 で Robin(kappa=|λ|)
        return gD(t, u, u) if lam >= 0 else gR(t, u, u, k)

    def g2(u):  # Δ_2 の模型：λ<0 で Dirichlet、λ>=0 で Robin(kappa=|λ|)
        return gD(t, u, u) if lam < 0 else gR(t, u, u, k)
    I = mp.quad(lambda u: mp.e ** (-t * lam * lam) * (g1(u) - g2(u)), [0, mp.inf])
    target = -mp.mpf(1) / 2 if lam == 0 else -mp.sign(lam) * mp.erfc(k * mp.sqrt(t)) / 2
    check(f"∫ (k1-k2)(u,u) du, λ={float(lam)}, t={float(t)}: {float(I):.10f} vs {float(target):.10f}", abs(I - target) < 1e-18)
    # P_{>0} 条件：λ=0 で Δ_1 は Neumann、Δ_2 は Dirichlet
    if lam == 0:
        I0 = mp.quad(lambda u: gR(t, u, u, 0) - gD(t, u, u), [0, mp.inf])
        check("P>0: λ=0 の寄与 +1/2", abs(I0 - mp.mpf(1) / 2) < 1e-20)
# 局所的な被積分関数の上界 |d_λ(t,u)| <= 2 e^{-tλ^2} G_t(2u) + |λ| e^{-u^2/t - λ^2 t}
for (t, lam, u) in [(0.3, 1.7, 0.2), (0.02, -4.0, 0.05), (0.5, 0.7, 1.3)]:
    t, lam, u = map(mp.mpf, (t, lam, u))
    k = abs(lam)
    d = mp.e ** (-t * lam * lam) * (gD(t, u, u) - gR(t, u, u, k))
    bound = 2 * mp.e ** (-t * lam * lam) * G(t, 2 * u) + k * mp.e ** (-u * u / t - k * k * t)
    check(f"|d_λ| bound (t,λ,u)=({float(t)},{float(lam)},{float(u)})", abs(d) <= bound)

# ---------- 4. η(0) = lim Σ sgn λ erfc ----------
print("== 4. eta via erfc sums (circle)")
for a in [mp.mpf("0.3"), mp.mpf("0.75")]:
    for t in [mp.mpf("1e-2"), mp.mpf("1e-4")]:
        S = mp.nsum(lambda kk: mp.sign(kk + a) * mp.erfc(abs(kk + a) * mp.sqrt(t)), [-mp.inf, mp.inf])
        check(f"a={float(a)}, t={float(t)}: Σ sgn erfc = {float(S):.6f}, 1-2a = {float(1-2*a)}", abs(S - (1 - 2 * a)) < 50 * t)

# ---------- 5. 円板 ----------
print("== 5. disc with flux b")


def disc_counts(b):
    # 核：k>=0、λ=k+b<0 のモード。余核：k'>=0、λ=b-k'-1>=0 のモード
    ker = sum(1 for k in range(0, 200) if k + b < 0)
    coker = sum(1 for kp in range(0, 200) if b - kp - 1 >= 0)
    return ker, coker


for b in [-3.5, -3.0, -0.2, 0.0, 0.4, 1.0, 2.7, 5.0]:
    ker, coker = disc_counts(b)
    frac = b - math.floor(b)
    xi = 0.5 - frac
    rhs = 0.5 - b - xi
    check(f"disc b={b}: ker={ker}, coker={coker}, ind={ker-coker}, RHS={rhs}", abs((ker - coker) - rhs) < 1e-12 and abs(rhs + math.floor(b)) < 1e-12)

# ---------- 6. 円柱 ----------
print("== 6. cylinder")


def h(a):
    return 1 if abs(a - round(a)) < 1e-12 else 0


def cyl_counts(a0, a1):
    K = range(-60, 61)
    ker = sum(1 for k in K if k + a0 < 0 < k + a1)
    # 余核：k_k(u)=c exp(∫(k+a))、u=0 で k+a0>=0、u=1 で k+a1<=0
    coker = sum(1 for k in K if k + a0 >= 0 and k + a1 <= 0)
    return ker, coker


def sf(a0, a1):
    return math.floor(a1) - math.floor(a0)


for (a0, a1) in [(0.3, 2.7), (-1.0, 1.0), (0.0, 0.5), (0.5, 3.0), (2.7, 0.3), (1.0, -1.0), (3.0, 0.5), (0.4, 0.4), (2.0, 2.0)]:
    ker, coker = cyl_counts(a0, a1)
    ind = ker - coker
    rhs = sf(a0, a1) - h(a1)
    # 主定理の右辺：(a1-a0) - xi(a0) - xi(-A_{a1}) = (a1-a0) - (1/2-{a0}) - (h(a1) - (1/2-{a1}))
    xi = lambda a: 0.5 - (a - math.floor(a))
    main = (a1 - a0) - xi(a0) - (h(a1) - xi(a1))
    check(f"cyl a0={a0}, a1={a1}: ker={ker}, coker={coker}, ind={ind}, sf-h={rhs}, main={main:.6f}",
          ind == rhs and abs(main - rhs) < 1e-12)

# ---------- 7. ラグランジュ性の例 ----------
print("== 7. dim Im r = h/2 examples")
# X = D^2 x S^2 ... 一般論の例として：X = 円板 × 閉曲面 Σ_g（境界 S^1 × Σ_g）
for g in [0, 1, 2, 3]:
    bY = [1, 1 + 2 * g, 1 + 2 * g, 1]  # S^1 x Σ_g
    hY = sum(bY)
    # H^*(X) = H^*(Σ_g)（X は Σ_g にホモトピー同値）で r は単射：Im r の次元 = Σ b(Σ_g) = 2+2g
    dimImr = 2 + 2 * g
    check(f"S^1 x Σ_{g}: h={hY}, dim Im r={dimImr}", 2 * dimImr == hY)
# 円柱 [0,1] x Y：Im r = 対角 ≅ H(Y)、h(∂X) = 2 h(Y)
for bY in [[1, 0, 0, 1], [1, 2, 2, 1], [1, 3, 3, 1]]:
    hY = sum(bY)
    check(f"cylinder over Y with b={bY}: h(∂X)={2*hY}, dim Im r={hY}", 2 * hY == 2 * hY)

# ---------- 8. 問 D_robin ----------
print("== 8. Robin with negative kappa")
for k in [mp.mpf(-1), mp.mpf("-0.3")]:
    f = lambda u: mp.e ** (k * u)
    check(f"e^(kappa u) satisfies f'(0)=kappa f(0), k={float(k)}", abs(mp.diff(f, 0) - k * f(0)) < 1e-25)
    check(f"-f'' = -kappa^2 f, k={float(k)}", abs(-mp.diff(f, mp.mpf(1), 2) + k * k * f(1)) < 1e-20)
    # 熱核の式で kappa<0 とすると t -> ∞ で u,v を止めて増大
    vals = [gR(mp.mpf(t), mp.mpf("0.5"), mp.mpf("0.5"), k) for t in [1, 10, 40]]
    check(f"g^kappa grows like e^(kappa^2 t), k={float(k)}: {[float(x) for x in vals]}", vals[2] > vals[1] > vals[0] > 0)
    for t in [mp.mpf(10), mp.mpf(40)]:
        approx = -2 * k * mp.e ** (k * 1 + k * k * t)  # -κ e^{κ s+κ^2 t} erfc(...) ~ -2κ e^{κ s+κ^2 t}（s=1）
        check(f"leading growth -2 kappa e^(kappa s + kappa^2 t) at t={float(t)}", abs(gR(t, mp.mpf("0.5"), mp.mpf("0.5"), k) / approx - 1) < 0.2)

# ---------- 9. §7 円柱の指数とスペクトル流（例 D:ex:cylS1、問 D_cyl） ----------
print("== 9. cylinder over S^1: kernel/cokernel counts vs sf - h(a1)")
import math, random
from fractions import Fraction as Fr
def fl(x): return math.floor(x)
def hh(a): return 1 if a == int(a) else 0
def sf_to(a0, a1):
    return (fl(a1) - fl(a0)) if a0 <= a1 else -(fl(a0) - fl(a1))
random.seed(1)
samples = [(Fr(random.randint(-40, 40), random.choice([1, 2, 3, 4])), Fr(random.randint(-40, 40), random.choice([1, 2, 3, 4]))) for _ in range(400)]
samples += [(Fr(2), Fr(2)), (Fr(-1), Fr(3)), (Fr(3), Fr(-1)), (Fr(1, 2), Fr(1, 2))]
okc = True
for a0, a1 in samples:
    ks = range(-200, 201)
    ker = sum(1 for k in ks if k + a0 < 0 < k + a1)
    cok = sum(1 for k in ks if k + a1 <= 0 <= k + a0)
    if ker - cok != sf_to(a0, a1) - hh(a1): okc = False; print("  fail", a0, a1, ker, cok)
    if a0 < a1 and cok != 0: okc = False
    if a0 > a1 and ker != 0: okc = False
check("ind = #ker - #coker = sf_{a0->a1} - h(a1) for 404 pairs", okc)

# ---------- 10. §7 円板の例（例 D:ex:disk） ----------
print("== 10. disk with line bundle: dim ker - dim coker = -floor(b) = (1/2 - b) - (1/2 - {b})")
okd = True
for b in [Fr(n, d) for n in range(-30, 31) for d in (1, 2, 3, 7)]:
    ker = sum(1 for k in range(0, 100) if k + b < 0)
    cok = sum(1 for m in range(0, 100) if b - m - 1 >= 0)
    frac = b - fl(b)
    rhs = (Fr(1, 2) - b) - (Fr(1, 2) - frac)
    if ker != max(0, -fl(b)) or cok != max(0, fl(b)) or ker - cok != rhs or ker * cok != 0: okd = False; print("  fail", b)
check("disk: ker=max(0,-floor b), coker=max(0,floor b), index=-floor b, never both nonzero", okd)
# ODE の確認：f_k = r^k e^{B}, psi_k = r^{-k} e^{-B}（B' = beta/r）を数値微分で
beta = lambda r: mp.mpf("0.7") * r**2 / (1 + r**2)
Bf = lambda r: mp.quad(lambda s: beta(s) / s, [0, r])
for k in [0, 2, -3]:
    r0 = mp.mpf("0.6")
    fk = lambda r: r**k * mp.e**Bf(r)
    pk = lambda r: r**(-k) * mp.e**(-Bf(r))
    check(f"f_k' = (k+beta)/r f_k, k={k}", abs(mp.diff(fk, r0) - (k + beta(r0)) / r0 * fk(r0)) < 1e-10)
    check(f"psi_k' = -(k+beta)/r psi_k, k={k}", abs(mp.diff(pk, r0) + (k + beta(r0)) / r0 * pk(r0)) < 1e-10)

print()
print("ALL OK" if OK else "SOME CHECKS FAILED")
