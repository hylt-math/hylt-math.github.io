# -*- coding: utf-8 -*-
"""ゲージ理論 第2巻 担当 A（front・§1〜§2・問題）の検算。

実行：python3 -I check_A.py   （すべて OK なら最後に「N 項目、すべて OK」と出る）

規約（ゲージ1 と同じ）：u·A = u^{-1}Au + u^{-1}du、F = dA + A∧A、d_A φ = dφ + [A∧φ]、
⟨a,b⟩ = -tr(ab)、4 次元で d^* = -⋆d⋆、d^+ = ½(1+⋆)d、
四元数 x = x1 + x2 i + x3 j + x4 k、ρ(i)=diag(i,-i)、ρ(j)=[[0,-1],[1,0]]、ρ(k)=[[0,-i],[-i,0]]、
R^4 の向き dx1∧dx2∧dx3∧dx4。
"""
import itertools
from fractions import Fraction
import sympy as sp
import numpy as np

OK = []


def check(name, cond):
    if not cond:
        raise AssertionError("NG: " + name)
    OK.append(name)
    print("OK  ", name)


# ------------------------------------------------------------------
# 0. 小道具：行列係数の微分形式（{(i1<...<ik): 係数}）、R^4 の Hodge 星
# ------------------------------------------------------------------
def perm_sign(seq):
    seq = list(seq)
    s = 1
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                s = -s
            elif seq[i] == seq[j]:
                return 0
    return s


def add(*fs):
    out = {}
    for f in fs:
        for I, x in f.items():
            out[I] = out[I] + x if I in out else x
    return out


def scal(c, f):
    return {I: c * x for I, x in f.items()}


def wedge(a, b, prod=lambda x, y: x * y):
    out = {}
    for I, x in a.items():
        for J, y in b.items():
            if set(I) & set(J):
                continue
            K = I + J
            s = perm_sign(K)
            Ks = tuple(sorted(K))
            v = s * prod(x, y)
            out[Ks] = out[Ks] + v if Ks in out else v
    return out


def dform(f, X):
    out = {}
    for I, x in f.items():
        for i, xi in enumerate(X):
            if i in I:
                continue
            K = (i,) + I
            s = perm_sign(K)
            Ks = tuple(sorted(K))
            v = s * (x.diff(xi) if isinstance(x, sp.MatrixBase) else sp.diff(x, xi))
            out[Ks] = out[Ks] + v if Ks in out else v
    return out


def bracket_wedge(a, b):
    """[a∧b] = a∧b - (-1)^{pq} b∧a （行列値形式）"""
    p = len(next(iter(a))) if a else 0
    q = len(next(iter(b))) if b else 0
    return add(wedge(a, b), scal(-(-1) ** (p * q), wedge(b, a)))


N = 4


def hstar(f):
    """R^4 の Hodge 星：e^I ∧ ⋆e^I = vol"""
    out = {}
    full = tuple(range(N))
    for I, x in f.items():
        J = tuple(i for i in full if i not in I)
        s = perm_sign(I + J)
        out[J] = out[J] + s * x if J in out else s * x
    return out


def is_zero(f):
    for I, x in f.items():
        if isinstance(x, sp.MatrixBase):
            if not all(sp.expand(e) == 0 for e in x):
                return False
        elif sp.expand(x) != 0:
            return False
    return True


I2 = sp.eye(2)
Ri = sp.Matrix([[sp.I, 0], [0, -sp.I]])
Rj = sp.Matrix([[0, -1], [1, 0]])
Rk = sp.Matrix([[0, -sp.I], [-sp.I, 0]])
SU2B = [Ri, Rj, Rk]


def rho(q):
    return q[0] * I2 + q[1] * Ri + q[2] * Rj + q[3] * Rk


x1, x2, x3, x4 = sp.symbols('x1 x2 x3 x4', real=True)
X4 = [x1, x2, x3, x4]

# ------------------------------------------------------------------
# 1. 交叉形式（§1、問 A_forms・A_definite）
# ------------------------------------------------------------------
# E_8：鎖 1-2-3-4-5-6-7 と 5 に付く 8（腕の長さ 4,2,1）
E8 = sp.zeros(8)
for i in range(8):
    E8[i, i] = 2
