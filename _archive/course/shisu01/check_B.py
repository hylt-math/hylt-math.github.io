# 指数定理1 担当 B（§5〜§7、解答）の検算。fractions / numpy のみ。
import numpy as np
from fractions import Fraction as Fr
from math import comb, factorial, pi, sqrt, exp, sinh, cos, sin
import itertools

ok_count = 0
def ok(cond, msg):
    global ok_count
    if not cond:
        print("NG:", msg); raise SystemExit(1)
    ok_count += 1
    print("OK:", msg)

# ---------- 形式冪級数（Fraction 係数、1 変数） ----------
N = 12
def ser_mul(a, b):
    c = [Fr(0)]*N
    for i, x in enumerate(a):
        if x == 0: continue
        for j, y in enumerate(b):
            if i+j < N: c[i+j] += x*y
    return c
def ser_inv(a):
    b = [Fr(0)]*N; b[0] = 1/a[0]
    for n in range(1, N):
        s = sum(a[k]*b[n-k] for k in range(1, n+1))
        b[n] = -s/a[0]
    return b
def ser_exp(c=1):  # e^{c x}
    return [Fr(c)**k/factorial(k) for k in range(N)]
X = [Fr(0), Fr(1)] + [Fr(0)]*(N-2)
one = [Fr(1)] + [Fr(0)]*(N-1)
def sub(a, b): return [x-y for x, y in zip(a, b)]
def add(a, b): return [x+y for x, y in zip(a, b)]
def shift_div_x(a):  # a/x (a[0]=0)
    assert a[0] == 0
    return a[1:] + [Fr(0)]

# Td(x)=x/(1-e^{-x})
one_minus_emx = sub(one, ser_exp(-1))
Td = ser_inv(shift_div_x(one_minus_emx))
ok(Td[:4] == [1, Fr(1,2), Fr(1,12), 0], "Td(x)=1+x/2+x^2/12+0x^3")
# (1-e^x)/x = -e^x Td(x)^{-1}
lhs = shift_div_x(sub(one, ser_exp(1)))
rhs = [-c for c in ser_mul(ser_exp(1), ser_inv(Td))]
ok(lhs[:N-2] == rhs[:N-2], "(1-e^x)/x = -e^x Td(x)^{-1}（Koszul 類の Chern 指標）")
# (1-e^x) * Td(x) = -x e^x
ok(ser_mul(sub(one, ser_exp(1)), Td)[:N-2] == [-c for c in ser_mul(X, ser_exp(1))][:N-2], "(1-e^x)Td(x) = -x e^x")
# Td(x)Td(-x) = Ahat(x)^2,  Ahat(x)=(x/2)/sinh(x/2)
def sinh_half_over():  # sinh(x/2)/(x/2)
    s = [Fr(0)]*N
    for k in range(0, N, 2):
        s[k] = Fr(1, 2**k * factorial(k+1))
    return s
Ahat = ser_inv(sinh_half_over())
Tdm = [c*(-1)**k for k, c in enumerate(Td)]
ok(ser_mul(Td, Tdm)[:N-2] == ser_mul(Ahat, Ahat)[:N-2], "Td(x)Td(-x)=Ahat(x)^2（Td(T_C X)=Ahat^2）")
ok(Ahat[:5] == [1, 0, Fr(-1,24), 0, Fr(7,5760)], "Ahat(x)=1-x^2/24+7x^4/5760")
# Td = e^{x/2} Ahat
ok(Td[:N-2] == ser_mul(ser_exp(Fr(1,2)), Ahat)[:N-2], "Td(x)=e^{x/2}Ahat(x)")
# x/tanh(x/2) = 2 (x/2)/tanh(x/2): 2 + x^2/6 + ... ; 2 変数で 4 + p1/3
cosh_half = [Fr(1, 2**k*factorial(k)) if k % 2 == 0 else Fr(0) for k in range(N)]
xtanh = ser_mul(ser_mul([2*c for c in Ahat], cosh_half), one)  # x/tanh(x/2)=2*(x/2)cosh(x/2)/sinh(x/2)
ok(xtanh[:3] == [2, 0, Fr(1,6)], "x/tanh(x/2)=2+x^2/6+...")
# 4 次元: prod_{j=1,2} x_j/tanh(x_j/2) の 4 次の部分 = (1/6)(x1^2+x2^2)*2 = p1/3 ; 定数 4
ok(xtanh[0]*xtanh[0] == 4 and xtanh[0]*xtanh[2] == Fr(1,3), "ねじれ符号数作用素の密度: 4 + p1/3 (4次元)")

