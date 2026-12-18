# 査読 R-D の検算（numpy・fractions のみ）。§6–§7（partD.tex・solD.tex）。
import math, random, itertools
from fractions import Fraction as Fr
import numpy as np

ok = []
def chk(name, cond):
    ok.append((name, bool(cond)))
    if not cond:
        print("FAIL:", name)

fl = math.floor
def frac(x): return x - fl(x)
def ceil(x): return -fl(-x)

random.seed(7)
def rfr(lo, hi, den=12):
    return Fr(random.randint(int(lo * den), int(hi * den)), den)

# ---------- 1. 定理 D:thm:large と問 D_sf ----------
def N_plus(spec, al):   # #{0<=mu<-al}
    return sum(1 for m in spec if 0 <= m < -al)
def N_minus(spec, al):  # #{-al<mu<0}
    return sum(1 for m in spec if -al < m < 0)
def xi(spec_window_a):  # xi_{A_a} = 1/2 - {a}
    return Fr(1, 2) - frac(spec_window_a)

for _ in range(400):
    a = rfr(-4, 4)
    al = rfr(-5, 5, 7)
    if (a + al).denominator == 1 or al == 0:
        continue
    spec = [k + a for k in range(-40, 40)]
    I = Fr(random.randint(-5, 5))
    ind = I - xi(a) + N_plus(spec, al) - N_minus(spec, al)
    # (a) の閉じた式
    chk("D_sf(a) closed form", ind == I - Fr(1, 2) + a - fl(a + al))
    if al > 0:
        chk("D_sf(a) N-", N_minus(spec, al) == fl(a + al) - fl(a))
    else:
        chk("D_sf(a) N+", N_plus(spec, al) == fl(a) - fl(a + al))
    # (c) 書き直し
    chk("D_sf(c)", ind == I - xi(a + al) - al)

# (b) sf: p<q 許される
for _ in range(300):
    a = rfr(-3, 3); p = rfr(-4, 4, 7); q = rfr(-4, 4, 7)
    if p >= q or (a + p).denominator == 1 or (a + q).denominator == 1:
        continue
    spec = [k + a for k in range(-40, 40)]
    def ind(al): return -xi(a) + N_plus(spec, al) - N_minus(spec, al)
    sf = sum(1 for m in spec if p < -m <= q)
    chk("prop sf = ind_p-ind_q", ind(p) - ind(q) == sf)
    chk("ex 6.10 floor formula", sf == fl(a + q) - fl(a + p))

# 単調性と跳び（一般の有限スペクトル、重複度つき）
for _ in range(200):
    spec = sorted(rfr(-3, 3, 5) for _ in range(8))
    al_list = sorted(set(rfr(-4, 4, 11) for _ in range(30)) - set(-m for m in spec))
    vals = [N_plus(spec, al) - N_minus(spec, al) for al in al_list]
    chk("monotone", all(vals[i] >= vals[i + 1] for i in range(len(vals) - 1)))
    for i in range(len(al_list) - 1):
        jump = sum(1 for m in spec if al_list[i] < -m < al_list[i + 1])
        chk("jump = sum dim V", vals[i] - vals[i + 1] == jump)

# ---------- 2. 系 D:cor:bAPS の符号、bAPS(c)、注意 D:rem:total ----------
for _ in range(50):
    I = Fr(random.randint(-9, 9), 2); eta = rfr(-3, 3); h = random.randint(0, 4)
    ip = I - (eta + h) / 2; im = I - (eta - h) / 2
    chk("bAPS(c)", im - ip == h)
    # D^- : ind_{±ε} D^- = -ind_{∓ε} D^+ = -I + (eta ∓ h)/2
    chk("D_total(c) +", -im == -I + (eta - h) / 2)
    chk("D_total(c) -", -ip == -I + (eta + h) / 2)
    chk("rem total", im + (-ip) == h)

# ---------- 3. D_total(a)：I(D,λ)^{-1} の極と留数の階数（有限次元の模型） ----------
rng = np.random.default_rng(1)
for h in range(0, 3):
    n = 5
    mus = np.concatenate([np.zeros(h), rng.choice([-2.0, -1.3, 0.7, 1.9], n - h)])
    Q, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    A = Q @ np.diag(mus) @ Q.conj().T
    S, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))  # ユニタリ σ
    def ID(l):
        Z = np.zeros((n, n), complex)
        return np.block([[Z, (-1j * l * np.eye(n) + A) @ S.conj().T], [S @ (1j * l * np.eye(n) + A), Z]])
    def IDinv(l):
        Z = np.zeros((n, n), complex)
        return np.block([[Z, np.linalg.inv(1j * l * np.eye(n) + A) @ S.conj().T],
                         [S @ np.linalg.inv(-1j * l * np.eye(n) + A), Z]])
    l = 0.31 + 0.17j
    chk("D_total inverse formula", np.allclose(ID(l) @ IDinv(l), np.eye(2 * n)))
    # λ=0 での留数（l*IDinv(l) の l→0 極限）の階数 = 2h、2位の項なし
    e1, e2 = 1e-5, 2e-5
    R1 = e1 * IDinv(e1); R2 = e2 * IDinv(e2)
    chk("pole order 1", np.allclose(R1, R2, atol=1e-3))
    chk("rank residue = 2h", np.linalg.matrix_rank(R1, tol=1e-3) == 2 * h)
    chk("dim Ker I(D,0) = 2h", 2 * n - np.linalg.matrix_rank(ID(0.0), tol=1e-8) == 2 * h)

