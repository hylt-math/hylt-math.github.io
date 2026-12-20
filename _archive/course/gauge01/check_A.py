# -*- coding: utf-8 -*-
"""ゲージ理論 第1巻 担当 A（§1〜§2・問題）の検算。

実行：python3 -I check_A.py   （すべて OK なら最後に「すべて OK」と出る）

規約（基礎1 と同じ）：A' = g^{-1} A g + g^{-1} dg、F = dA + A∧A、
c_2 = (1/8π^2) tr(F∧F)（SU(2)）、⟨a,b⟩ = -tr(ab)、
四元数 x = x1 + x2 i + x3 j + x4 k、向き dx1∧dx2∧dx3∧dx4、
S^3 = ∂B^4 は外向き法線を先頭にする向き。
"""
import itertools
import sympy as sp
import numpy as np

OK = []


def check(name, cond):
    if not cond:
        raise AssertionError("NG: " + name)
    OK.append(name)
    print("OK  ", name)


# ------------------------------------------------------------------
# 0. 行列値微分形式の小さな実装
#    形式は {(i1<...<ik): 係数} の dict。係数は sympy の Matrix またはスカラー。
# ------------------------------------------------------------------
def perm_sign(seq):
    seq = list(seq)
    s = 1
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                s = -s
    return s


def wedge(a, b):
    out = {}
    for I, x in a.items():
        for J, y in b.items():
            if set(I) & set(J):
                continue
            K = I + J
            s = perm_sign(K)
            Ks = tuple(sorted(K))
            v = s * (x * y)
            out[Ks] = out[Ks] + v if Ks in out else v
    return out


def add(*fs):
    out = {}
    for f in fs:
        for I, x in f.items():
            out[I] = out[I] + x if I in out else x
    return out


def scal(c, f):
    return {I: c * x for I, x in f.items()}


def dform(f, X):
    out = {}
    for I, x in f.items():
        for i, xi in enumerate(X):
            if i in I:
                continue
            K = (i,) + I
            s = perm_sign(K)
            Ks = tuple(sorted(K))
            v = s * sp.diff(x, xi) if not isinstance(x, sp.MatrixBase) else s * x.diff(xi)
            out[Ks] = out[Ks] + v if Ks in out else v
    return out


def trf(f):
    return {I: (x.trace() if isinstance(x, sp.MatrixBase) else x) for I, x in f.items()}


def mapc(fun, f):
    return {I: fun(x) for I, x in f.items()}


def is_zero_form(f):
    for I, x in f.items():
        if isinstance(x, sp.MatrixBase):
            if not all(sp.simplify(e) == 0 for e in x):
                return False
        else:
            if sp.simplify(x) != 0:
                return False
    return True


def mat_left(M, f):
    return {I: M * x for I, x in f.items()}


def mat_right(f, M):
    return {I: x * M for I, x in f.items()}


# ------------------------------------------------------------------
# 1. 四元数と SU(2)
# ------------------------------------------------------------------
I2 = sp.eye(2)
Ri = sp.Matrix([[sp.I, 0], [0, -sp.I]])
Rj = sp.Matrix([[0, -1], [1, 0]])
Rk = sp.Matrix([[0, -sp.I], [-sp.I, 0]])
BAS = [I2, Ri, Rj, Rk]


def rho(q):
    return q[0] * I2 + q[1] * Ri + q[2] * Rj + q[3] * Rk


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
            a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
            a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def qconj(q):
    return (q[0], -q[1], -q[2], -q[3])