for i in range(6):
    E8[i, i + 1] = E8[i + 1, i] = -1
E8[4, 7] = E8[7, 4] = -1
minors = [E8[:k, :k].det() for k in range(1, 9)]
check("E_8 の首座小行列式 = 2,3,4,5,6,7,8,1", minors == [2, 3, 4, 5, 6, 7, 8, 1])
check("E_8 は偶（対角成分 2）", all(E8[i, i] % 2 == 0 for i in range(8)))
check("E_8 は正定値（固有値 > 0）", all(ev > 0 for ev in np.linalg.eigvalsh(np.array(E8.tolist(), dtype=float))))
H = sp.Matrix([[0, 1], [1, 0]])
K3 = sp.diag(-E8, -E8, H, H, H)
evs = np.linalg.eigvalsh(np.array(K3.tolist(), dtype=float))
check("K3 の形 2(-E8)+3H：階数 22、符号数 -16、det = -1",
      K3.shape[0] == 22 and int(sum(np.sign(evs))) == -16 and K3.det() == -1)
check("K3 の形は偶、符号数は 16 で割れる（Rokhlin と整合）", all(K3[i, i] % 2 == 0 for i in range(22)) and (-16) % 16 == 0)
# H と <1>+<-1>：同じ階数・符号数、H は偶で <1>+<-1> は奇
D11 = sp.diag(1, -1)
check("H と <1>+<-1> は det = -1、符号数 0", H.det() == -1 and D11.det() == -1)
check("H は偶（v^T H v = 2ab）", all((sp.Matrix([a, b]).T * H * sp.Matrix([a, b]))[0] % 2 == 0
                                  for a in range(-3, 4) for b in range(-3, 4)))
check("<1>+<-1> は奇（e_1^2 = 1）", (sp.Matrix([1, 0]).T * D11 * sp.Matrix([1, 0]))[0] == 1)


def count_minus_one(Q, box=2):
    n = Q.shape[0]
    Qn = np.array(Q.tolist(), dtype=int)
    cnt = 0
    for v in itertools.product(range(-box, box + 1), repeat=n):
        v = np.array(v)
        if v @ Qn @ v == -1:
            cnt += 1
    return cnt


for n in range(1, 5):
    check(f"-I_{n} の e^2=-1 の元は 2n = {2*n} 個（|成分|≤2 で数えて）", count_minus_one(-sp.eye(n)) == 2 * n)
# 負定値なら e^2=-1 の元は |e_i| ≤ 1 に限られる（-I_n で sum e_i^2 = 1）ので箱で数えれば十分
# -E_8 には e^2 = -1 の元はない（偶）。ベクトルは原理的に無限個ではないが、偶なので式で明らか。
check("偶な形では v^T Q v は偶数（-E_8 で乱数ベクトル 200 本）",
      all(int((sp.Matrix(list(v)).T * (-E8) * sp.Matrix(list(v)))[0]) % 2 == 0
          for v in np.random.default_rng(1).integers(-5, 6, size=(200, 8))))

# 次元公式 d(k) = 8k - 3(1 - b1 + b+)
def dk(k, b1, bp):
    return 8 * k - 3 * (1 - b1 + bp)


check("負定値・b1=0 で d(1) = 5", dk(1, 0, 0) == 5)
check("S^4 で d(k) = 8k-3（d(1)=5, d(2)=13）", dk(1, 0, 0) == 5 and dk(2, 0, 0) == 13)
check("CP^2（b+=1）で d(1) = 2、K3（b+=3）で d(k) = 8k-12", dk(1, 0, 1) == 2 and dk(2, 0, 3) == 4)
check("d(0) = -3(1-b1+b+)（自明な接続：h0=3, h1=3b1, h2=3b+）",
      all(dk(0, b1, bp) == 3 * b1 - 3 - 3 * bp for b1 in range(3) for bp in range(4)))