# ---------- 4. 定理 D:thm:RS・例 D:ex:CP1・問 D_RS ----------
def RS_CP1(d, a1, a2):
    m1, m2 = ceil(a1), ceil(a2)
    # 核：z^k e_1、0 で k>a1（x^{a1}L_b に入る）、∞ で d-k>a2
    ker = [k for k in range(-60, 60) if k > a1 and d - k > a2]
    # 余核：J(w)=Σ b_k z^k dz/z ⊗ e_1^*、0 で k > -a1、∞ で -k-d > -a2
    cok = [k for k in range(-60, 60) if k > -a1 and -k - d > -a2]
    return m1, m2, len(ker), len(cok)

for _ in range(500):
    d = random.randint(-5, 6)
    a1 = rfr(-4, 4, 7); a2 = rfr(-4, 4, 7)
    if a1.denominator == 1 or a2.denominator == 1:
        continue
    m1, m2, k, c = RS_CP1(d, a1, a2)
    chk("RS ker", k == max(0, d - m1 - m2 + 1))
    chk("RS cok", c == max(0, m1 + m2 - d - 1))
    chk("RS index", k - c == d + 1 - m1 - m2)
    # 一般 g の公式 (g=0): deg W +1 - g
    chk("RS = chi(W)", k - c == (d - m1 - m2) + 1)

# D_RS(c)：d=0、α2=1/2、α1 を 1/2 → -3/2
tab = {}
for a1 in [Fr(1, 2), Fr(-1, 2), Fr(-3, 2)]:
    _, _, k, c = RS_CP1(0, a1, Fr(1, 2)); tab[a1] = (k, c)
chk("D_RS(c) table", tab == {Fr(1, 2): (0, 1), Fr(-1, 2): (0, 0), Fr(-3, 2): (1, 0)})
# 解答 (c) の Q=ρ_c^{-1}∂̄ρ_c の照合：重み s=∓1/4、c=(0,1/2) と (-1,1/2)
for c1, rankE_expected in [(Fr(0), 0), (Fr(-1), 1)]:
    c = (c1, Fr(1, 2))
    al, be = Fr(-1, 4), Fr(1, 4)
    chk("beta<=alpha+1", be <= al + 1)
    kA = RS_CP1(0, c[0] + al, c[1] + al)[2]; kB = RS_CP1(0, c[0] + be, c[1] + be)[2]
    cA = RS_CP1(0, c[0] + al, c[1] + al)[3]; cB = RS_CP1(0, c[0] + be, c[1] + be)[3]
    # 帯 (α,β) の中の Q の指標根の数：Y_i で -Im ∈ Z - c_i
    dF = sum(1 for ci in c for k in range(-10, 10) if al < k - ci < be)
    chk("dF=1", dF == 1)
    chk("rank E", kA - kB == rankE_expected)
    chk("cok side d-rankE", cB - cA == dF - rankE_expected)
    chk("Q m2 stays 1", ceil(c[1] + al) == ceil(c[1] + be) == 1)
# Q の形式解：c1=-1 で ρ_c^{-1} z^{-1} = x * x^{-1} e^{-iθ} = e^{-iθ}（x によらない、λ=0）
x, th = 0.37, 1.1
chk("Q formal sol", abs(x * (x * np.exp(1j * th)) ** -1 - np.exp(-1j * th)) < 1e-12)

# 例 D:ex:CP1：N_±(α) と ind_α = d+1-m
for _ in range(200):
    d = random.randint(-3, 5); al = rfr(-4, 4, 7)
    if al.denominator == 1:
        continue
    m = ceil(al)
    spec = list(range(-50, 50))
    ind = d + N_plus(spec, al) - N_minus(spec, al)  # ind_ε = d（h=1, η=0, ∫ = d+1/2）
    chk("CP1 stair", ind == d + 1 - m)