check("rho(i)rho(j)=rho(k)", Ri * Rj == Rk)
check("rho(j)rho(k)=rho(i)", Rj * Rk == Ri)
check("rho(k)rho(i)=rho(j)", Rk * Ri == Rj)
check("rho(i)^2=rho(j)^2=rho(k)^2=-1", Ri * Ri == -I2 and Rj * Rj == -I2 and Rk * Rk == -I2)
a, b, c, d, e, f, g, h = sp.symbols('a b c d e f g h', real=True)
p, q = (a, b, c, d), (e, f, g, h)
check("rho は積を保つ", sp.simplify(rho(p) * rho(q) - rho(qmul(p, q))) == sp.zeros(2))
check("tr rho(q) = 2 Re q", sp.simplify(rho(p).trace() - 2 * a) == 0)
check("det rho(q) = |q|^2", sp.simplify(rho(p).det() - (a**2 + b**2 + c**2 + d**2)) == 0)
check("rho(q)^* = rho(qbar)", sp.simplify(rho(p).H - rho(qconj(p))) == sp.zeros(2))
# rho(q) = [[a+ib, -c-id],[c-id, a-ib]] = [[α, -β̄],[β, ᾱ]]（基礎1 例 3.26 の形）
M = rho(p)
check("基礎1 例 3.26 の形 [[α,-β̄],[β,ᾱ]]",
      sp.simplify(M[0, 1] + sp.conjugate(M[1, 0])) == 0 and sp.simplify(M[1, 1] - sp.conjugate(M[0, 0])) == 0)
# Im H 上の内積
pa, qa = (0, b, c, d), (0, f, g, h)
lhs = -(rho(pa) * rho(qa)).trace()
rhs = 2 * qmul(pa, qconj(qa))[0]
check("<a,b> = -tr(ab) = 2Re(a b̄) on Im H", sp.simplify(lhs - rhs) == 0)
check("|i|^2 = 2", -(Ri * Ri).trace() == 2)
# ad の跡形式：su(2) で tr_ad(ad X ad Y) = 4 tr(XY)
def ad_matrix(X):
    basis = [Ri, Rj, Rk]
    cols = []
    for B in basis:
        C = X * B - B * X
        # C を basis で展開（tr(Ri^2)=-2 で正規直交の定数倍）
        coeffs = [sp.simplify(-(C * Bb).trace() / 2) for Bb in basis]
        cols.append(coeffs)
    return sp.Matrix(cols).T
X = b * Ri + c * Rj + d * Rk
Y = f * Ri + g * Rj + h * Rk
check("tr_ad(ad X ad Y) = 4 tr(XY)（su(2)）",
      sp.simplify((ad_matrix(X) * ad_matrix(Y)).trace() - 4 * (X * Y).trace()) == 0)

# 注意 2.18(1)：ρ̄(q) = ρ(j q j^{-1})（j による共役は向きを保つ）
jq = (0, 0, 1, 0)
check("conj(ρ(q)) = ρ(j q j^{-1})",
      sp.simplify(rho(p).conjugate() - rho(qmul(qmul(jq, p), qconj(jq)))) == sp.zeros(2))
# 中心化群：単位四元数 q≠±1 と可換な p は R+Rv
v1, v2, v3, p0, p1, p2, p3 = sp.symbols('v1 v2 v3 p0 p1 p2 p3', real=True)
vq = (0, v1, v2, v3)
pq = (p0, p1, p2, p3)
comm = [sp.expand(x - y) for x, y in zip(qmul(pq, vq), qmul(vq, pq))]
# [p,v] = 2 (Im p × v)：成分が外積の 2 倍
cross = [2 * (p2 * v3 - p3 * v2), 2 * (p3 * v1 - p1 * v3), 2 * (p1 * v2 - p2 * v1)]
check("[p,v] = 2 Im p × v（Im 部分）", comm[0] == 0 and all(sp.expand(comm[i + 1] - cross[i]) == 0 for i in range(3)))

# ------------------------------------------------------------------
# 2. Chern–Simons 形式：dCS = tr F^2、ゲージ変換の公式
# ------------------------------------------------------------------
x1, x2, x3, x4 = sp.symbols('x1 x2 x3 x4', real=True)
X4 = [x1, x2, x3, x4]
X3 = [x1, x2, x3]


def random_matrix_1form(X, seed):
    rng = np.random.default_rng(seed)
    out = {}
    for i in range(len(X)):
        entries = []
        for _ in range(4):
            cs = rng.integers(-3, 4, size=len(X) + 1)
            entries.append(sum(int(cs[k]) * X[k] for k in range(len(X))) + int(cs[-1])
                           + int(rng.integers(-2, 3)) * X[i] * X[(i + 1) % len(X)])
        out[(i,)] = sp.Matrix(2, 2, entries)
    return out


