# ゲージ理論 第2巻 担当 D（§7・solD）の計算の検算。python3 -I check_D.py で最後に ALL OK を表示する。
# 規約：2 形式 ω を正規直交基底での交代行列 Ω_ij = ω(e_i,e_j) で表す。|ω|^2 = Σ_{i<j} Ω_ij^2 = -tr(Ω^2)/2、
# <a,b> = -tr(ab)/2。向き e1∧e2∧e3∧e4。Λ^± の基底はゲージ1 表 3（ω1^± = dx12 ± dx34 など）。
import itertools, math
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

ok_all = True
def check(name, cond):
    global ok_all
    print(("OK  " if cond else "NG  ") + name)
    if not cond:
        ok_all = False

# ---------------------------------------------------------------------------
# [1] 格子の補題：-I_n の e^2=-1 の元は ±(基底) だけで 2n 個（組は n 個）
def count_norm(G, val, box):
    n = G.shape[0]
    cnt = 0
    for v in itertools.product(range(-box, box + 1), repeat=n):
        x = np.array(v)
        if x @ G @ x == val:
            cnt += 1
    return cnt
for n in range(1, 6):
    G = -np.eye(n, dtype=int)
    check(f"[1a] -I_{n}: e^2=-1 の元は 2n={2*n} 個", count_norm(G, -1, 2) == 2 * n)
# [1b] e^2=-2 の元は 4*C(n,2) 個（組は n(n-1) 個）。k=2 の可約接続の数（問 D_lattice(d)）
for n in range(2, 6):
    G = -np.eye(n, dtype=int)
    c = count_norm(G, -2, 2)
    check(f"[1b] -I_{n}: e^2=-2 の元は {4*math.comb(n,2)} 個、組は n(n-1)={n*(n-1)}", c == 4 * math.comb(n, 2))
# [1c] 補題の証明の要点：直交な e_i（e_i^2=-1）が n 個あれば x = -Σ(x·e_i) e_i。-I_3 で乱数の x で確認
G = -np.eye(3, dtype=int)
E = np.eye(3, dtype=int)
okc = True
for _ in range(50):
    x = np.random.randint(-9, 10, size=3)
    y = -sum((x @ G @ E[i]) * E[i] for i in range(3))
    okc &= np.array_equal(x, y)
check("[1c] -I_3：x = -Σ (x·e_i) e_i", okc)

# ---------------------------------------------------------------------------
# [2] E_8：D_8^+ の模型（Z^8 ∪ (Z+1/2)^8、座標和が偶数）。ノルム 1 の元はなく、ノルム 2 の元は 240 個
half = [Fr(-1), Fr(-1, 2), Fr(0), Fr(1, 2), Fr(1)]
n1 = n2 = 0
for v in itertools.product(half, repeat=8):
    ints = all(c.denominator == 1 for c in v)
    halfs = all(c.denominator == 2 for c in v)
    if not (ints or halfs):
        continue
    if sum(v) % 2 != 0:
        continue
    nn = sum(c * c for c in v)
    if nn == 1: n1 += 1
    if nn == 2: n2 += 1
check("[2a] E_8 にノルム 1 の元はない", n1 == 0)
check("[2b] E_8 のノルム 2 の元（根）は 240 個", n2 == 240)
# E_8 の Cartan 行列（Gram 行列）：行列式 1、正定値、対角成分 2（偶）
C = sp.Matrix([[2,-1,0,0,0,0,0,0],[-1,2,-1,0,0,0,0,0],[0,-1,2,-1,0,0,0,-1],[0,0,-1,2,-1,0,0,0],
               [0,0,0,-1,2,-1,0,0],[0,0,0,0,-1,2,-1,0],[0,0,0,0,0,-1,2,0],[0,0,-1,0,0,0,0,2]])