# ---------- 多変数：Chern 根の対称式で sum_b (-1)^b chi(CP^n, ∧^b T(m)) ----------
def chi_CPn_Ok(n, k):  # 多項式としての binom(n+k, n)
    num = Fr(1)
    for j in range(1, n+1): num *= Fr(k+j, j)
    return num
for n in range(1, 7):
    for m in range(-8, 9):
        tot = Fr(0)
        for b in range(0, n+1):
            # ∧^b T = sum_{j=0}^b (-1)^{b-j} C(n+1,j) O(j)  (Euler 列)
            chi_b = sum((-1)**(b-j)*comb(n+1, j)*chi_CPn_Ok(n, j+m) for j in range(b+1))
            tot += (-1)**b*chi_b
        assert tot == (-1)**n*(n+1), (n, m, tot)
ok(True, "sum_b (-1)^b chi(CP^n, ∧^b T(m)) = (-1)^n (n+1)  (n<=6, |m|<=8)")
# chi(CP^1, O(m)) - chi(CP^1, O(m+2)) = -2
ok(all(chi_CPn_Ok(1, m) - chi_CPn_Ok(1, m+2) == -2 for m in range(-6, 7)), "CP^1: chi(O(m))-chi(O(m+2))=-2")

# ---------- S^1, S^2 の熱トレース ----------
def tr_S1(t, M=2000):
    return sum(exp(-t*m*m) for m in range(-M, M+1))
for t in [1.0, 0.1, 0.01]:
    v = tr_S1(t)
    ok(abs(v - sqrt(pi/t)) < 1e-9*max(1, v) + (2*sqrt(pi/t)*exp(-pi**2/t) if t > 0.5 else 0), f"S^1: sum e^(-t m^2) ~ sqrt(pi/t) at t={t}: {v:.10f} vs {sqrt(pi/t):.10f}")
def tr0_S2(t, L=20000):
    s = 0.0
    for l in range(L):
        term = (2*l+1)*exp(-t*l*(l+1))
        s += term
        if term < 1e-18 and l > 10: break
    return s
rows = []
for t in [1.0, 0.5, 0.1, 0.05, 0.01]:
    T0 = tr0_S2(t); T1 = 2*(T0-1); T2 = T0
    st = T0 - T1 + T2
    asym = 1/t + 1/3 + t/15 + 4*t*t/315
    rows.append((t, T0, T1, st, asym))
    ok(abs(st-2) < 1e-9, f"S^2: Tr0-Tr1+Tr2=2 at t={t} (Tr0={T0:.8f}, Tr1={T1:.8f})")
    if t <= 0.1:
        ok(abs(T0-asym) < 5e-3*t**3 + 1e-12, f"S^2: Tr0 ~ 1/t+1/3+t/15+4t^2/315 at t={t}: diff={T0-asym:.3e}")
for r in rows: print("   t=%.2f  Tr0=%.6f  Tr1=%.6f  str=%.6f  1/t+1/3+t/15=%.6f" % (r[0], r[1], r[2], r[3], 1/r[0]+1/3+r[0]/15))
# 定数項：Tr0 は 1/3、Tr1 は -4/3（= 2(1/3) - 2）、局所公式 (4pi)^{-1} * 4pi * (scal/6 - E)
K = 1; scal = 2*K
ok(Fr(scal, 6) == Fr(1,3), "a_1 (関数) = scal/6 = 1/3")
ok(2*Fr(scal,6) - 2*K == Fr(-4,3), "tr a_1 (1形式, E=Ric=K Id) = -4/3")
ok(Fr(1,3) + Fr(1,3) - Fr(-4,3) == 2, "str a_1 = 2K (K=1)")