A4 = random_matrix_1form(X4, 1)
F4 = add(dform(A4, X4), wedge(A4, A4))
CS4 = trf(add(wedge(A4, dform(A4, X4)), scal(sp.Rational(2, 3), wedge(wedge(A4, A4), A4))))
check("d CS(A) = tr(F∧F)（gl(2) 値の一般の A、R^4）",
      is_zero_form(add(dform(CS4, X4), scal(-1, trf(wedge(F4, F4))))))
# Bianchi
check("Bianchi dF + A∧F - F∧A = 0", is_zero_form(add(dform(F4, X4), wedge(A4, F4), scal(-1, wedge(F4, A4)))))

# 変換則 CS(g·A) - CS(A) = -(1/3) tr(θ^3) + d tr(A ∧ dg g^{-1})（R^3）
A3 = random_matrix_1form(X3, 7)
gm = sp.Matrix([[1 + x1**2, x2 + x3], [x1 * x3 - 1, 2 + x2**2 + x3]])
gi = gm.inv()
dg = {(i,): gm.diff(X3[i]) for i in range(3)}
theta = mat_left(gi, dg)                      # g^{-1} dg
eta = mat_right(dg, gi)                       # dg g^{-1}
A3g = add(mapc(lambda m: gi * m * gm, A3), theta)


def CS(A, X):
    return trf(add(wedge(A, dform(A, X)), scal(sp.Rational(2, 3), wedge(wedge(A, A), A))))


lhs = add(CS(A3g, X3), scal(-1, CS(A3, X3)))
rhs = add(scal(sp.Rational(-1, 3), trf(wedge(wedge(theta, theta), theta))), dform(trf(wedge(A3, eta)), X3))
check("CS(g·A) - CS(A) = -(1/3)tr θ^3 + d tr(A∧dg g^{-1})", is_zero_form(add(lhs, scal(-1, rhs))))
check("CS(g^{-1}dg) = -(1/3) tr θ^3",
      is_zero_form(add(CS(theta, X3), scal(sp.Rational(1, 3), trf(wedge(wedge(theta, theta), theta))))))
check("dθ = -θ∧θ", is_zero_form(add(dform(theta, X3), wedge(theta, theta))))
check("d(dg g^{-1}) = η∧η", is_zero_form(add(dform(eta, X3), scal(-1, wedge(eta, eta)))))

# Polyakov–Wiegmann：tr((gh)^{-1}d(gh))^3 = tr θ_g^3 + tr θ_h^3 - 3 d tr(θ_g ∧ dh h^{-1})
hm = sp.Matrix([[2 + x2, x1 * x2], [x3, 1 + x1 + x3**2]])
hi = hm.inv()
dh = {(i,): hm.diff(X3[i]) for i in range(3)}
th_h = mat_left(hi, dh)
eta_h = mat_right(dh, hi)
gh = gm * hm
dgh = {(i,): gh.diff(X3[i]) for i in range(3)}
th_gh = mat_left(gh.inv(), dgh)


def tr3(t):
    return trf(wedge(wedge(t, t), t))


check("tr θ_{gh}^3 = tr θ_g^3 + tr θ_h^3 - 3 d tr(θ_g∧dh h^{-1})",
      is_zero_form(add(tr3(th_gh), scal(-1, tr3(theta)), scal(-1, tr3(th_h)),
                       scal(3, dform(trf(wedge(theta, eta_h)), X3)))))
# 逆元：θ_{g^{-1}} = -g θ_g g^{-1}、tr θ_{g^{-1}}^3 = -tr θ_g^3
dgi = {(i,): gi.diff(X3[i]) for i in range(3)}
th_gi = mat_left(gm, dgi)
check("tr θ_{g^{-1}}^3 = -tr θ_g^3", is_zero_form(add(tr3(th_gi), tr3(theta))))

# 無限小のゲージ作用：d/dt exp(tξ)·A |_{t=0} = dξ + [A, ξ]
t = sp.symbols('t', real=True)
xi = sp.Matrix([[x1, x2 * x3], [x3 - x1, -x1]])
u = sp.eye(2) + t * xi + t**2 * xi * xi / 2     # 2 次まで（1 次の項だけ見る）
ui = sp.eye(2) - t * xi + t**2 * xi * xi / 2
du = {(i,): u.diff(X3[i]) for i in range(3)}
uA = add(mapc(lambda m: ui * m * u, A3), mat_left(ui, du))
deriv = mapc(lambda m: m.diff(t).subs(t, 0), uA)
dA_xi = add({(i,): xi.diff(X3[i]) for i in range(3)}, mapc(lambda m: m * xi - xi * m, A3))
check("d/dt exp(tξ)·A = d_A ξ = dξ + [A,ξ]", is_zero_form(add(deriv, scal(-1, dA_xi))))

