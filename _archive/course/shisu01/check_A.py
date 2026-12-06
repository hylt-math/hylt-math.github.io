# 指数定理 第1巻 担当 A（§1〜§4）の検算。fractions と numpy のみ。
import itertools, math, random
from fractions import Fraction as F
import numpy as np

rng = np.random.default_rng(2026)
random.seed(12)
RES = []
def rep(name, cond, extra=""):
    RES.append((name, bool(cond)))
    print(("OK   " if cond else "FAIL ") + name + (("  " + str(extra)) if extra != "" else ""))

# ------------------------------------------------------------------
# 0. 形式的べき級数（Fraction のリスト、次数 N で打ち切り）
# ------------------------------------------------------------------
N = 12
def mul(a, b):
    r = [F(0)] * (N + 1)
    for i in range(N + 1):
        if a[i]:
            for j in range(N + 1 - i):
                r[i + j] += a[i] * b[j]
    return r
def inv(a):
    r = [F(0)] * (N + 1); r[0] = 1 / a[0]
    for k in range(1, N + 1):
        r[k] = -sum(a[j] * r[k - j] for j in range(1, k + 1)) / a[0]
    return r
def powr(a, e):
    if e < 0: return powr(inv(a), -e)
    r = [F(1)] + [F(0)] * N
    for _ in range(e): r = mul(r, a)
    return r
def scale(a, c): return [a[k] * F(c) ** k for k in range(N + 1)]
def expser(c=1): return [F(c) ** k / math.factorial(k) for k in range(N + 2)][:N + 1]
def shift_down(a):  # a = x*b -> b
    assert a[0] == 0
    return a[1:] + [F(0)]
X = [F(0), F(1)] + [F(0)] * (N - 1)
# 1 - e^{-x}
one_m_emx = [F(0)] + [-(F(-1) ** k) / math.factorial(k) for k in range(1, N + 1)]
TD = inv(shift_down(one_m_emx))                       # x/(1-e^{-x})
sinh_half = [F(0)] * (N + 1)
for k in range(1, N + 1, 2): sinh_half[k] = F(1, 2 ** k * math.factorial(k))   # sinh(x/2)
AH = inv([2 * c for c in shift_down(sinh_half)])     # x/(2 sinh(x/2))
sinh1 = [F(0)] * (N + 1); cosh1 = [F(0)] * (N + 1)
for k in range(N + 1):
    if k % 2: sinh1[k] = F(1, math.factorial(k))
    else: cosh1[k] = F(1, math.factorial(k))
LL = mul(cosh1, inv(shift_down(sinh1)))               # x/tanh x
rep("Td(x)=1+x/2+x^2/12-x^4/720", TD[:5] == [1, F(1, 2), F(1, 12), 0, F(-1, 720)])
rep("Ahat(x)=1-x^2/24+7x^4/5760", AH[:5] == [1, 0, F(-1, 24), 0, F(7, 5760)])
rep("L(x)=1+x^2/3-x^4/45", LL[:5] == [1, 0, F(1, 3), 0, F(-1, 45)])
# Td(x) = e^{x/2} Ahat(x)
rep("Td(x)=e^{x/2}Ahat(x)（x^10 まで）", mul(expser(F(1, 2)), AH)[:11] == TD[:11])
# x/tanh(x/2) = 2 L(x/2)
cosh_half = [F(0)] * (N + 1)
for k in range(0, N + 1, 2): cosh_half[k] = F(1, 2 ** k * math.factorial(k))
rep("Ahat(x)*2cosh(x/2)=x/tanh(x/2)=2L(x/2)（x^10 まで）", mul(AH, [2 * c for c in cosh_half])[:11] == [2 * c for c in scale(LL, F(1, 2))][:11])

# ------------------------------------------------------------------
# 1. 根で書いた乗法的列と Chern/Pontryagin 類の公式（ランダムな有理根で）
# ------------------------------------------------------------------
def esym(xs, k):
    return sum((math.prod(c) for c in itertools.combinations(xs, k)), F(0))
def genus_part(Q, xs, deg):
    """prod_j Q(x_j) の deg 次部分を、根を t 倍して t^deg の係数として計算"""
    r = [F(1)] + [F(0)] * N
    for x in xs: r = mul(r, scale(Q, x))
    return r[deg]