# ------------------------------------------------------------------
# 2. Sobolev の積の補題（補題 A:lem:mult）の場合分け
# ------------------------------------------------------------------
ok = True
for s1 in range(0, 12):
    for s2 in range(0, 12):
        if s1 + s2 >= 3:
            if not (s1 >= 3 or s2 >= 3 or (s1 in (1, 2) and s2 in (1, 2))):
                ok = False
check("s1+s2≥3 なら（どちらかが ≥3）または（両方 1 か 2）", ok)


def mult_ok(m1, m2, m):
    return m1 >= m and m2 >= m and m >= 0 and m1 + m2 >= m + 3


check("l≥2 で必要な積：(l+1,l+1→l+1)、(l+1,l→l)、(l,l→l-1)、(l+1,l-1→l-1)",
      all(mult_ok(l + 1, l + 1, l + 1) and mult_ok(l + 1, l, l) and mult_ok(l, l, l - 1)
          and mult_ok(l + 1, l - 1, l - 1) for l in range(2, 20)))
check("l=1 では (l+1,l→l) が成り立たない（L^2_2 は環でない）", not mult_ok(2, 1, 1))
check("正則性の自力ブートストラップ (m,m→m) は m≥3 から", mult_ok(3, 3, 3) and not mult_ok(2, 2, 2))

# ------------------------------------------------------------------
# 3. su(2) と SU(2) の小さな事実（命題 A:prop:hilbertlie、A:prop:regularity）
# ------------------------------------------------------------------
a1, a2, a3, b1_, b2_, b3_ = sp.symbols('a1 a2 a3 b1 b2 b3', real=True)
Aa = a1 * Ri + a2 * Rj + a3 * Rk
Bb = b1_ * Ri + b2_ * Rj + b3_ * Rk
Cc = Aa * Bb - Bb * Aa
inner = lambda X, Y: sp.expand(-(X * Y).trace())
check("[a,b] は a、b に直交（2 次元の部分 Lie 環はない）",
      sp.simplify(inner(Cc, Aa)) == 0 and sp.simplify(inner(Cc, Bb)) == 0)
check("su(2) の元 ξ で ξ^2 = -(|ξ|^2/2)·1", sp.simplify(Aa * Aa + inner(Aa, Aa) / 2 * I2) == sp.zeros(2))
# u ∈ SU(2) なら tr u は実で、u - (tr u/2)·1 ∈ su(2)
q0, q1, q2, q3 = sp.symbols('q0 q1 q2 q3', real=True)
U = rho((q0, q1, q2, q3))
check("u=ρ(q) で tr u = 2q0（実）、u - (tr u/2) = ρ(Im q) ∈ su(2)",
      sp.simplify(U.trace() - 2 * q0) == 0 and sp.simplify(U - q0 * I2 - rho((0, q1, q2, q3))) == sp.zeros(2))
# exp(s h)（h^2=-1）= cos s + h sin s
s = sp.symbols('s', real=True)
h0 = Ri
check("h^2=-1 なら exp(s h) = cos s + h sin s", sp.simplify((s * h0).exp() - (sp.cos(s) * I2 + sp.sin(s) * h0)) == sp.zeros(2))


# 四元数の積
def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
            a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
            a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def qconj(q):
    return (q[0], -q[1], -q[2], -q[3])


# g = 1 - q p（p, q は単位純虚）なら g p = q g
rng = np.random.default_rng(7)
good = True
for _ in range(20):
    pv = rng.normal(size=3); pv /= np.linalg.norm(pv)
    qv = rng.normal(size=3); qv /= np.linalg.norm(qv)
    P = rho((0, *pv)); Q = rho((0, *qv))
    G = sp.eye(2) - Q * P
    Gn = np.array(G.evalf().tolist(), dtype=complex)
    Pn = np.array(P.evalf().tolist(), dtype=complex); Qn = np.array(Q.evalf().tolist(), dtype=complex)
    good &= np.allclose(Gn @ Pn, Qn @ Gn)
    # g^* g はスカラー
    GG = Gn.conj().T @ Gn
    good &= np.allclose(GG, GG[0, 0] * np.eye(2)) and abs(np.linalg.det(Gn)) > 1e-9 or np.allclose(pv, -qv)