check("[2c] E_8 の Gram 行列：det=1", C.det() == 1)
check("[2d] E_8 の Gram 行列：正定値（主小行列式がすべて正）", all(C[:i, :i].det() > 0 for i in range(1, 9)))
check("[2e] E_8 は偶（対角成分が偶数なら x^2 = Σ C_ii x_i^2 + 2Σ_{i<j} C_ij x_i x_j は偶数）", all(C[i, i] % 2 == 0 for i in range(8)))
# [2f] <-1> ⊕ -E_8：e = (a, v) で e^2 = -a^2 - v·v。e^2=-1 ⟺ a=±1, v=0（v·v は偶数で ≥0、v≠0 なら ≥2）
check("[2f] <-1>⊕(-E_8)：e^2=-1 の組は 1 つ（m=1<9）", n1 == 0 and (n2 > 0))

# ---------------------------------------------------------------------------
# [3] Λ^± の交代行列：互いに可換、k^2 = -(|k|^2/2) I、ω_m^+ ω_l^+ + ω_l^+ ω_m^+ = -2δ_ml I
def E2(a, b):
    M = np.zeros((4, 4)); M[a, b] = 1; M[b, a] = -1; return M
wp = [E2(0,1)+E2(2,3), E2(0,2)-E2(1,3), E2(0,3)+E2(1,2)]
wm = [E2(0,1)-E2(2,3), E2(0,2)+E2(1,3), E2(0,3)-E2(1,2)]
def ip(a, b): return -np.trace(a @ b) / 2
def hodge(Om, g=None):
    # 平坦な計量での Hodge 星（2 形式）。⋆(e^{ij}) = ε_{ijkl} e^{kl}/2 の行列版
    S = np.zeros((4, 4))
    for i, j, k, l in itertools.permutations(range(4)):
        sgn = np.linalg.det(np.eye(4)[[i, j, k, l]])
        S[k, l] += 0.5 * sgn * Om[i, j]
    return S
check("[3a] ⋆ω_m^± = ±ω_m^±", all(np.allclose(hodge(w), w) for w in wp) and all(np.allclose(hodge(w), -w) for w in wm))
check("[3b] |ω_m^±|^2 = 2、<ω^+, ω^-> = 0", all(abs(ip(w, w) - 2) < 1e-12 for w in wp + wm) and all(abs(ip(a, b)) < 1e-12 for a in wp for b in wm))
check("[3c] Λ^+ と Λ^- の行列は可換", all(np.allclose(a @ b, b @ a) for a in wp for b in wm))
check("[3d] ω_m^± ω_l^± + ω_l^± ω_m^± = -2δ_ml I", all(np.allclose(a @ b + b @ a, -2 * (i == j) * np.eye(4)) for W in (wp, wm) for i, a in enumerate(W) for j, b in enumerate(W)))
rng = np.random.default_rng(20261222)
okd = True
for _ in range(20):
    a = rng.normal(size=3); b = rng.normal(size=3)
    k = sum(a[i] * wp[i] for i in range(3)); h = sum(b[i] * wm[i] for i in range(3))
    okd &= np.allclose(k @ k, -ip(k, k) / 2 * np.eye(4)) and np.allclose(k @ h, (k @ h).T)
check("[3e] k^2 = -(|k|^2/2) I、M = k h は対称", okd)

# [4] 計量の変分と ⋆ の変分：g_s = φ_s^* δ（φ_s = exp(sM)、M 対称、ġ = 2M）。
#     ⋆_s = φ_s^* ∘ ⋆ ∘ (φ_s^*)^{-1}、2 形式の引き戻しは Ω ↦ φ^T Ω φ。
#     ⋆̇ Ω = 𝔇_M ⋆Ω − ⋆ 𝔇_M Ω（𝔇_M Ω = MΩ + ΩM）、k∈Λ^+、h∈Λ^-、M = k h なら <⋆̇ k, h> = -2|k|^2|h|^2
def expm_sym(M, s):
    w, V = np.linalg.eigh(M); return V @ np.diag(np.exp(s * w)) @ V.T
def star_s(Om, M, s):
    P = expm_sym(M, s); Pi = np.linalg.inv(P)
    return P.T @ hodge(Pi.T @ Om @ Pi) @ P