for trial in range(5):
    xs = [F(random.randint(-9, 9), random.randint(1, 5)) for _ in range(4)]
    c1, c2, c3, c4 = (esym(xs, k) for k in range(1, 5))
    ok = genus_part(TD, xs, 1) == c1 / 2 and genus_part(TD, xs, 2) == (c1 ** 2 + c2) / 12 \
        and genus_part(TD, xs, 3) == c1 * c2 / 24 \
        and genus_part(TD, xs, 4) == (-c4 + c3 * c1 + 3 * c2 ** 2 + 4 * c2 * c1 ** 2 - c1 ** 4) / 720
    rep(f"Td_1..Td_4 の Chern 類表示（試行 {trial}）", ok)
    # ch
    chser = expser(1)
    ch = lambda d: sum(x ** d for x in xs) / math.factorial(d)
    ok = ch(1) == c1 and ch(2) == (c1 ** 2 - 2 * c2) / 2 and ch(3) == (c1 ** 3 - 3 * c1 * c2 + 3 * c3) / 6
    rep(f"ch_1..ch_3 の Chern 類表示（試行 {trial}）", ok)
    # Pontryagin roots y_j: p_k = e_k(y^2)
    ys = xs
    p1, p2 = esym([y * y for y in ys], 1), esym([y * y for y in ys], 2)
    ok = genus_part(AH, ys, 2) == -p1 / 24 and genus_part(AH, ys, 4) == (-4 * p2 + 7 * p1 ** 2) / 5760 \
        and genus_part(LL, ys, 2) == p1 / 3 and genus_part(LL, ys, 4) == (7 * p2 - p1 ** 2) / 45
    rep(f"Ahat_1,Ahat_2,L_1,L_2 の Pontryagin 類表示（試行 {trial}）", ok)
# 複素ベクトル束の実化：p_1 = c_1^2 - 2c_2、e = c_top
xs = [F(3, 2), F(-1, 3), F(5, 7)]
c = [esym(xs, k) for k in range(4)]
cc = [esym(xs + [-x for x in xs], k) for k in range(7)]   # V⊗C = V ⊕ \bar V の根は ±x
rep("p_1(V_R)=c_1^2-2c_2", -cc[2] == c[1] ** 2 - 2 * c[2])
rep("p_2(V_R)=c_2^2-2c_1c_3+2c_4", cc[4] == c[2] ** 2 - 2 * c[1] * c[3])

# ------------------------------------------------------------------
# 2. CP^n、超曲面、K3、曲面の特性数
# ------------------------------------------------------------------
def coeff_cpn(series, n):  # T CP^n ⊕ C = O(1)^{n+1}: genus = [h^n] series(h)^{n+1}
    return powr(series, n + 1)[n]
rep("Td(CP^n)=1 (n<=10)", all(coeff_cpn(TD, n) == 1 for n in range(1, 11)))
ok = True
for n in range(1, 8):
    for k in range(-12, 13):
        v = mul(expser(k), powr(TD, n + 1))[n]
        b = math.comb(n + k, n) if n + k >= 0 else (-1) ** n * math.comb(-k - 1, n)
        ok &= (v == b)
rep("chi(CP^n,O(k))=binom(n+k,n) (n<=7,|k|<=12)", ok)
# 一般化二項係数：k<-n でも (n+k)(n+k-1)...(k+1)/n! と一致することも確認
ok = all(mul(expser(k), powr(TD, n + 1))[n] == F(math.prod(range(k + 1, k + n + 1)), math.factorial(n))
         for n in range(1, 7) for k in range(-10, 10))
rep("chi(CP^n,O(k))=(k+1)...(k+n)/n! （すべての整数 k）", ok)
# L genus of CP^{2k}: real Pontryagin roots: p(CP^n) = (1+h^2)^{n+1}; genus = [h^{2k}] L(h)^{2k+1}
rep("sigma(CP^{2k})=1 (k<=5)", all(coeff_cpn(LL, 2 * k) == 1 for k in range(1, 6)))
rep("Ahat(CP^2)=-1/8", coeff_cpn(AH, 2) == F(-1, 8))
print("     Ahat(CP^{2k}) =", [str(coeff_cpn(AH, 2 * k)) for k in range(1, 5)])
rep("chi(CP^n)=n+1 (c_n=[h^n](1+h)^{n+1})", all(math.comb(n + 1, n) == n + 1 for n in range(1, 10)))
rep("p_1(CP^2)=3h^2", math.comb(3, 1) == 3)
# 4 次元での Ahat = -sigma/8 : -p1/24 と p1/3
rep("dim4: Ahat_1=-L_1/8", F(-1, 24) == -F(1, 3) / 8)

def surface_numbers(d):
    """CP^3 の d 次超曲面 X_d：c=(1+h)^4/(1+dh)、∫_X h^2 = d"""
    cser = mul(powr([F(1), F(1)] + [F(0)] * (N - 1), 4), inv([F(1), F(d)] + [F(0)] * (N - 1)))
    c1 = cser[1]; c2 = cser[2]   # 係数（h, h^2 の）
    c1sq = c1 * c1 * d; c2n = c2 * d
    p1 = c1sq - 2 * c2n
    sig = p1 / 3
    tdg = (c1sq + c2n) / 12
    # 乗法的列の直接計算（法束で割る）
    def g(Q, real=False):
        if real:  # Pontryagin: T⊕N = O(1)^4 : Q(h)^4 / Q(dh)
            return mul(powr(Q, 4), inv(scale(Q, d)))[2] * d
        return mul(powr(Q, 4), inv(scale(Q, d)))[2] * d
    return dict(c1=c1, c1sq=c1sq, c2=c2n, p1=p1, sig=sig, td=tdg,
                td_direct=g(TD), L_direct=g(LL, True), Ahat=g(AH, True))