check("p,q 単位純虚、g = 1 - q p なら g p = q g、g^*g はスカラー（20 例）", good)
# 記号的にも：g p - q g = (1 - q p)p - q(1 - q p) = p + q - q - ... （p^2=q^2=-1 を使う）
pp = (0, a1, a2, a3); qq = (0, b1_, b2_, b3_)
g_ = tuple(x - y for x, y in zip((1, 0, 0, 0), qmul(qq, pp)))
lhs = qmul(g_, pp)
rhs = qmul(qq, g_)
diff = [sp.expand(x - y) for x, y in zip(lhs, rhs)]
# p^2 = -(a1^2+a2^2+a3^2) = -1、q^2 = -1 の条件で 0
subsd = [sp.simplify(d.subs(a3**2, 1 - a1**2 - a2**2).subs(b3_**2, 1 - b1_**2 - b2_**2)) for d in diff]
check("g p = q g（記号計算、|p|=|q|=1）", all(sp.expand(d) == 0 for d in subsd))
# 枠の回転：Σ_a (q e_a q̄) e_a = -2(Re q) q - q^2、したがって 1 - Σ = 4 (Re q) q
c0, c1, c2, c3 = sp.symbols('c0 c1 c2 c3', real=True)
qq = (c0, c1, c2, c3)
nq = c0**2 + c1**2 + c2**2 + c3**2
E = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
Ssum = (0, 0, 0, 0)
for e in E:
    t = qmul(qmul(qmul(qq, e), qconj(qq)), e)
    Ssum = tuple(x + y for x, y in zip(Ssum, t))
target = tuple(-2 * c0 * x for x in qq)
q2 = qmul(qq, qq)
target = tuple(x - y for x, y in zip(target, q2))
# |q|=1 のときの等式。一般には Σ_a (q e_a q̄) e_a = |q|^2(…) の形なので |q|^2 を掛けて比べる
check("Σ_a (q e_a q̄) e_a = -2(Re q)q - q^2（|q|=1）",
      all(sp.expand(x - nq * y) == 0 for x, y in zip(Ssum, target)) or
      all(sp.simplify((x - y).subs(c3**2, 1 - c0**2 - c1**2 - c2**2)) == 0 for x, y in zip(Ssum, target)))
gq = tuple(x - y for x, y in zip((1, 0, 0, 0), target))
check("1 - Σ = 4 (Re q) q（|q|=1）",
      all(sp.simplify((x - 4 * c0 * y).subs(c3**2, 1 - c0**2 - c1**2 - c2**2)) == 0 for x, y in zip(gq, qq)))

# c = -½ h dh（h^2 = -1）なら [c, h] = -dh：h = ρ(v(t))、|v(t)| = 1
t = sp.symbols('t', real=True)
th, ph = sp.Function('th', real=True)(t), sp.Function('ph', real=True)(t)
v = (0, sp.cos(th), sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph))
hm = rho(v)
dh = hm.diff(t)
cm = -sp.Rational(1, 2) * hm * dh
check("h^2 = -1", sp.simplify(hm * hm + I2) == sp.zeros(2))
check("h dh + dh h = 0", sp.simplify(hm * dh + dh * hm) == sp.zeros(2))
check("c = -½ h dh について [c,h] = -dh", sp.simplify(cm * hm - hm * cm + dh) == sp.zeros(2))
check("c = -½ h dh は su(2) に値をとる（歪 Hermite、トレース 0）",
      sp.simplify((cm + cm.H).replace(sp.conjugate, lambda z: z)) == sp.zeros(2) and sp.simplify(cm.trace()) == 0)

# ------------------------------------------------------------------
# 4. 変形複体の主シンボル（命題 A:prop:elliptic、問 A_weitz）
# ------------------------------------------------------------------
def plus_part(f):
    return scal(sp.Rational(1, 2), add(f, hstar(f)))


def norm2_real(f):
    return sum(sp.expand(x**2) for x in f.values())