# ------------------------------------------------------------------
# 3. 写像度の公式：tr θ^3 = -12 vol（単位元で）、∫_{S^3} tr θ^3 = -24π^2（g = id）
# ------------------------------------------------------------------
# 単位元 1 での θ = i e^1 + j e^2 + k e^3（e^a は T_1 S^3 = Im H の双対基底）
th1 = {(0,): Ri, (1,): Rj, (2,): Rk}
val = trf(wedge(wedge(th1, th1), th1))
check("単位元で tr θ^3 = -12 e^{123}", sp.simplify(val[(0, 1, 2)] + 12) == 0)

# 超球座標で g = id の ∫_{S^3} tr θ^3 を直接計算
chi, th, ph = sp.symbols('chi theta phi', real=True)
Y = [chi, th, ph]
xs = [sp.cos(chi), sp.sin(chi) * sp.cos(th), sp.sin(chi) * sp.sin(th) * sp.cos(ph),
      sp.sin(chi) * sp.sin(th) * sp.sin(ph)]
J = sp.Matrix([[xx for xx in xs]] + [[sp.diff(xx, y) for xx in xs] for y in Y])
detJ = sp.simplify(J.det())
check("(x, ∂χ x, ∂θ x, ∂φ x) の行列式 = sin^2χ sinθ > 0（座標の順が ∂B^4 の向き）",
      sp.simplify(detJ - sp.sin(chi)**2 * sp.sin(th)) == 0)
G = rho(xs)
Gi = rho(qconj(xs))
dG = {(i,): G.diff(Y[i]) for i in range(3)}
thG = mat_left(Gi, dG)
dens = sp.simplify(trf(wedge(wedge(thG, thG), thG))[(0, 1, 2)])
check("tr θ^3 = -12 sin^2χ sinθ dχdθdφ", sp.simplify(dens + 12 * sp.sin(chi)**2 * sp.sin(th)) == 0)
vol = sp.integrate(sp.sin(chi)**2 * sp.sin(th), (chi, 0, sp.pi), (th, 0, sp.pi), (ph, 0, 2 * sp.pi))
check("vol(S^3) = 2π^2", sp.simplify(vol - 2 * sp.pi**2) == 0)
r = sp.symbols('r', positive=True)
check("vol(B^4) = π^2/2（C^2 で π(1-r^2) を積分）",
      sp.simplify(sp.integrate(sp.pi * (1 - r**2) * 2 * sp.pi * r, (r, 0, 1)) - sp.pi**2 / 2) == 0)
check("Stokes：∫_{S^3} ι_x vol = 4 vol(B^4) = 2π^2", sp.simplify(4 * sp.pi**2 / 2 - 2 * sp.pi**2) == 0)
check("(1/24π^2)∫ tr θ^3 = -1 = -deg(id)", sp.simplify(-12 * vol / (24 * sp.pi**2) + 1) == 0)
# ι_x(dx1..dx4) を S^3 に制限したものが sin^2χ sinθ dχdθdφ と一致（= 体積形式）
check("ι_x vol_R4 |_{S^3} = sin^2χ sinθ dχ dθ dφ", sp.simplify(detJ - sp.sin(chi)**2 * sp.sin(th)) == 0)


# 数値：q ↦ q^k の写像度（積分公式）。中点則で ∫ を近似
def qpow_num(qv, k):
    out = np.array([1.0, 0, 0, 0])
    base = qv if k >= 0 else np.array([qv[0], -qv[1], -qv[2], -qv[3]])
    for _ in range(abs(k)):
        a1, b1, c1, d1 = out
        a2, b2, c2, d2 = base
        out = np.array([a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
                        a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
                        a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
                        a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2])
    return out


def qmul_np(p_, q_):
    a1, b1, c1, d1 = p_
    a2, b2, c2, d2 = q_
    return np.array([a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
                     a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
                     a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
                     a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2])