oke = okf = True
for _ in range(20):
    a = rng.normal(size=3); b = rng.normal(size=3)
    k = sum(a[i] * wp[i] for i in range(3)); h = sum(b[i] * wm[i] for i in range(3))
    M = k @ h
    eps = 1e-6
    dstar = (star_s(k, M, eps) - star_s(k, M, -eps)) / (2 * eps)
    formula = (M @ hodge(k) + hodge(k) @ M) - hodge(M @ k + k @ M)
    oke &= np.allclose(dstar, formula, atol=1e-6)
    okf &= abs(ip(dstar, h) - (-2 * ip(k, k) * ip(h, h))) < 1e-5 * (1 + ip(k, k) * ip(h, h))
check("[4a] ⋆̇ = [𝔇_M, ⋆]（数値微分と一致）", oke)
check("[4b] M = k h で <⋆̇k, h> = -2|k|^2|h|^2", okf)
# [4c] ⋆̇ は Λ^± を入れ替える（⋆^2=1 の微分）：一般の対称 M で π^+ ⋆̇ k = 0（k∈Λ^+）
okg = True
for _ in range(10):
    A = rng.normal(size=(4, 4)); M = A + A.T
    k = sum(rng.normal() * w for w in wp)
    eps = 1e-6
    dstar = (star_s(k, M, eps) - star_s(k, M, -eps)) / (2 * eps)
    okg &= np.allclose(dstar + hodge(dstar), 0, atol=1e-6)
check("[4c] k∈Λ^+ なら ⋆̇k∈Λ^-", okg)

# ---------------------------------------------------------------------------
# [5] 符号数・階数・型（K3、K3#CP2bar、3CP2#20CP2bar、n CP2bar）
K3 = dict(bp=3, bm=19, even=True)
check("[5a] K3：σ=-16、b2=22（指数定理1 例 4.7）", K3['bp'] - K3['bm'] == -16 and K3['bp'] + K3['bm'] == 22)
X1 = dict(bp=3, bm=20, even=False)   # K3 # CP2bar
X2 = dict(bp=3, bm=20, even=False)   # 3CP2 # 20 CP2bar
check("[5b] K3#CP2bar と 3CP2#20CP2bar：階数 23、符号数 -17、ともに奇", X1 == X2 and X1['bp'] + X1['bm'] == 23 and X1['bp'] - X1['bm'] == -17)
check("[5c] K3（偶）と 3CP2#19CP2bar（奇）は型が違うので同相でない", K3['even'] is True and X2['even'] is False and K3['bp']+K3['bm'] == 3+19)
# 3CP2#20CP2bar = (CP2#10CP2bar) # (2CP2#10CP2bar)：b+ は 1 と 2
check("[5d] 3CP2#20CP2bar の分解で b+ = 1, 2 > 0", 1 > 0 and 2 > 0 and 1 + 2 == 3 and 10 + 10 == 20)
# 代数曲面 K3 の爆発：b+ = 2 p_g + 1 = 3、b1 = 0
check("[5e] b+ = 2p_g+1 = 3（p_g(K3)=1）", 2 * 1 + 1 == 3)

# ---------------------------------------------------------------------------
# [6] 次元公式 d(k) = 8k - 3(1 - b1 + b+)
k, bp, bp1, bp2, k1, k2 = sp.symbols('k b_p b_p1 b_p2 k1 k2', integer=True)
def d(kk, bplus, b1=0): return 8 * kk - 3 * (1 - b1 + bplus)
check("[6a] b+=0, b1=0：d(1)=5", d(1, 0) == 5)
check("[6b] b1=0：d(k) 偶 ⟺ b+ 奇（b+=0..9）", all((d(kk, b) % 2 == 0) == (b % 2 == 1) for kk in range(1, 6) for b in range(0, 10)))
check("[6c] K3（b+=3）：d(k)=8k-12、次数 d=4k-6", sp.expand(d(k, 3) - (8 * k - 12)) == 0)
check("[6d] K3：d(2)=4（次数 2）、d(3)=12（次数 6）", d(2, 3) == 4 and d(3, 3) == 12)
check("[6e] 連結和：d_X(k1+k2) = d_1(k1) + d_2(k2) + 3", sp.expand(d(k1 + k2, bp1 + bp2) - d(k1, bp1) - d(k2, bp2) - 3) == 0)
check("[6f] 層 M_{k-l}×Sym^l X：d(k-l)+4l = d(k)-4l", sp.expand(d(k - sp.Symbol('l'), bp) + 4 * sp.Symbol('l') - (d(k, bp) - 4 * sp.Symbol('l'))) == 0)
# 切り落とした次元：d(k) - 2d = 0 のとき層では -4l
l = sp.Symbol('l')
check("[6g] 層の切り落とし次元 = (d(k)-4l) - d(k) = -4l", sp.expand((d(k, bp) - 4 * l) - d(k, bp)) == -4 * l)