# ind_ε = d の確認：∫Td ch = d + χ/2、N=1 なら χ(X°)=1、境界の (η+h)/2=1/2
for d in range(-3, 4):
    chk("CP1 ind_eps", Fr(d) + Fr(1, 2) - Fr(1, 2) == d + 1 - 0 - 1)

# 注意 D:rem:RSbAPS：d+1-g-N = d + (2-2g-N)/2 - N/2
for g in range(0, 4):
    for N in range(1, 5):
        for d in range(-3, 4):
            chk("RS vs bAPS (GB)", d + 1 - g - N == d + Fr(2 - 2 * g - N, 2) - Fr(N, 2))

# ---------- 5. 系 D:cor:flatlog と問 D_deg ----------
for _ in range(300):
    N = random.randint(1, 5); g = random.randint(0, 3)
    rs = [rfr(-3, 3, 7) for _ in range(N - 1)]
    deg = random.randint(-4, 4)
    rs.append(Fr(deg) - sum(rs))       # deg V = Σ r_i
    if any(r.denominator == 1 for r in rs):
        continue
    lhs = deg + 1 - g - sum(ceil(r) for r in rs)
    rhs = 1 - g - N + sum(frac(r) for r in rs)
    chk("flatlog two forms", lhs == rhs)
    S = sum(frac(r) for r in rs)
    chk("D_deg(b)", S.denominator == 1 and 1 <= S <= N - 1)
# N=1 では Σr_i=deg∈Z なので r_1∈Z（上のループで非整数は作れず除外される）
# D_deg(c): CP^1, h(1,1)=|z|^{-2r}、∞ で |w|^{2r} = |w|^{-2(-r)}
for r in [Fr(1, 3), Fr(-5, 4), Fr(7, 3)]:
    chk("D_deg(c) index", 1 - 0 - 2 + frac(r) + frac(-r) == 0)
    _, _, k, c = RS_CP1(0, r, -r)
    chk("D_deg(c) ker=cok=0", k == 0 and c == 0)
# 一般の d の 2 点：h(e_0,e_0)=|z|^{-2r0} なら ∞ で r1 = d - r0
for d in range(-3, 4):
    r0 = Fr(1, 3)
    zz = 2.7 + 0.4j; w = 1 / zz
    h0 = abs(zz) ** (-2 * float(r0))
    h1 = abs(w) ** (-2 * d) * h0       # e_0 = w^d e_1
    chk("residue at infinity", abs(h1 - abs(w) ** (-2 * float(d - r0))) < 1e-12)

# ---------- 6. 命題 D:prop:local（数値の差分） ----------
def num_d(f, z, h=1e-6):
    # Wirtinger 微分 ∂_z, ∂_{z̄}
    fx = (f(z + h) - f(z - h)) / (2 * h); fy = (f(z + 1j * h) - f(z - 1j * h)) / (2 * h)
    return (fx - 1j * fy) / 2, (fx + 1j * fy) / 2
for r in [0.3, -1.7, 2.0]:
    z0 = 0.4 * np.exp(0.9j)
    # (a) 接続形式 ∂ log |z|^{-2r} = -r dz/z
    dz, dzb = num_d(lambda z: np.log(abs(z) ** (-2 * r)), z0)
    chk("local(a) Chern form", abs(dz - (-r / z0)) < 1e-6)
    # (c) z̄∂_{z̄} x^r = r/2 x^r
    dz, dzb = num_d(lambda z: abs(z) ** r, z0)
    chk("local(c)", abs(np.conj(z0) * dzb - r / 2 * abs(z0) ** r) < 1e-6)
    # (b) ∇e = d(x^r)·1 + x^r(-r dz/z)·1 = -i r dθ ⊗ e : dx/x - dz/z = -i dθ
    # 成分で確かめる：dθ = (dz/z - dz̄/z̄)/(2i)、dx/x = (dz/z + dz̄/z̄)/2
    cz = r * (0.5 / z0) - r / z0; czb = r * (0.5 / np.conj(z0))   # (dz, dz̄) 成分
    tz = -1j * r * (1 / z0) / (2j); tzb = -1j * r * (-1 / np.conj(z0)) / (2j)
    chk("local(b)", abs(cz - tz) < 1e-12 and abs(czb - tzb) < 1e-12)
# (e)・A:lem:xpow：z^k ∈ x^r L_b（0 の近く）⇔ ∫_0 x^{2k-2r-1} dx < ∞ ⇔ k > r
for k in range(-3, 4):
    for r in [Fr(-5, 2), Fr(1, 3), Fr(2, 1)]:
        chk("z^k in x^r Lb", (2 * k - 2 * r > 0) == (k > r))