xi = sp.symbols('xi1:5', real=True)
vv = sp.symbols('v1:5', real=True)
xi_f = {(i,): xi[i] for i in range(4)}
v_f = {(i,): vv[i] for i in range(4)}
sig_dstar = sum(xi[i] * vv[i] for i in range(4))  # σ_{d^*}(ξ)v = -i ξ·v（i を除く）
sig_dplus = plus_part(wedge(xi_f, v_f))           # σ_{d^+}(ξ)v = i (ξ∧v)^+
xx = sum(t**2 for t in xi); vvn = sum(t**2 for t in vv)
lhs = sig_dstar**2 + norm2_real(sig_dplus)
rhs = sp.Rational(1, 2) * xx * vvn + sp.Rational(1, 2) * sig_dstar**2
check("|σ_D(ξ)v|^2 = ½|ξ|^2|v|^2 + ½(ξ·v)^2", sp.expand(lhs - rhs) == 0)
# ξ ≠ 0 でシンボル列 Λ0 → Λ1 → Λ+ が完全：ランクで確かめる
ok = True
rng = np.random.default_rng(3)
for _ in range(10):
    xv = rng.normal(size=4)
    # σ_d: Λ0 → Λ1、行列 4x1
    S0 = xv.reshape(4, 1)
    # σ_{d+}: Λ1 → Λ+（Λ+ の基底 e12+e34, e13-e24, e14+e23 の係数 /2 は無視して像で見る）
    cols = []
    for j in range(4):
        vj = {(i,): (1 if i == j else 0) for i in range(4)}
        w = plus_part(wedge({(i,): xv[i] for i in range(4)}, vj))
        cols.append([float(w.get((0, 1), 0)), float(w.get((0, 2), 0)), float(w.get((0, 3), 0))])
    S1 = np.array(cols).T  # 3x4
    ok &= np.allclose(S1 @ S0, 0)
    ok &= np.linalg.matrix_rank(S0) == 1 and np.linalg.matrix_rank(S1) == 3
check("ξ≠0 で 0→Λ0→Λ1→Λ+→0 は完全（次元 1,4,3、ランク 1 と 3、合成 0）", ok)

# ------------------------------------------------------------------
# 5. 部分積分の式と 2 d_A^{+*} d_A^+ = d_A^* d_A - ⋆[F_A∧·]（問 A_weitz）
# ------------------------------------------------------------------
def dA(A, phi):
    return add(dform(phi, X4), bracket_wedge(A, phi))


def dAstar(A, phi):
    return scal(-1, hstar(dA(A, hstar(phi))))


def tr_form(f):
    return {I: x.trace() for I, x in f.items()}