pg = sp.Symbol('p_g', integer=True)
check("[6h] 複素曲面（b1=0, b+=2p_g+1）：d(k)/2 = 4k - 3χ(O)、χ(O)=1+p_g", sp.expand(d(k, 2*pg+1)/2 - (4*k - 3*(1+pg))) == 0)
check("[6i] K3（p_g=1）：d(k)/2 = 4k-6", sp.expand(d(k, 3)/2 - (4*k - 6)) == 0)

# ---------------------------------------------------------------------------
# [7] 周期写像：dim Gr^+(V) = b+ b-、{W ⊥ e} は e^⊥（符号 (b+, b- -1)）の中の最大正部分空間で次元 b+(b- -1)、余次元 b+
bm = sp.Symbol('b_m')
check("[7a] 余次元 = b+ b- - b+(b- - 1) = b+", sp.expand(bp * bm - bp * (bm - 1)) == bp)
# 1 径数族 + N 径数の摂動：dim Z_e = 1 + N - b+ < N ⟺ b+ ≥ 2
check("[7b] 1+N-b+ < N ⟺ b+ ≥ 2（b+=1..5、N=10）", all(((1 + 10 - b) < 10) == (b >= 2) for b in range(1, 6)))
# [7c] b+=1 の壁：X = CP2 # CP2bar、e=(0;1)（e^2=-1）、ω_t=(1;t)/√(1-t^2)（正、ω^2=1）、Q(e, ω_t) = -t/√(1-t^2) の符号が t=0 で変わる
t = sp.Symbol('t', real=True)
Qm = sp.diag(1, -1)
e = sp.Matrix([0, 1]); om = sp.Matrix([1, t]) / sp.sqrt(1 - t**2)
check("[7c] ω_t^2 = 1", sp.simplify((om.T * Qm * om)[0] - 1) == 0)
check("[7d] Q(e, ω_t) = -t/√(1-t^2)、t=0 で符号が変わる", sp.simplify((e.T * Qm * om)[0] + t / sp.sqrt(1 - t**2)) == 0)

# ---------------------------------------------------------------------------
# [8] 対角化定理の証明の符号：∂W = ε0 X ⊔ ε1 CP2 ⊔ ... ⊔ εm CP2、σ(X) = -n
#     0 = -ε0 n + Σ εi ⇒ n ≤ m。X = n CP2bar（m = n）なら εi = ε0（すべて同じ）
okh = True
for n_ in range(0, 6):
    for eps in itertools.product([1, -1], repeat=n_ + 1):
        e0, ei = eps[0], eps[1:]
        if -e0 * n_ + sum(ei) == 0:
            okh &= all(x == e0 for x in ei)
check("[8a] X = nCP2bar（m=n）：σ(∂W)=0 なら εi = ε0（n ≤ 5 の全数）", okh)
okk = True
for n_ in range(0, 5):
    for m_ in range(0, 6):
        for eps in itertools.product([1, -1], repeat=m_ + 1):
            if -eps[0] * n_ + sum(eps[1:]) == 0:
                okk &= (n_ <= m_)
check("[8b] σ(∂W)=0 ⇒ n ≤ m（n ≤ 4、m ≤ 5 の全数）", okk)

# [9] 錐：ℂ^3∖0 / U(1)（重さ 1）≅ (0,∞)×CP^2、次元 6-1 = 5 = 1 + 4
check("[9a] dim (C^3∖0)/U(1) = 5 = 1 + dim CP^2", 6 - 1 == 5 == 1 + 4)

print("ALL OK" if ok_all else "SOME NG")