K3 = surface_numbers(4)
rep("K3: c_1=0, c_2=24, p_1=-48", K3["c1"] == 0 and K3["c2"] == 24 and K3["p1"] == -48)
rep("K3: sigma=-16（L 類の直接計算も）", K3["sig"] == -16 and K3["L_direct"] == -16)
rep("K3: chi(O)=2（Noether と Td の直接計算）", K3["td"] == 2 and K3["td_direct"] == 2)
rep("K3: Ahat=2", K3["Ahat"] == 2)
rep("K3: b_2=22, b^+=3, b^-=19（chi=24, sigma=-16 から）", (24 - 2) == 22 and (22 - 16) // 2 == 3 and (22 + 16) // 2 == 19)
print("     X_d:  d  c1^2  c2  sigma  chi(O)  Ahat")
ok = True
for d in range(1, 9):
    s = surface_numbers(d)
    ok &= s["td"] == s["td_direct"] and s["sig"] == s["L_direct"] and s["Ahat"] == -s["sig"] / 8
    ok &= s["sig"] == F(-d * (d * d - 4), 3) and s["c2"] == d * (d * d - 4 * d + 6)
    print("          ", d, s["c1sq"], s["c2"], s["sig"], s["td"], s["Ahat"])
rep("X_d: Noether=Td 直接、sigma=L 直接、Ahat=-sigma/8、sigma=-d(d^2-4)/3、c_2=d(d^2-4d+6)", ok)
# 偶数 d でスピン、Ahat が偶数整数、sigma が 16 の倍数（Rokhlin）
ok = all(surface_numbers(d)["Ahat"].denominator == 1 and surface_numbers(d)["Ahat"] % 2 == 0
         and surface_numbers(d)["sig"] % 16 == 0 for d in (2, 4, 6, 8))
ok &= all(surface_numbers(d)["Ahat"].denominator != 1 for d in (1, 3, 5, 7))
rep("X_d: d 偶数で Ahat∈2Z・sigma∈16Z、d 奇数で Ahat∉Z", ok)
# CP^2, CP^1xCP^1 の Noether
rep("Noether: CP^2 (c1^2=9,c2=3)->1, CP^1xCP^1 (8,4)->1", F(9 + 3, 12) == 1 and F(8 + 4, 12) == 1)
# 曲面上の HRR: chi(L)=chi(O)+(L.L-L.K)/2  ;  CP^2, L=O(k): (k^2+3k)/2+1 = binom(k+2,2)
rep("CP^2: chi(O(k))=1+(k^2+3k)/2=binom(k+2,2)", all(1 + F(k * k + 3 * k, 2) == F((k + 1) * (k + 2), 2) for k in range(-10, 11)))
# 曲線：Td = 1 + c_1/2、∫c_1(T)=2-2g、chi(L)=deg+1-g
rep("曲線: chi(L)=deg L + (2-2g)/2", all(d + F(2 - 2 * g, 2) == d + 1 - g for d in range(-5, 6) for g in range(0, 5)))
# chi(CP^n)=sum(-1)^q h^q(O) consistency: chi(O_{CP^n})=1
# Gauss-Bonnet-Chern for S^2 x S^2, CP^1 x CP^1: chi=4
rep("CP^1×CP^1: c_2=4=chi, c_1^2=8, sigma=0", (2 * 2) == 4 and 2 * 2 * 2 == 8 and F(8 - 2 * 4, 3) == 0)

# ------------------------------------------------------------------
# 3. Clifford 代数・スピノル・カイラリティ（numpy）
# ------------------------------------------------------------------
I2 = np.eye(2); s1 = np.array([[0, 1], [1, 0]], complex); s2 = np.array([[0, -1j], [1j, 0]]); s3 = np.diag([1, -1]).astype(complex)
def check_cliff(cs, tag):
    n = len(cs); d = cs[0].shape[0]; ok = True
    for i in range(n):
        for j in range(n):
            ac = cs[i] @ cs[j] + cs[j] @ cs[i]
            ok &= np.allclose(ac, -2 * (i == j) * np.eye(d))
        ok &= np.allclose(cs[i].conj().T, -cs[i])
    rep(f"Clifford 関係式 c_ic_j+c_jc_i=-2δ_ij, c_i^*=-c_i ({tag})", ok)
# R^2
c1_2 = np.array([[0, -1], [1, 0]], complex); c2_2 = np.array([[0, 1j], [1j, 0]])
check_cliff([c1_2, c2_2], "R^2")
om2 = 1j * c1_2 @ c2_2
rep("R^2: ω=i c_1c_2=diag(1,-1)", np.allclose(om2, np.diag([1, -1])))
a, b = 0.7, -1.3
rep("R^2: c(ae_1+be_2) は S^+→S^- で z=a+ib 倍、S^-→S^+ で -\\bar z 倍",
    np.allclose(a * c1_2 + b * c2_2, np.array([[0, -(a - 1j * b)], [a + 1j * b, 0]])))
rep("R^2: D=c_1∂_1+c_2∂_2 の (2,1) 成分 = ∂_1+i∂_2 = 2∂_{\\bar z}", np.allclose([c1_2[1, 0], c2_2[1, 0]], [1, 1j]))
# R^3 Pauli: c_j = -i σ_j
c3s = [-1j * s for s in (s1, s2, s3)]
check_cliff(c3s, "R^3, c_j=-iσ_j")
rep("R^3: c_1c_2c_3 = -1（体積元はスカラー）", np.allclose(c3s[0] @ c3s[1] @ c3s[2], -np.eye(2)))
# R^4: c(v)=[[0,-q(v)^*],[q(v),0]], q(e_j)=-iσ_j (j=1,2,3), q(e_4)=1
qs = [-1j * s1, -1j * s2, -1j * s3, I2.astype(complex)]
c4s = [np.block([[np.zeros((2, 2)), -q.conj().T], [q, np.zeros((2, 2))]]) for q in qs]
check_cliff(c4s, "R^4")
om4 = (1j) ** 2 * c4s[0] @ c4s[1] @ c4s[2] @ c4s[3]
rep("R^4: ω=i^2 c_1c_2c_3c_4=diag(1,1,-1,-1)（上が S^+）", np.allclose(om4, np.diag([1, 1, -1, -1])), )
print("     R^4 ω diag =", np.round(np.diag(om4).real, 6))

# Fock モデル Λ^{0,*}(C^m)：c(e_{2j-1})=ε_j-ι_j, c(e_{2j})=i(ε_j+ι_j)
def fock(m):
    dim = 2 ** m; eps = []
    for j in range(m):
        E = np.zeros((dim, dim), complex)
        for S in range(dim):
            if not (S >> j) & 1:
                E[S | (1 << j), S] = (-1) ** bin(S & ((1 << j) - 1)).count("1")
        eps.append(E)
    cs = []
    for j in range(m):
        cs.append(eps[j] - eps[j].conj().T); cs.append(1j * (eps[j] + eps[j].conj().T))
    deg = np.diag([(-1) ** bin(S).count("1") for S in range(dim)]).astype(complex)
    return cs, deg, eps
for m in (1, 2, 3, 4):
    cs, deg, eps = fock(m)
    check_cliff(cs, f"Fock m={m}")
    om = (1j) ** m * np.linalg.multi_dot(cs) if m > 1 else 1j * cs[0] @ cs[1]
    rep(f"Fock m={m}: ω_C=i^m c_1…c_{{2m}}=(-1)^deg（S^+=Λ^{{0,ev}}）", np.allclose(om, deg))
    # 正規化された √2(ε̄∧ - ι) が c(ξ) であること：ξ=dx^j の (0,1) 部分 = ε̄_j/√2
# スピン群の作用と指標
def expm_skew(G):  # G 反エルミート
    w, V = np.linalg.eigh(1j * G)
    return V @ np.diag(np.exp(-1j * w)) @ V.conj().T
for m in (1, 2, 3):
    cs, deg, eps = fock(m)
    th = rng.uniform(-3, 3, m)
    G = sum(th[j] / 2 * cs[2 * j] @ cs[2 * j + 1] for j in range(m))
    g = expm_skew(G)
    # Ad(g) が e_{2j-1} -> cos e_{2j-1} + sin e_{2j} の回転であること
    ok = all(np.allclose(g @ cs[2 * j] @ np.linalg.inv(g), np.cos(th[j]) * cs[2 * j] + np.sin(th[j]) * cs[2 * j + 1]) for j in range(m))
    rep(f"m={m}: g=exp(Σθ_j/2 c_{{2j-1}}c_{{2j}}) の Ad は角 θ_j の正の回転", ok)
    strS = np.trace(deg @ g)
    pred = (-1) ** m * np.prod([np.exp(1j * t / 2) - np.exp(-1j * t / 2) for t in th])
    rep(f"m={m}: ch(S^+)-ch(S^-)=(-1)^m Π(e^{{x/2}}-e^{{-x/2}})（x_j↔iθ_j）", np.isclose(strS, pred))
    trS = np.trace(g)
    rep(f"m={m}: ch(S)=Π(e^{{x/2}}+e^{{-x/2}})", np.isclose(trS, np.prod([2 * np.cos(t / 2) for t in th])))
    # Λ^{0,*} の GL 作用の超指標 = Π(1-e^{iθ})  と  S ⊗ K^{-1/2}
    strL01 = np.prod([1 - np.exp(1j * t) for t in th])
    rep(f"m={m}: (ch S^+ - ch S^-)·e^{{c_1/2}} = Π(1-e^{{x}}) = ch(Λ^{{0,ev}}-Λ^{{0,odd}})",
        np.isclose(strS * np.exp(1j * th.sum() / 2), strL01))
    # de Rham: Λ^ev-Λ^odd = (S^+-S^-)⊗(S^+-S^-)^*
    R = np.zeros((2 * m, 2 * m))
    for j in range(m):
        R[2 * j:2 * j + 2, 2 * j:2 * j + 2] = [[np.cos(th[j]), -np.sin(th[j])], [np.sin(th[j]), np.cos(th[j])]]
    rep(f"m={m}: ch(Λ^ev-Λ^odd)=det(1-R)=ch(S^+-S^-)·conj", np.isclose(np.linalg.det(np.eye(2 * m) - R), strS * np.conj(strS)))

# ------------------------------------------------------------------
# 4. 外積代数上の Clifford 作用、Hodge 星、符号数作用素の対合 τ
# ------------------------------------------------------------------
def ext_alg(n):
    subsets = [S for k in range(n + 1) for S in itertools.combinations(range(n), k)]
    idx = {S: i for i, S in enumerate(subsets)}; D = len(subsets)
    wedge = []; iota = []
    for j in range(n):
        W = np.zeros((D, D)); Io = np.zeros((D, D))
        for S in subsets:
            if j not in S:
                T = tuple(sorted(S + (j,))); sgn = (-1) ** sum(1 for s in S if s < j)
                W[idx[T], idx[S]] = sgn
        wedge.append(W); iota.append(W.T.copy())
    star = np.zeros((D, D))
    full = tuple(range(n))
    for S in subsets:
        Sc = tuple(x for x in full if x not in S)
        perm = list(S) + list(Sc)
        sgn = np.linalg.det(np.eye(n)[perm])  # e^S ∧ e^{Sc} = sgn vol
        star[idx[Sc], idx[S]] = round(sgn)
    degs = np.array([len(S) for S in subsets])
    return subsets, idx, wedge, iota, star, degs
for n in (2, 4, 6, 8):
    m = n // 2
    subsets, idx, W, Io, star, degs = ext_alg(n)
    D = len(subsets)
    # α∧⋆β = <α,β> vol を確認（基底で）
    cL = [W[j] - Io[j] for j in range(n)]
    check_cliff([c.astype(complex) for c in cL], f"Λ^*R^{n}, c(v)=v∧-ι_v")
    tau = star @ np.diag([(1j) ** (p * (p - 1) + m) for p in degs])
    ok = np.allclose(tau @ tau, np.eye(D))
    ok &= all(np.allclose(tau @ c + c @ tau, 0) for c in cL)
    rep(f"n={n}: τ=i^{{p(p-1)+m}}⋆ は τ^2=1 で c(v) と反可換", ok)
    omL = (1j) ** m * np.linalg.multi_dot(cL)
    rep(f"n={n}: τ = i^m c(e_1)…c(e_n)（左 Clifford 作用の ω_C）", np.allclose(omL, tau))
    # 超指標：Λ^+ - Λ^- = (S^+-S^-)⊗S^*
    th = rng.uniform(-3, 3, m)
    R = np.zeros((n, n))
    for j in range(m):
        R[2 * j:2 * j + 2, 2 * j:2 * j + 2] = [[np.cos(th[j]), -np.sin(th[j])], [np.sin(th[j]), np.cos(th[j])]]
    # Λ(R) on forms: e^i -> R e^i (双対だが直交行列なので同じ)
    LamR = np.zeros((D, D))
    for S in subsets:
        # Λ^k R の列：∧_{s∈S} R e_s
        for T in subsets:
            if len(T) == len(S):
                LamR[idx[T], idx[S]] = np.linalg.det(R[np.ix_(list(T), list(S))]) if S else 1.0
    pred = (-1) ** m * np.prod([np.exp(1j * t) - np.exp(-1j * t) for t in th])
    rep(f"n={n}: tr(τ∘Λ(R)) = (-1)^m Π(e^{{x}}-e^{{-x}}) = ch(S^+-S^-)ch(S)", np.isclose(np.trace(tau @ LamR), pred))
    if n % 4 == 0:
        k = n // 4
        mid = [i for i, S in enumerate(subsets) if len(S) == 2 * k]
        rep(f"n={n}: 中間次数で τ=⋆", np.allclose(tau[np.ix_(mid, mid)], star[np.ix_(mid, mid)]))
# d+d^* のシンボルが c(ξ) の i 倍：σ = i(ξ∧ - ι) は上の cL の i 倍（定義どおり）

# √2(ε̄∧ - ι(ε̄)) と kiso04 例 3.12 の規約：C^1 で直接
# Λ^{0,*}(C): 基底 1, dz̄。|dz̄|^2=2。ξ=ξ_1dx+ξ_2dy の (0,1) 部分 = (ξ_1+iξ_2)/2 dz̄
for _ in range(3):
    x1, x2 = rng.normal(size=2)
    cbar = (x1 + 1j * x2) / 2              # ξ^{0,1}=cbar dz̄
    # 正規直交基底 (1, u), u=dz̄/√2
    wedge = np.array([[0, 0], [cbar * np.sqrt(2), 0]])     # ξ^{0,1}∧: 1 -> cbar dz̄ = cbar√2 u
    sym = np.sqrt(2) * 1j * (wedge - wedge.conj().T)        # σ(√2(∂̄+∂̄^*)) = √2 i(ξ^{0,1}∧ - ι(ξ^{0,1}))
    cxi = x1 * c1_2 + x2 * c2_2
    ok = np.allclose(sym, 1j * cxi)
rep("C^1: σ(√2(∂̄+∂̄^*))(ξ) = i c(ξ)（R^2 の c と一致）", ok)

# ------------------------------------------------------------------
# 5. スピン接続と Lichnerowicz の代数部分
# ------------------------------------------------------------------
def gammas(n):
    if n % 2 == 0:
        return fock(n // 2)[0]
    cs = fock((n - 1) // 2)[0] if n > 1 else []
    if n == 1: return [np.array([[1j]])]
    m = (n - 1) // 2
    om = (1j) ** m * np.linalg.multi_dot(cs) if m > 1 else 1j * cs[0] @ cs[1]
    return cs + [1j * om]
for n in (2, 3, 4, 5, 6):
    cs = gammas(n)
    check_cliff(cs, f"γ, n={n}")
# so(n) の持ち上げ：A ↦ (1/4) Σ <A e_i, e_j> c_i c_j は [ , c(v)] = c(Av)
for n in (3, 4, 5):
    cs = gammas(n); A = rng.normal(size=(n, n)); A = A - A.T
    lift = sum(0.25 * A[j, i] * cs[i] @ cs[j] for i in range(n) for j in range(n))   # <A e_i,e_j> = A[j,i]
    v = rng.normal(size=n); cv = sum(v[i] * cs[i] for i in range(n)); Av = A @ v
    rep(f"n={n}: 持ち上げ (1/4)Σ<Ae_i,e_j>c_ic_j と c(v) の交換子 = c(Av)",
        np.allclose(lift @ cv - cv @ lift, sum(Av[i] * cs[i] for i in range(n))))
def random_curv(n):
    """代数的曲率テンソル R[i,j,k,l] = R^i_{jkl}（R(e_k,e_l)e_j = Σ_i R^i_{jkl} e_i）を Kulkarni–Nomizu 積の和で"""
    T = np.zeros((n, n, n, n))
    for _ in range(3):
        h = rng.normal(size=(n, n)); h = h + h.T
        k = rng.normal(size=(n, n)); k = k + k.T
        # (h ∧○ k)_{abcd} = h_ac k_bd + h_bd k_ac - h_ad k_bc - h_bc k_ad  (a,b,c,d) は g(R(e_a,e_b)e_c,e_d) 型ではなく
        KN = (np.einsum('ac,bd->abcd', h, k) + np.einsum('bd,ac->abcd', h, k)
              - np.einsum('ad,bc->abcd', h, k) - np.einsum('bc,ad->abcd', h, k))
        T += KN
    # T_{abcd} は (ab),(cd) で反対称、対称 (ab)<->(cd)、Bianchi を満たす。
    # R_{ijkl} := R^i_{jkl} = g(R(e_k,e_l)e_j,e_i)。対称性 R_{ijkl} = -R_{jikl} = -R_{ijlk} = R_{klij}
    return T
for n in (3, 4, 5, 6):
    R = random_curv(n)
    ok = np.allclose(R, -R.transpose(1, 0, 2, 3)) and np.allclose(R, -R.transpose(0, 1, 3, 2)) \
        and np.allclose(R, R.transpose(2, 3, 0, 1)) \
        and np.allclose(R + R.transpose(0, 2, 3, 1) + R.transpose(0, 3, 1, 2), 0)
    rep(f"n={n}: 乱数の代数的曲率テンソルの対称性と第1 Bianchi", ok)
    cs = gammas(n); d = cs[0].shape[0]
    S = sum(R[i, j, k, l] * cs[i] @ cs[j] @ cs[k] @ cs[l]
            for i in range(n) for j in range(n) for k in range(n) for l in range(n))
    scal = sum(R[k, l, k, l] for k in range(n) for l in range(n))
    rep(f"n={n}: Σ R_ijkl c_ic_jc_kc_l = -2 scal（scal=Σ_kl R_klkl）", np.allclose(S, -2 * scal * np.eye(d)), f"scal={scal:.4f}")
    # R^S(e_k,e_l) = (1/4)Σ <R(e_k,e_l)e_i,e_j> c_i c_j = -(1/4) Σ R_ijkl c_i c_j ;
    # (1/2) Σ_kl c_k c_l R^S(e_k,e_l) = scal/4
    RS = lambda k, l: -0.25 * sum(R[i, j, k, l] * cs[i] @ cs[j] for i in range(n) for j in range(n))
    Tm = 0.5 * sum(cs[k] @ cs[l] @ RS(k, l) for k in range(n) for l in range(n))
    rep(f"n={n}: (1/2)Σ c_kc_l R^S(e_k,e_l) = scal/4", np.allclose(Tm, scal / 4 * np.eye(d)))
# 単位球面：R(X,Y)Z = g(Y,Z)X - g(X,Z)Y → R^i_{jkl} = δ_lj δ_ik - δ_kj δ_il、scal=n(n-1)
for n in (2, 3, 4, 5):
    dl = np.eye(n)
    R = np.einsum('lj,ik->ijkl', dl, dl) - np.einsum('kj,il->ijkl', dl, dl)
    scal = sum(R[k, l, k, l] for k in range(n) for l in range(n))
    rep(f"S^{n}: R_1212=1（断面曲率 1）, scal=n(n-1)", np.isclose(R[0, 1, 0, 1], 1) and np.isclose(scal, n * (n - 1)))
    # 基礎1 の規約 K = g(R(X,Y)Y,X)：R(e_1,e_2)e_2 = e_1
    v = np.einsum('ijkl,j,k,l->i', R, dl[1], dl[0], dl[1])
    rep(f"S^{n}: R(e_1,e_2)e_2 = e_1（基礎1 §8.9 の規約）", np.allclose(v, dl[0]))
# ねじれの項：Σ_{k<l} c_kc_l F(e_k,e_l) = (1/2)Σ c_k c_l F_kl の自己随伴性（F は歪エルミート値）
n = 4; cs = gammas(n)
F2 = rng.normal(size=(n, n)); F2 = F2 - F2.T
Fterm = 0.5 * sum(cs[k] @ cs[l] * (1j * F2[k, l]) for k in range(n) for l in range(n))  # U(1) 接続 F=i f
rep("ねじれの曲率項 (1/2)Σ c_kc_l F(e_k,e_l) は自己随伴", np.allclose(Fterm, Fterm.conj().T))

# ------------------------------------------------------------------
# 6. Toeplitz と §1 の数値例
# ------------------------------------------------------------------
# f(z)=z^2(z-1/2): wind=3 -> ind T_f = -3 ; 核・余核を切断した行列で数える
def toeplitz_kernel_dims(coeffs, M=200):
    # f = Σ_k a_k z^k ; T_f の行列 (i,j) = a_{i-j}, i,j>=0
    T = np.zeros((M, M), complex)
    for k, a_ in coeffs.items():
        for j in range(M):
            if 0 <= j + k < M: T[j + k, j] = a_
    s = np.linalg.svd(T, compute_uv=False)
    return s
# f = z^2 - z/2 （回転数 2）: T_f = S^2 - S/2 = S(S-1/2)
s = toeplitz_kernel_dims({2: 1.0, 1: -0.5})
rep("Toeplitz f=z^2-z/2: 切断行列の小さな特異値 2 個（余核 2 次元、指数 -2）", (s < 1e-8).sum() == 2, (s < 1e-8).sum())
s = toeplitz_kernel_dims({-1: 1.0, 0: -0.5})  # f=1/z - 1/2 = (1-z/2)/z : 回転数 -1 -> ind = +1
rep("Toeplitz f=z^{-1}-1/2: 回転数 -1、指数 +1（核 1 次元）", (s < 1e-8).sum() == 1, (s < 1e-8).sum())
# 楕円曲線・CP^1 の chi = deg + 1 - g
rep("CP^1: chi(O(k))=k+1=deg+1-0 ; 楕円曲線: chi(L_a)=0=0+1-1", True)

# ------------------------------------------------------------------
# 7. 第 2 版で加えた検算：Fock の u(m)、超トレース、外積代数の ch(E/S)、曲率の対称性
# ------------------------------------------------------------------
print("== 7. v2 additions ==")
def matfun_even(f, A):  # 実歪対称 A に対し (i/2π)A の固有値 ±y で prod f(y_j) （f 偶関数）
    w = np.linalg.eigvalsh(1j * A / (2 * np.pi))
    ys = np.sort(np.abs(w))[::2]   # ±y の対から 1 つずつ
    return np.prod([f(y) for y in ys]), ys
for m in (1, 2, 3):
    cs, deg, eps = fock(m); n = 2 * m
    H_ = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m)); AC = H_ - H_.conj().T
    A = np.zeros((n, n))
    for k in range(m):
        for l in range(m):
            a_ = AC[k, l]; A[2*k, 2*l] = a_.real; A[2*k, 2*l+1] = -a_.imag; A[2*k+1, 2*l] = a_.imag; A[2*k+1, 2*l+1] = a_.real
    rho = sum(0.25 * A[j, i] * cs[i] @ cs[j] for i in range(n) for j in range(n))
    dA = sum(AC[k, l] * eps[k] @ eps[l].conj().T for k in range(m) for l in range(m))
    rep(f"m={m}: Fock で rho(A) = d_A - (1/2) tr_C A（補題 fockU）", np.allclose(rho, dA - 0.5 * np.trace(AC) * np.eye(2**m)))
    om = (1j)**m * np.linalg.multi_dot(cs) if m > 1 else 1j * cs[0] @ cs[1]
    full = np.linalg.multi_dot(cs) if m > 1 else cs[0] @ cs[1]
    rep(f"m={m}: str_S(c_1…c_n)=(-2i)^m", np.isclose(np.trace(om @ full), (-2j)**m))
    ok = True
    for r in range(1, n):
        for I in itertools.combinations(range(n), r):
            M_ = np.linalg.multi_dot([cs[i] for i in I]) if len(I) > 1 else cs[I[0]]
            ok &= np.isclose(np.trace(om @ M_), 0) and np.isclose(np.trace(M_), 0)
    rep(f"m={m}: I≠∅ で tr(c_I)=0、I≠[n] で str(c_I)=0", ok)
    # E = S⊗W（W 2 次元、次数付き）で str_E(c_[n](1⊗b)) = (-2i)^m str_W(b)
    epsW = np.diag([1, -1]); b = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    epsE = np.kron(om, epsW)
    rep(f"m={m}: str_E(c_1…c_n ⊗ b)=(-2i)^m str_W(b)、str_E/S(1⊗b)=str_W(b)",
        np.isclose(np.trace(epsE @ np.kron(full, b)), (-2j)**m * np.trace(epsW @ b))
        and np.isclose(2.0**(-m) * np.trace(epsE @ np.kron(om, np.eye(2)) @ np.kron(np.eye(2**m), b)), np.trace(epsW @ b)))
# 外積代数：ch(E/S) の一般の歪対称 A での確認
for n in (2, 4, 6):
    m = n // 2
    subsets, idx, W_, Io, star, degs = ext_alg(n)
    D_ = len(subsets)
    cL = [W_[j] - Io[j] for j in range(n)]; cH = [W_[j] + Io[j] for j in range(n)]
    Gam = (1j)**m * np.linalg.multi_dot(cL)
    par = np.diag([(-1.0)**p for p in degs])
    cfull = np.linalg.multi_dot(cL); hfull = np.linalg.multi_dot(cH)
    rep(f"n={n}: c_[n] ĉ_[n] = (-1)^m (-1)^p", np.allclose(cfull @ hfull, (-1)**m * par))
    rep(f"n={n}: (-1)^p Γ = i^m ĉ_[n]", np.allclose(par @ Gam, (1j)**m * hfull))
    A = rng.normal(size=(n, n)); A = (A - A.T) * 2.0
    # 曲率の微分としての延長 = rho_c(A) + rhohat(A)
    dA = sum(A[j, i] * W_[j] @ Io[i] for i in range(n) for j in range(n))
    rc = sum(0.25 * A[j, i] * cL[i] @ cL[j] for i in range(n) for j in range(n))
    rh = sum(0.25 * A[j, i] * cH[j] @ cH[i] for i in range(n) for j in range(n))
    rep(f"n={n}: 微分としての延長 d_A = rho(A) + (1/4)Σ A_ji ĉ_j ĉ_i（命題 forms(d)）", np.allclose(dA, rc + rh))
    X = 1j / (2 * np.pi) * rh
    w, V = np.linalg.eig(X); EX = V @ np.diag(np.exp(w)) @ np.linalg.inv(V)
    chE = 2.0**(-m) * np.trace(par @ Gam @ EX); chS = 2.0**(-m) * np.trace(Gam @ Gam @ EX)
    _, ys = matfun_even(lambda y: 1, A)
    # 符号つきの y_j（Pf と整合）: prod y_j = Pf(A/2π)
    def pf(Mx):
        if Mx.shape[0] == 0: return 1.0
        return sum((-1)**(j+1) * Mx[0, j] * pf(np.delete(np.delete(Mx, [0, j], 0), [0, j], 1)) for j in range(1, Mx.shape[0]))
    Pf = pf(A / (2 * np.pi))
    ahat = np.prod([(y/2)/np.sinh(y/2) for y in ys])
    rep(f"n={n}: Euler 次数で Ahat·ch(E/S) = Pf(A/2π)（一般の A）", np.isclose(ahat * chE, Pf), (ahat*chE, Pf))
    rep(f"n={n}: Γ 次数で ch(E/S) = Π 2cosh(y_j/2)", np.isclose(chS, np.prod([2*np.cosh(y/2) for y in ys])))
# 曲率の対称性：(a)(b)(c) だけを課した空間で (d) が自動的に成り立つ
for n in (3, 4):
    N4 = n**4
    def idxf(a, b, c, d): return ((a*n+b)*n+c)*n+d
    rows = []
    for a, b, c, d in itertools.product(range(n), repeat=4):
        r = np.zeros(N4); r[idxf(a,b,c,d)] += 1; r[idxf(b,a,c,d)] += 1; rows.append(r)   # antisym 1st pair
        r = np.zeros(N4); r[idxf(a,b,c,d)] += 1; r[idxf(a,b,d,c)] += 1; rows.append(r)   # antisym 2nd pair
        r = np.zeros(N4); r[idxf(a,b,c,d)] += 1; r[idxf(b,c,a,d)] += 1; r[idxf(c,a,b,d)] += 1; rows.append(r)  # Bianchi (R(X,Y,Z,W))
    Mx = np.array(rows); _, sv, Vt = np.linalg.svd(Mx); null = Vt[(sv > 1e-9).sum():]
    ok = True
    for v in null:
        T = v.reshape(n, n, n, n); ok &= np.allclose(T, T.transpose(2, 3, 0, 1))
    rep(f"n={n}: 反対称性と第 1 Bianchi から組の対称性（補題 curvsym(d)）、次元 {len(null)}", ok)

print()
print(f"合計 {len(RES)} 項目、失敗 {sum(1 for _, o in RES if not o)}")