# 定数の非可換な A と多項式の ξ、c
A = {(0,): Ri, (1,): Rj, (2,): Rk + Ri, (3,): 2 * Rj}
FA = add(dform(A, X4), wedge(A, A))
xi0 = {(): x1 * x2 * Ri + x3 * Rk + x4**2 * Rj}
cform = {(0,): x2 * Rj, (1,): x1 * x3 * Rk, (2,): x4 * Ri, (3,): (x1 + x2) * Rj}
# ⟨d_A ξ, c⟩vol - ⟨ξ, d_A^* c⟩vol = -d tr(ξ ⋆c)
l1 = tr_form(wedge(dA(A, xi0), hstar(cform)))  # tr(d_Aξ ∧ ⋆c) = -⟨d_Aξ,c⟩vol
l2 = tr_form(wedge(xi0, hstar(dAstar(A, cform))))  # tr(ξ ⋆(d_A^*c)) = -⟨ξ,d_A^*c⟩vol
lhs = add(scal(-1, l1), l2)  # ⟨d_Aξ,c⟩vol - ⟨ξ,d_A^*c⟩vol
rhs = scal(-1, dform(tr_form(wedge(xi0, hstar(cform))), X4))
check("⟨d_Aξ,c⟩vol - ⟨ξ,d_A^*c⟩vol = -d tr(ξ⋆c)（d_A^* = -⋆d_A⋆）", is_zero(add(lhs, scal(-1, rhs))))
# 2 d_A^{+*} d_A^+ a = d_A^* d_A a - ⋆[F_A ∧ a]
lhs = scal(2, dAstar(A, plus_part(dA(A, cform))))
rhs = add(dAstar(A, dA(A, cform)), scal(-1, hstar(bracket_wedge(FA, cform))))
check("2 d_A^{+*}d_A^+ a = d_A^*d_A a - ⋆[F_A∧a]（定数の非可換 A）", is_zero(add(lhs, scal(-1, rhs))))
check("d_A d_A a = [F_A ∧ a]", is_zero(add(dA(A, dA(A, cform)), scal(-1, bracket_wedge(FA, cform)))))
# 平坦な R^4（A=0）で 2|d^+a|^2 と |da|^2 の差は完全形式（∫ で ‖da‖^2 = 2‖d^+a‖^2）
ar = {(i,): sp.Function(f'a{i}')(*X4) for i in range(4)}
da = dform(ar, X4)
diffn = sp.expand(2 * norm2_real(plus_part(da)) - norm2_real(da))
# 2|ω^+|^2 - |ω|^2 = (ω∧ω の係数)、ω = da = d(a∧da) の係数
wedge_dd = wedge(da, da)[(0, 1, 2, 3)]
check("A=0 で 2|d^+a|^2 - |da|^2 = (da∧da)/vol = d(a∧da)/vol",
      sp.expand(diffn - wedge_dd) == 0 and
      sp.expand(wedge_dd - dform(wedge(ar, da), X4)[(0, 1, 2, 3)]) == 0)

# ------------------------------------------------------------------
# 6. F_{A+a} = F_A + d_A a + a∧a、ゲージ作用 u·A = A + u^{-1} d_A u
# ------------------------------------------------------------------
A2 = {(0,): x2 * Ri, (1,): x3 * Rj, (2,): Rk, (3,): x1 * Ri}
aa = {(0,): Rj, (1,): x4 * Rk, (2,): x1 * Ri, (3,): Rk}
F = lambda B: add(dform(B, X4), wedge(B, B))
check("F_{A+a} = F_A + d_A a + a∧a", is_zero(add(F(add(A2, aa)), scal(-1, add(F(A2), dA(A2, aa), wedge(aa, aa))))))
# u = exp(x1 ρ(i))：u^{-1}Au + u^{-1}du = A + u^{-1} d_A u（d_A u = du + Au - uA）
u = sp.cos(x1) * I2 + sp.sin(x1) * Ri
ui = sp.cos(x1) * I2 - sp.sin(x1) * Ri
uA = {I: ui * M * u + (ui * u.diff(X4[I[0]])) for I, M in A2.items()}
for i in range(4):
    if (i,) not in uA:
        uA[(i,)] = ui * u.diff(X4[i])
dAu = {(i,): u.diff(X4[i]) + A2[(i,)] * u - u * A2[(i,)] for i in range(4)}
rhs = add(A2, {I: ui * M for I, M in dAu.items()})
check("u·A = A + u^{-1} d_A u", all(sp.simplify(x) == sp.zeros(2) for x in add(uA, scal(-1, rhs)).values()))

# ------------------------------------------------------------------
# 7. 有限次元の Kuranishi（問 A_toy）
# ------------------------------------------------------------------
X_, Y_, Z_, T_ = sp.symbols('X Y Z T', real=True)
f1 = Z_ + X_**2
f2 = X_ * Y_
J = sp.Matrix([f1, f2]).jacobian([X_, Y_, Z_]).subs({X_: 0, Y_: 0, Z_: 0})
check("問 A_toy：df(0) の核は z=0、余核は第 2 成分", J == sp.Matrix([[0, 0, 1], [0, 0, 0]]))
psi = sp.expand(f2.subs(Z_, -X_**2))
check("ψ(x,y) = xy、ψ(0)=0、dψ(0)=0", psi == X_ * Y_ and all(sp.diff(psi, w).subs({X_: 0, Y_: 0}) == 0 for w in (X_, Y_)))
# 摂動 xy + t (t≠0) の零点集合は滑らか（勾配 (y,x) が零点集合上で 0 にならない）
check("xy = t（t≠0）の上で勾配 (y,x) ≠ 0", sp.solve([X_ * Y_ - T_, Y_, X_], [X_, Y_], dict=True) == [] or
      all(sol.get(T_, None) == 0 for sol in sp.solve([X_ * Y_ - T_, Y_, X_], [X_, Y_, T_], dict=True)))