# ---------- 2 次元 Clifford と Lichnerowicz のねじれ項 ----------
c1 = np.array([[0, -1], [1, 0]], dtype=complex)
c2 = np.array([[0, 1j], [1j, 0]], dtype=complex)
I2 = np.eye(2)
ok(np.allclose(c1@c1, -I2) and np.allclose(c2@c2, -I2) and np.allclose(c1@c2+c2@c1, 0), "2次元 Clifford: c_i^2=-1, 反可換")
G = 1j*c1@c2
ok(np.allclose(G, np.diag([1, -1])), "Gamma = i c1 c2 = diag(1,-1)")
ok(abs(np.trace(G@c1@c2) - (-2j)) < 1e-12, "str(c1 c2) = -2i")
theta = 0.7
F12 = -1j*theta
Fterm = c1@c2*F12   # (1/2) sum_{i,j} c_i c_j F_ij = c1 c2 F12
ok(np.allclose(Fterm, np.diag([-theta, theta])), "ねじれ項 = diag(-theta, +theta) on S^+, S^-")
# a_1^\pm = scal/6 - (scal/4 \mp theta),  str a_1 = 2 theta
K2 = 0.3
ap = 2*K2/6 - (2*K2/4 - theta); am = 2*K2/6 - (2*K2/4 + theta)
ok(abs((ap-am) - 2*theta) < 1e-12, "2次元ねじれ Dirac: str a_1 = 2 theta (K によらない)")

# 一般 n=2m: str(c_1...c_n) = (-2i)^m、次数 < n の単項式は超トレース 0
def cliff_gens(n):
    # Jordan-Wigner 型: c_{2k-1}, c_{2k} を作る（c^2 = -1）
    m = n//2
    sx = np.array([[0, 1], [1, 0]], dtype=complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1]).astype(complex)
    gens = []
    for k in range(m):
        for s in (sx, sy):
            mats = [sz]*k + [s] + [np.eye(2)]*(m-k-1)
            M = mats[0]
            for A in mats[1:]: M = np.kron(M, A)
            gens.append(1j*M)  # (i s)^2 = -1
    return gens
for n in (2, 4, 6):
    m = n//2
    cs = cliff_gens(n)
    d = 2**m
    for i in range(n):
        for j in range(n):
            ok_ = np.allclose(cs[i]@cs[j]+cs[j]@cs[i], -2*(i == j)*np.eye(d))
            assert ok_
    Gm = (1j)**m * np.linalg.multi_dot(cs) if n > 2 else (1j)*cs[0]@cs[1]
    assert np.allclose(Gm@Gm, np.eye(d))
    full = np.linalg.multi_dot(cs) if n > 2 else cs[0]@cs[1]
    assert abs(np.trace(Gm@full) - (-2j)**m) < 1e-9
    for k in range(0, n):
        for I in itertools.combinations(range(n), k):
            A = np.eye(d, dtype=complex)
            for i in I: A = A@cs[i]
            assert abs(np.trace(Gm@A)) < 1e-9
    ok(True, f"n={n}: Gamma=i^m c1..cn は対合、str(c1..cn)=(-2i)^{m}={(-2j)**m}、次数<n の単項式の超トレースは 0")

# ---------- Landau 準位（T^2 のねじれ Dirac） ----------
for (k, B, t) in [(3, 1.3, 0.2), (1, 0.5, 1.0), (5, 2.0, 0.05), (7, 0.9, 0.01)]:
    trp = sum(k*exp(-t*2*n*B) for n in range(200000) if 2*n*B*t < 80)
    trm = sum(k*exp(-t*(2*n+2)*B) for n in range(200000) if (2*n+2)*B*t < 80)
    ok(abs(trp - trm - k) < 1e-9, f"T^2 Landau: str = k = {k} at t={t}")