def degree_by_integral(gfun, N=40):
    """(−1/24π^2)∫ tr θ^3 を数値で。tr θ^3 = 2Re(θ^3)・θ = g^{-1}dg は四元数値。"""
    hh = 1e-6
    total = 0.0
    for ic in range(N):
        cc = (ic + 0.5) * np.pi / N
        for it in range(N):
            tt = (it + 0.5) * np.pi / N
            for ip in range(2 * N):
                pp = (ip + 0.5) * np.pi / N

                def pt(cv, tv, pv):
                    return np.array([np.cos(cv), np.sin(cv) * np.cos(tv), np.sin(cv) * np.sin(tv) * np.cos(pv),
                                     np.sin(cv) * np.sin(tv) * np.sin(pv)])
                g0 = gfun(pt(cc, tt, pp))
                gin = np.array([g0[0], -g0[1], -g0[2], -g0[3]]) / np.dot(g0, g0)
                ders = []
                for dv in [(hh, 0, 0), (0, hh, 0), (0, 0, hh)]:
                    gp = gfun(pt(cc + dv[0], tt + dv[1], pp + dv[2]))
                    gm_ = gfun(pt(cc - dv[0], tt - dv[1], pp - dv[2]))
                    ders.append(qmul_np(gin, (gp - gm_) / (2 * hh)))
                s = 0.0
                for perm in itertools.permutations(range(3)):
                    sg = perm_sign(perm)
                    prod = qmul_np(qmul_np(ders[perm[0]], ders[perm[1]]), ders[perm[2]])
                    s += sg * prod[0]
                total += 2 * s * (np.pi / N) ** 3
    return -total / (24 * np.pi**2)


for k in [1, 2, -1, 3]:
    dk = degree_by_integral(lambda x_, k=k: qpow_num(x_, k), N=16)
    check("q ↦ q^%d の写像度 ≈ %d（数値 %.4f）" % (k, k, dk), abs(dk - k) < 0.02)
dk = degree_by_integral(lambda x_: np.array([x_[0], -x_[1], -x_[2], -x_[3]]), N=16)
check("q ↦ q̄ の写像度 ≈ -1（数値 %.4f）" % dk, abs(dk + 1) < 0.02)
# 鏡映 (x1,x2,x3,x4) ↦ (x1,x2,x3,-x4)（向きを逆にする）
dk = degree_by_integral(lambda x_: np.array([x_[0], x_[1], x_[2], -x_[3]]), N=16)
check("鏡映の写像度 ≈ -1（数値 %.4f）" % dk, abs(dk + 1) < 0.02)
# 右からの積 q ↦ q·j（向きを保つ）は写像度 1
dk = degree_by_integral(lambda x_: qmul_np(x_, np.array([0, 0, 1.0, 0])), N=16)
check("q ↦ q j の写像度 ≈ 1（数値 %.4f）" % dk, abs(dk - 1) < 0.02)

# ------------------------------------------------------------------
# 4. 標準 instanton と無限遠のゲージ
# ------------------------------------------------------------------
xq = (x1, x2, x3, x4)
dxq = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]   # dx の各成分
R2 = x1**2 + x2**2 + x3**2 + x4**2
# A = Im( x̄ dx / (1+|x|^2) ) を rho で su(2) 値に
Ast = {}
for i in range(4):
    qv = qmul(qconj(xq), dxq[i])
    Ast[(i,)] = rho((0, qv[1], qv[2], qv[3])) / (1 + R2)
Fst = add(dform(Ast, X4), wedge(Ast, Ast))
# dx̄∧dx / (1+|x|^2)^2
Fexp = {}
for i in range(4):
    for j in range(i + 1, 4):
        qv = add_q = [u1 - u2 for u1, u2 in zip(qmul(qconj(dxq[i]), dxq[j]), qmul(qconj(dxq[j]), dxq[i]))]
        Fexp[(i, j)] = rho(qv) / (1 + R2)**2