# ---------- 7. 問 D_GB ----------
for a in [0.0, 0.3, -1.0, 2.6]:
    for k in range(-4, 5):
        kap = k + a
        A = np.array([[0, 1j * kap], [-1j * kap, 0]])
        chk("GB A selfadjoint", np.allclose(A, A.conj().T))
        ev = np.sort(np.linalg.eigvalsh(A))
        chk("GB eigen ±(k+a)", np.allclose(ev, sorted([-abs(kap), abs(kap)])))
        s = np.diag([1, -1])
        # σ(∂_s + A) の A 部分が [[0,D],[D,0]]、D=iκ
        chk("GB sigma A", np.allclose(s @ A, np.array([[0, 1j * kap], [1j * kap, 0]])))
    hA = sum(2 for k in range(-10, 10) if abs(k + a) < 1e-12)
    chk("GB h", hA == (2 if abs(a - round(a)) < 1e-12 else 0))
    mono = np.exp(-2j * np.pi * a)
    h0 = 1 if abs(mono - 1) < 1e-12 else 0
    chk("GB local system", 2 * h0 == hA)
# (c) ind_{±ε} = 2-2g-N ∓ #{a_i∈Z}
for g in range(3):
    for N in range(1, 4):
        for nz in range(N + 1):
            ip = (2 - 2 * g - N) - Fr(0 + 2 * nz, 2); im = (2 - 2 * g - N) - Fr(0 - 2 * nz, 2)
            chk("GB(c)", ip == 2 - 2 * g - N - nz and im == 2 - 2 * g - N + nz)
# ⋆ と d^* の符号（(a) の行列）：多項式の試験関数で記号的に、e^{iks} e^{ikθ} 型
for (ks, kt, a) in [(0.7, 2, 0.3), (-1.1, -1, 1.5)]:
    # f = F e^{ks s + i kt θ}, g = G e^{...}：∂_s → ks、D_θ → i(kt+a)
    D = 1j * (kt + a)
    M = np.array([[ks, D], [D, -ks]])
    # 直接：p = ∂_s f + D g、q = D f - ∂_s g
    F, G = 1.3 - 0.2j, -0.4 + 2j
    chk("GB (a) matrix", np.allclose(M @ np.array([F, G]), [ks * F + D * G, D * F - ks * G]))

# ---------- 8. 命題 D:prop:logb の式（数値差分） ----------
r0, t0 = 0.8, 0.6
z0 = r0 * np.exp(1j * t0)
f = lambda z: np.sin(z.real) * np.exp(0.3 * z.imag) + 0.5 * z.real * z.imag
fz, fzb = num_d(f, z0)
rdr = r0 * (f(r0 * 1.000001 * np.exp(1j * t0)) - f(r0 * 0.999999 * np.exp(1j * t0))) / (2e-6 * r0)
dth = (f(r0 * np.exp(1j * (t0 + 1e-6))) - f(r0 * np.exp(1j * (t0 - 1e-6)))) / 2e-6
chk("z∂z = (r∂r - i∂θ)/2", abs(z0 * fz - (rdr - 1j * dth) / 2) < 1e-5)
chk("2Re(z∂z)=r∂r", abs((z0 * fz + np.conj(z0) * fzb) - rdr) < 1e-5)
chk("2Re(iz∂z)=∂θ", abs((1j * z0 * fz - 1j * np.conj(z0) * fzb) - dth) < 1e-5)

# ---------- 9. 問 D_log(a)：変換行列の係数 ----------
# u' = 1/u、w_1 ∂_{w_1} の z_1∂_{z_1} の係数 = 1 + w_1 ∂_{w_1} log u'（1 変数の例で）
uu = lambda w: 2 + w + 0.3 * w ** 2     # u'(w)
zf = lambda w: w * uu(w)                 # z_1 = w_1 u'
w0 = 0.2 + 0.1j; hh = 1e-6
dzdw = (zf(w0 + hh) - zf(w0 - hh)) / (2 * hh)
coef = w0 / zf(w0) * dzdw
dlog = (np.log(uu(w0 + hh)) - np.log(uu(w0 - hh))) / (2 * hh)
chk("D_log(a) coefficient", abs(coef - (1 + w0 * dlog)) < 1e-8)

# ---------- 10. 例 D:ex:S1 ----------
for a in [Fr(0), Fr(1, 3), Fr(-7, 4), Fr(2)]:
    I = Fr(3, 2)
    h = 1 if a.denominator == 1 else 0
    ie = I - xi(a); ime = ie + h
    chk("ex S1 eps", ie == I - Fr(1, 2) + frac(a))
    chk("ex S1 ind integer mod", (I - (Fr(1, 2) - frac(a))) == ie)

n = len(ok); bad = [x for x, c in ok if not c]
print(f"rv_D: {n - len(bad)}/{n} OK" + ("" if not bad else f"  FAIL: {sorted(set(bad))}"))