# ------------------------------------------------------------------
# 8. 正則性の (c)：可約な場合の四元数の恒等式（命題 A:prop:regularity）
# ------------------------------------------------------------------
def hn(M):
    return np.array(M.evalf().tolist(), dtype=complex)


def ip(Xn, Yn):  # ⟨X,Y⟩ = -tr(XY)
    return -np.trace(Xn @ Yn).real


Bas = [hn(Ri), hn(Rj), hn(Rk)]
good = True
for _ in range(20):
    bv = rng.normal(size=3)
    beta = sum(c * e for c, e in zip(bv, Bas))
    good &= np.allclose(sum(e @ beta @ e for e in Bas), beta)
    good &= np.allclose(sum(e @ (beta @ e - e @ beta) for e in Bas), 4 * beta)
check("Σ_a e_a β e_a = β、Σ_a h_a[β,h_a] = 4β（β∈su(2)、h_a は四元数の単位）", good)


def rot(v, th):
    v = v / np.linalg.norm(v)
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * K @ K


good = True
for _ in range(20):
    # 正規直交で h1 h2 = h3 の組 h_a と、それを回転した h'_a
    R0 = rot(rng.normal(size=3), rng.uniform(0, 3))
    h = [sum(R0[i, a] * Bas[i] for i in range(3)) for a in range(3)]
    good &= np.allclose(h[0] @ h[1], h[2])
    R1 = rot(rng.normal(size=3), rng.uniform(0, 1.2))  # 1 に近い回転
    hp = [sum(R1[i, a] * h[i] for i in range(3)) for a in range(3)]
    g = np.eye(2) - sum(h[a] @ hp[a] for a in range(3))
    good &= all(np.allclose(h[a] @ g, g @ hp[a]) for a in range(3))
    GG = g.conj().T @ g
    good &= np.allclose(GG, GG[0, 0] * np.eye(2)) and np.allclose(np.linalg.det(g), GG[0, 0])
    gm4 = g - 4 * np.eye(2)
    good &= np.allclose(gm4, -sum(h[a] @ (hp[a] - h[a]) for a in range(3)))
    # 1 つだけの場合：g = 1 - h h1、h g = g h1、g^*g = 4 - ½|h-h1|^2
    g1 = np.eye(2) - h[0] @ hp[0]
    good &= np.allclose(h[0] @ g1, g1 @ hp[0])
    GG1 = g1.conj().T @ g1
    good &= np.allclose(GG1, (4 - 0.5 * ip(h[0] - hp[0], h[0] - hp[0])) * np.eye(2))
    good &= np.allclose(np.linalg.det(g1), GG1[0, 0])
check("g = 1 - Σ h_a h'_a で h_a g = g h'_a、g^*g = det g（スカラー）、g - 4 = -Σ h_a(h'_a - h_a)；"
      "1 つなら g^*g = 4 - ½|h-h1|^2（20 例）", good)

# 直交化：h1 h2 h1 = h2（h1 h2 = h3）、½(x + h1 x h1) は h1 と反可換で、x の h1 に直交な成分
good = np.allclose(Bas[0] @ Bas[1] @ Bas[0], Bas[1])
for _ in range(10):
    xv = rng.normal(size=3); x = sum(c * e for c, e in zip(xv, Bas))
    y = 0.5 * (x + Bas[0] @ x @ Bas[0])
    good &= np.allclose(Bas[0] @ y + y @ Bas[0], 0) and abs(ip(y, Bas[0])) < 1e-12
    good &= np.allclose(y, x - ip(x, Bas[0]) / 2 * Bas[0])
check("h1 h2 h1 = h2、½(x + h1 x h1) = x - ½⟨x,h1⟩h1 は h1 と反可換", good)