check("標準 instanton：F = dx̄∧dx/(1+|x|^2)^2", is_zero_form(add(Fst, scal(-1, Fexp))))
# Hodge 星（基礎1 例 6.7）：*dx12=dx34, *dx13=-dx24, *dx14=dx23, *dx23=dx14, *dx24=-dx13, *dx34=dx12
STAR = {(0, 1): ((2, 3), 1), (0, 2): ((1, 3), -1), (0, 3): ((1, 2), 1),
        (1, 2): ((0, 3), 1), (1, 3): ((0, 2), -1), (2, 3): ((0, 1), 1)}


def star2(f):
    out = {}
    for I, x in f.items():
        J, s = STAR[I]
        out[J] = out[J] + s * x if J in out else s * x
    return out


# dx̄∧dx = 2i(dx12-dx34) + 2j(dx13+dx24) + 2k(dx14-dx23)（解答 A_quat (d)）
dd = {}
for i_ in range(4):
    for j_ in range(i_ + 1, 4):
        dd[(i_, j_)] = [u1 - u2 for u1, u2 in zip(qmul(qconj(dxq[i_]), dxq[j_]), qmul(qconj(dxq[j_]), dxq[i_]))]
check("dx̄∧dx の係数：(12)=2i,(34)=-2i,(13)=2j,(24)=2j,(14)=2k,(23)=-2k",
      dd[(0, 1)] == [0, 2, 0, 0] and dd[(2, 3)] == [0, -2, 0, 0] and dd[(0, 2)] == [0, 0, 2, 0]
      and dd[(1, 3)] == [0, 0, 2, 0] and dd[(0, 3)] == [0, 0, 0, 2] and dd[(1, 2)] == [0, 0, 0, -2])
check("F は反自己双対（*F = -F）", is_zero_form(add(star2(Fst), Fst)))
dens = sp.simplify(sum(-(Fst[I] * Fst[I]).trace() for I in Fst))
check("|F|^2 = 48/(1+|x|^2)^4", sp.simplify(dens - 48 / (1 + R2)**4) == 0)
trFF = sp.simplify(trf(wedge(Fst, Fst))[(0, 1, 2, 3)])
check("tr(F∧F) = |F|^2 vol（ASD なので）", sp.simplify(trFF - dens) == 0)
energy = sp.integrate(48 / (1 + r**2)**4 * 2 * sp.pi**2 * r**3, (r, 0, sp.oo))
check("∫|F|^2 = 8π^2", sp.simplify(energy - 8 * sp.pi**2) == 0)
check("c_2 = (1/8π^2)∫tr(F∧F) = 1", sp.simplify(energy / (8 * sp.pi**2) - 1) == 0)
# 無限遠：Im(x̄dx)/|x|^2 = u^{-1}du（u = x/|x|）
Rr = sp.sqrt(R2)
uq = [xx / Rr for xx in xq]
U = rho(uq)
Ui = rho(qconj(uq))
uthe = mat_left(Ui, {(i,): U.diff(X4[i]) for i in range(4)})
Aasym = {(i,): rho((0,) + tuple(qmul(qconj(xq), dxq[i])[1:])) / R2 for i in range(4)}
check("Im(x̄ dx)/|x|^2 = u^{-1}du（u = x/|x|）", is_zero_form(add(uthe, scal(-1, Aasym))))
# A - u^{-1}du = -Im(x̄ dx)/(|x|^2(1+|x|^2))
diff_ = add(Ast, scal(-1, uthe))
check("A - u^{-1}du = -Im(x̄dx)/(|x|^2(1+|x|^2))",
      is_zero_form(add(diff_, mapc(lambda m: m / (1 + R2), Aasym))))

# 符号の総合確認：c_2 = deg(g)（s_0 = s_∞ g、g = u）と、c_2 = -(1/24π^2)∫ tr θ^3
check("c_2 = -(1/24π^2)∫_{S^3} tr θ_u^3 = -(1/24π^2)(-24π^2) = 1",
      sp.simplify(-(-12 * vol) / (24 * sp.pi**2) - 1) == 0)

# ------------------------------------------------------------------
# 5. U(2)・SO(3) の特性形式（偶数次の形式は可換なので可換な記号で）
# ------------------------------------------------------------------
m11, m12, m21, m22 = sp.symbols('m11 m12 m21 m22')
Fm = sp.Matrix([[m11, m12], [m21, m22]])
c1 = sp.I / (2 * sp.pi) * Fm.trace()
c2 = (sp.I / (2 * sp.pi))**2 * Fm.det()
check("c_2 = (1/8π^2)(tr F^2 - (tr F)^2)",
      sp.simplify(c2 - ((Fm * Fm).trace() - Fm.trace()**2) / (8 * sp.pi**2)) == 0)