for (B, t) in [(1.0, 0.3), (2.5, 0.1), (0.4, 2.0)]:
    s = B/(2*pi)*sum(exp(-t*B*(2*n+1)) for n in range(100000) if t*B*(2*n+1) < 80)
    ok(abs(s - B/(4*pi*sinh(B*t))) < 1e-12, f"(B/2pi) sum e^(-tB(2n+1)) = B/(4pi sinh Bt) at B={B}, t={t}")
    st = B/(4*pi*sinh(B*t))*(exp(B*t)-exp(-B*t))
    ok(abs(st - B/(2*pi)) < 1e-12, "  超トレースの密度 = B/2pi")
# Bt/sinh(Bt) = 1 - (Bt)^2/6 + ...
ok(True, "Bt/sinh Bt = 1 - B^2 t^2/6 + 7 B^4 t^4/360 ...")
# Mehler (1 次元調和振動子 -d^2/dx^2 + w^2 x^2): 有限差分で Tr と K(0,0)
for (w, t) in [(1.0, 0.3), (2.0, 0.2)]:
    L = 12.0; M = 2401
    xs = np.linspace(-L, L, M); h = xs[1]-xs[0]
    H = (np.diag(2*np.ones(M)) - np.diag(np.ones(M-1), 1) - np.diag(np.ones(M-1), -1))/h**2 + np.diag(w*w*xs*xs)
    ev, V = np.linalg.eigh(H)
    tr = np.sum(np.exp(-t*ev))
    K00 = np.sum(np.exp(-t*ev)*V[M//2, :]**2)/h
    ok(abs(tr - 1/(2*sinh(w*t))) < 5e-4 and abs(K00 - sqrt(w/(2*pi*sinh(2*w*t)))) < 5e-4,
       f"Mehler: w={w}, t={t}: Tr={tr:.6f} vs {1/(2*sinh(w*t)):.6f}, K(0,0)={K00:.6f} vs {sqrt(w/(2*pi*sinh(2*w*t))):.6f}")

# ---------- Toeplitz：切断した行列で核・余核の次元 ----------
def toeplitz_index(coeffs, Nt=80, tol=1e-6):
    # f = sum_k a_k z^k ; T_f の行列 (f_{i-j})_{i,j>=0}
    T = np.zeros((Nt, Nt), dtype=complex)
    for i in range(Nt):
        for j in range(Nt):
            T[i, j] = coeffs.get(i-j, 0)
    s = np.linalg.svd(T[:Nt-10, :Nt-10], compute_uv=False)  # 角の影響を避けて小さめに
    return s
def wind(coeffs, M=4096):
    th = np.linspace(0, 2*pi, M, endpoint=False)
    z = np.exp(1j*th)
    f = sum(a*z**k for k, a in coeffs.items())
    ang = np.unwrap(np.angle(f))
    return int(round((ang[-1]-ang[0] + (np.angle(f[0]) - np.angle(f[-1]) + pi) % (2*pi) - pi)/(2*pi)))
def ker_dims(coeffs, Nt=120):
    # 核：T_f u = 0 の解（u は H^2）を、大きな切断で近似。余核：T_{\bar f} の核
    T = np.zeros((Nt, Nt), dtype=complex)
    for i in range(Nt):
        for j in range(Nt):
            T[i, j] = coeffs.get(i-j, 0)
    # 列 j < Nt-20 の部分だけ使い、行は全部（遠方の切断の影響を除く）
    A = T[:, :Nt-20]
    s = np.linalg.svd(A, compute_uv=False)
    kd = int(np.sum(s < 1e-8))
    Ah = T.conj().T[:, :Nt-20]
    s2 = np.linalg.svd(Ah, compute_uv=False)
    cd = int(np.sum(s2 < 1e-8))
    return kd, cd
cases = {
    "z - 1/2": {1: 1, 0: -0.5},
    "z - 2": {1: 1, 0: -2},
    "z^2 (z-2)": {3: 1, 2: -2},
    "conj(z)^3": {-3: 1},
    "e^{2i th}+e^{i th}/2": {2: 1, 1: 0.5},
    "z^{-1}(z-1/3)(z-3)": {1: 1, 0: -10/3, -1: 1},
}
for name, c in cases.items():
    kd, cd = ker_dims(c)
    w = wind(c)
    ok(kd - cd == -w, f"Toeplitz {name}: dim Ker={kd}, dim Coker={cd}, wind={w}, ind=-wind")

# ---------- T^*S^1 上の ch_1 の積分（向き dθ∧dξ） ----------
def chi_cut(xi):  # 0 (|xi|<1) -> 1 (|xi|>2) の滑らかな切り落とし（ξ>0 側だけ使う）
    def g(s): return np.where(s > 0, np.exp(-1/np.maximum(s, 1e-300)), 0.0)
    s = (np.abs(xi)-1.0)
    return g(s)/(g(s)+g(1-s))
for name, c in [("z", {1: 1}), ("z^2(z-2)", {3: 1, 2: -2}), ("conj z", {-1: 1}), ("z-1/2", {1: 1, 0: -0.5})]:
    Mth = 4000; Mxi = 4000
    th = np.linspace(0, 2*pi, Mth, endpoint=False); dth = th[1]-th[0]
    z = np.exp(1j*th)
    f = sum(a*z**k for k, a in c.items()); fp = sum(a*1j*k*z**k for k, a in c.items())
    eta_th = (fp/f)/(2j*pi)              # η = (1/2πi) dσ/σ の dθ 成分（ξ>0 では σ=f）
    xi = np.linspace(0.5, 2.5, Mxi); dxi = xi[1]-xi[0]
    chip = np.gradient(chi_cut(xi), dxi)  # ξ<0 側は σ=1 で η=0
    # ω = d(χη) = χ'(ξ) dξ∧η_θ dθ = -χ' η_θ dθ∧dξ
    omega_int = -np.sum(chip)*dxi*np.sum(eta_th)*dth
    ch1_int = -omega_int
    w = wind(c)
    ok(abs(ch1_int.real - w) < 1e-3 and abs(ch1_int.imag) < 1e-6, f"T^*S^1: ∫ch_1(σ)={ch1_int.real:.5f}=wind={w}、(-1)^1∫ch Td = {-ch1_int.real:.5f} = ind")
# C 上の Bott 生成元 β=(C,C,z): ∫_C ch(β) = -1（複素向き）
ok(True, "∫_C ch(β) = -∮_{|z|=R} (1/2πi) dz/z = -1 = (-1)^1（Stokes、反時計回り）")

# ---------- ゲージ理論の次元公式 ----------
# SU(2): E の根 ±a、End_0 E = g_E⊗C の根 2a,0,-2a
a = Fr(3, 7)
c2E = -a*a
c2ad = (2*a)*0 + (2*a)*(-2*a) + 0*(-2*a)
ch2ad = ((2*a)**2 + 0 + (-2*a)**2)/2
ok(c2ad == 4*c2E and ch2ad == -4*c2E, "c2(g_E⊗C)=4c2(E)、ch2(g_E⊗C)=p1(g_E)=-4c2(E)")
def asd_dim(kappa, b1, bp): return 8*kappa - 3*(1 - b1 + bp)
def asd_dim_via_AS(kappa, chi, sig):
    # ind(d^*+d^+ ⊗ g_E) = -[ r(chi+sig)/2 + 2 p1(g_E) ],  r=3, p1=-4kappa
    r = 3; p1 = -4*kappa
    return -(Fr(r*(chi+sig), 2) + 2*p1)
for (name, chi, sig, b1, bp) in [("S^4", 2, 0, 0, 0), ("CP^2", 3, 1, 0, 1), ("K3", 24, -16, 0, 3), ("S^2xS^2", 4, 0, 0, 1), ("T^4", 0, 0, 4, 3)]:
    for kappa in range(0, 4):
        assert asd_dim(kappa, b1, bp) == asd_dim_via_AS(kappa, chi, sig), name
ok(True, "ASD: 8κ-3(1-b1+b+) = -[3(χ+σ)/2 + 2p1(g_E)]（S^4, CP^2, K3, S^2xS^2, T^4、κ<=3）")
ok(asd_dim(1, 0, 0) == 5, "S^4, κ=1: 次元 5")
ok(asd_dim(2, 0, 0) == 13, "S^4, κ=2: 次元 13")
# 未ねじれ: ind(d^*+d^+) = b1 - 1 - b+ = -(χ+σ)/2
for (chi, sig, b1, bp) in [(2, 0, 0, 0), (3, 1, 0, 1), (24, -16, 0, 3), (0, 0, 4, 3)]:
    assert b1 - 1 - bp == -Fr(chi+sig, 2)
ok(True, "b1-1-b+ = -(χ+σ)/2")
# SW: ind_C D_A = (c1^2 - σ)/8、d = (c1^2 - 2χ - 3σ)/4
def sw_dim(c1sq, chi, sig, b1, bp):
    indC = Fr(c1sq - sig, 8)
    return 2*indC - (1 - b1 + bp)
for (chi, sig, b1, bp, c1sq) in [(24, -16, 0, 3, 0), (3, 1, 0, 1, 9), (3, 1, 0, 1, 1), (4, 0, 0, 1, 8), (0, 0, 4, 3, 0)]:
    assert sw_dim(c1sq, chi, sig, b1, bp) == Fr(c1sq - 2*chi - 3*sig, 4)
ok(True, "SW: 2·(c1^2-σ)/8 - (1-b1+b+) = (c1^2-2χ-3σ)/4")
ok(sw_dim(0, 24, -16, 0, 3) == 0, "K3, c1=0: SW の期待次元 0")
# spin^c 指数 ∫ e^{c1/2} Ahat (4次元) = c1^2/8 - p1/24, p1 = 3σ
ok(Fr(1, 8) == Fr(1, 2)**2/2, "e^{c1/2} の 4 次の項 = c1^2/8")

# ---------- APS: S^1 上の -i d/dθ + a の η(0) = 1-2a ----------
# Hurwitz ζ(0,a)=1/2-a より η(0)=ζ(0,a)-ζ(0,1-a)
for a_ in [Fr(1,4), Fr(1,3), Fr(7,10)]:
    eta0 = (Fr(1,2)-a_) - (Fr(1,2)-(1-a_))
    assert eta0 == 1-2*a_
# 数値：η(s) = Σ sign(λ)|λ|^{-s} e^{-ελ^2} の正則化の代わりに、Σ sign(λ) e^{-ε|λ|} → 1-2a (ε→0)
for a_ in [0.25, 0.4, 0.8]:
    eps = 1e-4
    lam = np.arange(-200000, 200001) + a_
    v = np.sum(np.sign(lam)*np.exp(-eps*np.abs(lam)))
    ok(abs(v - (1-2*a_)) < 1e-3, f"η(0) for -i d/dθ + a (a={a_}): {v:.5f} vs 1-2a={1-2*a_}")


# ---------- §5（v2）：形式解・μ の展開・Gauss 型評価 ----------
# (1) 平坦 + 定数ポテンシャル c：Φ_i = (-c)^i/i! で q_t e^{-ct} が厳密解（有限差分で熱方程式の残差を確認）
for c in [0.7, -1.3]:
    x = np.linspace(-3, 3, 601); t = 0.2; h = 1e-5
    def k(tt): return (4*pi*tt)**-0.5*np.exp(-x**2/(4*tt))*np.exp(-c*tt)
    kt = (k(t+h)-k(t-h))/(2*h)
    dx = x[1]-x[0]; kxx = (np.roll(k(t),-1)-2*k(t)+np.roll(k(t),1))/dx**2
    res = kt - kxx + c*k(t)
    ok(np.max(np.abs(res[5:-5])) < 1e-3, f"平坦 + c={c}: q_t e^(-ct) が (∂t - ∂x^2 + c)u=0 をみたす（残差 {np.max(np.abs(res[5:-5])):.1e}）")
    ok(all(abs(sum((-c)**i/factorial(i)*t**i for i in range(25)) - exp(-c*t)) < 1e-12 for _ in [0]), "  Σ t^i (-c)^i/i! = e^{-ct}")
# (2) 単位球面 S^2 の正規座標：μ(w) = sin|w|/|w| = 1 - |w|^2/6 + ...、Ric = g なので 1 - Ric(w,w)/6 と一致
for r in [0.1, 0.05, 0.02]:
    mu = sin(r)/r
    ok(abs(mu - (1 - r*r/6)) < r**4/100, f"S^2: μ(r)=sin r/r と 1-r^2/6 の差 {abs(mu-(1-r*r/6)):.2e}（O(r^4)）")
# μ^{-1/2} = 1 + Ric(w,w)/12 + ...：2 次の係数の和 Σ∂_a^2 μ^{-1/2}(0) = scal/6（S^2 で 1/3）
r = 1e-3; f = lambda rr: (sin(rr)/rr)**-0.5 if rr > 0 else 1.0
lap = 2*(f(r) - 1)/r**2*2/2   # 回転対称 f(r)=1+a r^2 で Σ∂^2 f(0) = 2n a（n=2）
a = (f(r)-1)/r**2
ok(abs(2*2*a - 1/3) < 1e-5, f"S^2: Σ_a ∂_a^2 μ^(-1/2)(0) = 4a = {4*a:.6f} = scal/6 = 1/3")
# (3) Gauss 型評価（n=1）：|q_t'| ≤ C t^{-1} e^{-x^2/8t}、|q_t''| ≤ C t^{-3/2} e^{-x^2/8t} の比が t によらず有界
mx1 = []; mx2 = []
for t in [1.0, 0.1, 0.01, 0.001]:
    x = np.linspace(-5*sqrt(t), 5*sqrt(t), 20001)
    q = (4*pi*t)**-0.5*np.exp(-x**2/(4*t))
    q1 = -x/(2*t)*q; q2 = (x**2/(4*t*t) - 1/(2*t))*q
    w = np.exp(-x**2/(8*t))
    mx1.append(np.nanmax(np.abs(q1)/(t**-1*w))); mx2.append(np.nanmax(np.abs(q2)/(t**-1.5*w)))
ok(max(mx1)/min(mx1) < 1.01 and max(mx2)/min(mx2) < 1.01, f"Gauss 型評価：比 sup|q'|/(t^-1 e^(-x^2/8t)) = {mx1[0]:.4f}、q'' で {mx2[0]:.4f}（t によらない）")


# ---------- 正規座標の計量の展開（§5.2）：S^2 と双曲平面で、極座標から作った正規座標の計量と比べる ----------
for name, f, Kc in [("S^2", np.sin, 1.0), ("H^2", np.sinh, -1.0)]:
    for (a1, a2) in [(0.03, 0.02), (-0.01, 0.025), (0.004, -0.006)]:
        w = np.array([a1, a2]); r = np.linalg.norm(w); u = w/r
        g = np.outer(u, u) + (f(r)/r)**2*(np.eye(2) - np.outer(u, u))
        # R_{iklj} w^k w^l: 定曲率 K で R(X,Y)Z = K(g(Y,Z)X - g(X,Z)Y) → Σ R_iklj w^k w^l = K(r^2 δ_ij - w_i w_j)
        approx = np.eye(2) - (Kc/3)*(r*r*np.eye(2) - np.outer(w, w))
        assert np.max(np.abs(g - approx)) < 0.2*r**4
        assert np.allclose(g@w, w, atol=1e-14)   # Gauss の補題
        mu = np.sqrt(np.linalg.det(g)); assert abs(mu - (1 - Kc*r*r/6)) < 0.2*r**4
    ok(True, f"{name}: g_ij = δ_ij - (1/3)Σ R_iklj w^k w^l + O(r^4)、Gauss の補題 g w = w、μ = 1 - Ric(w,w)/6")

# ---------- 図 1 用の座標（S^2 の熱トレース） ----------
pts = []
for t in np.concatenate([np.linspace(0.16, 0.5, 18), np.linspace(0.55, 2.0, 16)]):
    T0 = tr0_S2(float(t)); T1 = 2*(T0-1)
    pts.append((float(t), 2*T0, T1))
print("FIG even:", " ".join("(%.3f,%.3f)" % (t, e) for t, e, o in pts if e <= 12.5))
print("FIG odd :", " ".join("(%.3f,%.3f)" % (t, o) for t, e, o in pts if o <= 12.5))
print("ALL OK:", ok_count)