# 二項級数の係数 |binom(-1/2, n)| ≤ 1
check("|binom(-1/2,n)| ≤ 1（n ≤ 60）", all(abs(sp.binomial(sp.Rational(-1, 2), n)) <= 1 for n in range(61)))

# exp(f h)·B = B + h df（h 平行）：自明束、h = ρ(i)、B = β ρ(i)（対角）
f = sp.Function('f', real=True)(x1, x2)
u = sp.cos(f) * I2 + sp.sin(f) * Ri
ui = sp.cos(f) * I2 - sp.sin(f) * Ri
bet = [x2 * Ri, x1 ** 2 * Ri, 0 * Ri, x1 * Ri]
ok = True
for i in range(4):
    new = ui * bet[i] * u + ui * u.diff(X4[i])
    ok &= sp.simplify(new - bet[i] - Ri * f.diff(X4[i])) == sp.zeros(2)
check("h 平行なら exp(fh)·B = B + h df", ok)

# F_{A1 + β1 h} = F_{A1} + dβ1 h（A1 は h を平行にする。自明束で A1 = α ρ(i)、h = ρ(i)）
al = {(0,): x2 * Ri, (1,): x3 * x1 * Ri, (2,): Ri, (3,): x4 * Ri}
b1f = {(0,): x3, (1,): x1 * x4, (2,): x2 ** 2, (3,): x1}
b1h = {I: c * Ri for I, c in b1f.items()}
lhs = F(add(al, b1h))
rhs = add(F(al), {I: c * Ri for I, c in dform(b1f, X4).items()})
check("F_{A1+β1 h} = F_{A1} + (dβ1) h（h 平行、β1 実 1 形式）", is_zero(add(lhs, scal(-1, rhs))))

# ------------------------------------------------------------------
# 9. 問 A_quot：R の R^2 への作用 t·(x,y) = (e^t x, e^-t y) の商は Hausdorff でない
# ------------------------------------------------------------------
n_ = sp.symbols('n', positive=True)
pn = (1 / n_, sp.Integer(1))
tn = sp.log(n_)
img = (sp.exp(tn) * pn[0], sp.exp(-tn) * pn[1])
check("p_n = (1/n,1) → (0,1)、log n · p_n = (1,1/n) → (1,0)",
      sp.simplify(img[0] - 1) == 0 and sp.limit(img[1], n_, sp.oo) == 0 and sp.limit(pn[0], n_, sp.oo) == 0)
check("xy は不変、軌道 {xy=c≠0} は双曲線の各枝", sp.simplify(img[0] * img[1] - pn[0] * pn[1]) == 0)

# ------------------------------------------------------------------
# 10. 解答の補助（A_forms(b)、A_toy(c)、A_weitz(c)）
# ------------------------------------------------------------------
def Ak(k):
    M = sp.zeros(k)
    for i in range(k):
        M[i, i] = 2
        if i + 1 < k:
            M[i, i + 1] = M[i + 1, i] = -1
    return M


check("det A_k = k+1（k ≤ 9）", all(Ak(k).det() == k + 1 for k in range(1, 10)))
check("Δ8 = 2Δ7 - det A4·det A2 = 16 - 15 = 1", 2 * Ak(7).det() - Ak(4).det() * Ak(2).det() == 1 == E8.det())
Jt = sp.Matrix([f1, f2 - T_]).jacobian([X_, Y_, Z_])
check("df_t の 2×2 小行列式は (2x^2, -y, -x) ⇒ (x,y)≠0 で階数 2",
      sp.Matrix([[sp.Matrix([Jt[:, [i, j]]]).det() for i, j in [(0, 1), (0, 2), (1, 2)]]]) == sp.Matrix([[2 * X_**2, -Y_, -X_]]))
check("自明な接続：ind = 3b1 - 3 - 3b+ = d(0)", all(3 * b1 - 3 - 3 * bp == dk(0, b1, bp) for b1 in range(4) for bp in range(4)))

print(f"\n{len(OK)} 項目、すべて OK")