F0 = Fm - Fm.trace() / 2 * sp.eye(2)
check("(1/8π^2) tr F_0^2 = c_2 - c_1^2/4",
      sp.simplify((F0 * F0).trace() / (8 * sp.pi**2) - (c2 - c1**2 / 4)) == 0)
# 例 10.13：tr F = 0 なら c_2 = (1/8π^2)tr F^2
check("tr F = 0 なら c_2 = (1/8π^2) tr F^2",
      sp.simplify(c2.subs(m22, -m11) - (Fm * Fm).trace().subs(m22, -m11) / (8 * sp.pi**2)) == 0)
# End_0 E の Chern 根 x1-x2, x2-x1, 0 → c_2(End_0) = 4c_2 - c_1^2、p_1(ad) = c_1^2 - 4c_2
y1, y2 = sp.symbols('y1 y2')
c1e, c2e = y1 + y2, y1 * y2
roots = [y1 - y2, y2 - y1, 0]
c2_end0 = sum(roots[i] * roots[j] for i in range(3) for j in range(i + 1, 3))
check("c_2(End_0 E) = 4c_2 - c_1^2", sp.expand(c2_end0 - (4 * c2e - c1e**2)) == 0)
check("p_1(ad P) = -c_2(ad P⊗C) = c_1^2 - 4c_2（SU(2) で -4k）", sp.expand(-c2_end0 - (c1e**2 - 4 * c2e)) == 0)
# ad の Chern–Weil：c_2(ad⊗C) = (1/8π^2) tr_ad(F_ad^2) = (4/8π^2) tr F^2 = 4 c_2（su(2)）
# rank 3、tr Y = 0 で c_2 = (1/8π^2) tr Y^2、tr(ad F)^2 = 4 tr F^2 から 4 c_2
Yad = ad_matrix(X)
e2 = ((Yad.trace())**2 - (Yad * Yad).trace()) / 2
check("c_2(ad P⊗C) = 4 c_2(P)（(i/2π)^2 e_2(ad X) = 4·(1/8π^2)tr X^2）",
      sp.simplify((sp.I / (2 * sp.pi))**2 * e2 - 4 * (X * X).trace() / (8 * sp.pi**2)) == 0)

# ------------------------------------------------------------------
# 6. 問題の検算
# ------------------------------------------------------------------
# 問 A_abelian：U(1) で A = -i a、F = -i da、|F|^2 = |da|^2、
#   (1/8π^2)... の代わりに c_1^2 = (i/2π)^2 F∧F = (1/4π^2) da∧da
aa = sp.symbols('aa', real=True)
check("u(1)：<-iα,-iβ> = αβ", sp.simplify(-((-sp.I * aa) * (-sp.I * aa)) - aa**2) == 0)
check("c_1^2 = (i/2π)^2 (-i da)^2 = (1/4π^2) da∧da", sp.simplify((sp.I / (2 * sp.pi))**2 * (-sp.I)**2 - 1 / (4 * sp.pi**2)) == 0)
# ∫(|α^-|^2 - |α^+|^2) = -∫ α∧α = -4π^2 ∫c_1^2（U(1) のエネルギー下限）
# ∫|f|^2 = ∫|f+|^2+|f-|^2 ≥ |∫ f∧f| = 4π^2|∫ c_1^2|：c_1 = f/2π
fs = sp.symbols('fs')
check("U(1)：f∧f = 4π^2 c_1^2（c_1 = f/2π）", sp.simplify(fs**2 - 4 * sp.pi**2 * (fs / (2 * sp.pi))**2) == 0)

# 問 A_stab：A = diag(ia, -ia)（a 実 1 形式）では Γ_A ⊃ U(1)＝対角
# 問 A_stab (b)：A = diag(iα,-iα) で [A,u] の成分
al = sp.symbols('al', real=True)
u11, u12, u21, u22 = sp.symbols('u11 u12 u21 u22')
Um = sp.Matrix([[u11, u12], [u21, u22]])
Ad_al = sp.diag(sp.I * al, -sp.I * al)
comm_ = sp.simplify(Ad_al * Um - Um * Ad_al)
check("[A,u] = [[0, 2iα u12],[-2iα u21, 0]]", comm_ == sp.Matrix([[0, 2 * sp.I * al * u12], [-2 * sp.I * al * u21, 0]]))
th_ = sp.symbols('th_', real=True)
Ud = sp.diag(sp.exp(sp.I * th_), sp.exp(-sp.I * th_))
Ad_ = sp.diag(sp.I, -sp.I)
check("対角 U(1) は diag(i,-i) と可換", sp.simplify(Ud * Ad_ - Ad_ * Ud) == sp.zeros(2))

# 問 A_degree (b)(ii)：w = (1+i)/√2、w^2 = i、w^{-1} j w = -k、w^{-1} k w = j、det(y ↦ y + w^{-1} y w) = 4
s2 = 1 / sp.sqrt(2)
wq = (s2, s2, 0, 0)
wi = qconj(wq)
check("w^2 = i", [sp.simplify(z) for z in qmul(wq, wq)] == [0, 1, 0, 0])
check("w^{-1} i w = i", [sp.simplify(z) for z in qmul(qmul(wi, (0, 1, 0, 0)), wq)] == [0, 1, 0, 0])
check("w^{-1} j w = -k", [sp.simplify(z) for z in qmul(qmul(wi, (0, 0, 1, 0)), wq)] == [0, 0, 0, -1])
check("w^{-1} k w = j", [sp.simplify(z) for z in qmul(qmul(wi, (0, 0, 0, 1)), wq)] == [0, 0, 1, 0])
Tm = sp.Matrix([[2, 0, 0], [0, 1, 1], [0, -1, 1]])
check("det(y ↦ y + w^{-1}yw) = 4 > 0", Tm.det() == 4)
check("(-w)^2 = i も解（q^2 = i の解は ±w）", [sp.simplify(z) for z in qmul((-s2, -s2, 0, 0), (-s2, -s2, 0, 0))] == [0, 1, 0, 0])
# (d) 8π^2 c_2 = -(1/3)·(-24π^2 k) = 8π^2 k
kk = sp.symbols('kk')
check("c_2(P_{u^k}) = -(1/3)(-24π^2 k)/(8π^2) = k", sp.simplify(-sp.Rational(1, 3) * (-24 * sp.pi**2 * kk) / (8 * sp.pi**2) - kk) == 0)
# 問 A_u2 (a)：|F|^2 = |F_0|^2 + (1/2)|tr F|^2（スカラー部分の内積）
tF = sp.symbols('tF')
check("|(1/2)(tr F) I|^2 = -(1/4)(trF)^2·2 = (1/2)|tr F|^2（|·|^2 = -(·)^2）",
      sp.simplify(-((tF / 2 * sp.eye(2)) * (tF / 2 * sp.eye(2))).trace() - sp.Rational(1, 2) * (-(tF * tF))) == 0)

# 問 A_u2：CP^2 上 E = O(1)⊕O、c_1 = h、c_2 = 0 → c_2 - c_1^2/4 = -1/4
hh_ = sp.symbols('hh_')
cE = sp.expand((1 + hh_) * 1)
c1E, c2E = cE.coeff(hh_, 1), cE.coeff(hh_, 2)
check("CP^2 の O(1)⊕O：c_1 = h、c_2 = 0、κ = c_2 - c_1^2/4 = -1/4（∫h^2 = 1）", c1E == 1 and c2E == 0 and c2E - sp.Rational(1, 4) * c1E**2 == -sp.Rational(1, 4))
check("p_1(su(E)) = c_1^2 - 4c_2 = 1 = -4κ", c1E**2 - 4 * c2E == 1)
cE2 = sp.expand((1 + hh_) * (1 - hh_))
check("CP^2 の O(1)⊕O(-1)：c_1 = 0、c_2 = -1（k = -1 で ASD なし）", cE2.coeff(hh_, 1) == 0 and cE2.coeff(hh_, 2) == -1)

print()
print("%d 項目、すべて OK" % len(OK))
