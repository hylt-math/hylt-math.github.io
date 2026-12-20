# ゲージ理論 第1巻 担当 D（§7・solD）の計算の検算。python3 -W ignore check_D.py で最後に ALL OK を表示する。
# 規約：四元数 q = q0 + q1 i + q2 j + q3 k、su(2) = Im H、tr(q) := 2 Re q（M_2(C) への表現での跡）、
# <a,b> = -tr(a b) = -2 Re(ab)（Im H 上で 2 Re(a b̄) に一致）。向き dx1∧dx2∧dx3∧dx4。
# 標準 instanton A = Im( x̄ dx /(1+|x|^2) )、ゲージ変換 u·A = u^{-1} A u + u^{-1} du。
import itertools, math
import sympy as sp

ok_all = True

import random
_rng = random.Random(20261220)
def iszero(e, syms=None, trials=6, numeric_only=False):
    """有理式は cancel で 0 を判定。平方根などを含むときは乱数の点で 30 桁の数値評価（6 点）で判定する。"""
    e = sp.sympify(e)
    try:
        if (not numeric_only) and sp.cancel(sp.together(e)) == 0:
            return True
    except Exception:
        pass
    fs = sorted(e.free_symbols, key=lambda z: z.name)
    for _ in range(trials):
        sub = {z: sp.Rational(_rng.randint(1, 97), _rng.randint(1, 13)) * (1 if (z.is_positive or z.is_nonnegative) else _rng.choice([1, -1])) for z in fs}
        v = sp.N(e.subs(sub), 30)
        if abs(complex(v)) > 1e-20:
            return False
    return True
def simp(e): return sp.cancel(sp.together(e))
def check(name, cond):
    global ok_all
    print(("OK  " if cond else "NG  ") + name)
    ok_all &= bool(cond)

X = sp.symbols('x1:5', real=True)
lam = sp.symbols('lambda', positive=True)
r, s = sp.symbols('r s', positive=True)

# ---------------- 四元数 ----------------
def qmul(p, q):
    a0, a1, a2, a3 = p; b0, b1, b2, b3 = q
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
            a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
def qconj(q): return (q[0], -q[1], -q[2], -q[3])
def qadd(p, q): return tuple(a+b for a, b in zip(p, q))
def qsc(c, q): return tuple(c*a for a in q)
def qIm(q): return (0, q[1], q[2], q[3])
def qtr(q): return 2*q[0]
Z = (0, 0, 0, 0); E = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]

# 1 形式 = 4 成分（各成分は四元数）。F_{mn} = d_m A_n - d_n A_m + [A_m, A_n]
def curv(A):
    F = {}
    for m in range(4):
        for n in range(m+1, 4):
            dA = tuple(sp.diff(A[n][c], X[m]) - sp.diff(A[m][c], X[n]) for c in range(4))
            com = qadd(qmul(A[m], A[n]), qsc(-1, qmul(A[n], A[m])))
            F[(m, n)] = tuple(simp(a+b) for a, b in zip(dA, com))
    return F
def normsq(F):  # |F|^2 = sum_{m<n} <F_mn, F_mn>
    return simp(sum(-qtr(qmul(v, v)) for v in F.values()))
def eps4(p):
    s_ = 1; p = list(p)
    for i in range(4):
        for j in range(i+1, 4):
            if p[i] > p[j]: s_ = -s_
            elif p[i] == p[j]: return 0
    return s_
def trFF(F):  # tr(F∧F) の dx1234 の係数
    tot = 0
    for (m, n), v in F.items():
        for (p, q), w in F.items():
            e = eps4((m, n, p, q))
            if e: tot += e*qtr(qmul(v, w))
    return simp(tot)
def asd(F):  # ⋆dx12=dx34, ⋆dx13=-dx24, ⋆dx14=dx23 なので ASD ⟺ F34=-F12, F24=F13, F23=-F14
    c1 = all(iszero(a+b) for a, b in zip(F[(2, 3)], F[(0, 1)]))
    c2 = all(iszero(a-b) for a, b in zip(F[(1, 3)], F[(0, 2)]))
    c3 = all(iszero(a+b) for a, b in zip(F[(1, 2)], F[(0, 3)]))
    return c1 and c2 and c3

xq = tuple(X); xb = qconj(xq); rho2 = sum(c**2 for c in X)

# [1] 標準 instanton（尺度 λ）：A = Im(x̄ dx)/(λ^2+|x|^2)、|F|^2 = 48 λ^4/(λ^2+|x|^2)^4、ASD、tr(F∧F) = |F|^2 dvol
A_lam = [qsc(1/(lam**2+rho2), qIm(qmul(xb, E[m]))) for m in range(4)]
F_lam = curv(A_lam)
check("[1a] 標準 instanton は ASD", asd(F_lam))
check("[1b] |F|^2 = 48 λ^4/(λ^2+|x|^2)^4", sp.simplify(normsq(F_lam) - 48*lam**4/(lam**2+rho2)**4) == 0)
check("[1c] ASD なら tr(F∧F) = |F|^2 dvol（規約 tr(F⁻∧F⁻)=|F⁻|^2 dvol）", sp.simplify(trFF(F_lam) - normsq(F_lam)) == 0)
# 球のエネルギー：E(R) = 2π^2 ∫_0^R 48 λ^4 ρ^3/(λ^2+ρ^2)^4 dρ = 8π^2 R^4 (R^2+3λ^2)/(R^2+λ^2)^3
t = sp.symbols('t', positive=True)
ER = sp.simplify(2*sp.pi**2*sp.integrate(48*lam**4*t**3/(lam**2+t**2)**4, (t, 0, r)))
check("[1d] E(r) = 8π^2 r^4(r^2+3λ^2)/(r^2+λ^2)^3", sp.simplify(ER - 8*sp.pi**2*r**4*(r**2+3*lam**2)/(r**2+lam**2)**3) == 0)
check("[1e] 全エネルギー 8π^2", sp.limit(ER, r, sp.oo) == 8*sp.pi**2)
check("[1f] 小さい r で E(r) ~ 24π^2 r^4/λ^4（減衰の指数 4）", sp.limit(ER/r**4, r, 0) == 24*sp.pi**2/lam**4)
# 円柱 s = log r：E(e^s) / e^{4s} → 24π^2/λ^4
check("[1g] 円柱の言葉で E(e^s) = O(e^{4s})（s→-∞）", sp.limit(ER.subs(r, sp.exp(s))/sp.exp(4*s), s, -sp.oo) == 24*sp.pi**2/lam**4)
# 体積：vol(S^4) = 8π^2/3、エネルギー密度 = 3 dvol_round（λ=1）
check("[1h] vol(S^4)=8π^2/3 と 48/(1+|x|^2)^4 = 3·16/(1+|x|^2)^4", sp.simplify(2*sp.pi**2*sp.integrate(16*t**3/(1+t**2)**4, (t, 0, sp.oo)) - 8*sp.pi**2/3) == 0)

# [2] 球面上の Chern–Simons とエネルギー：E(r) = ∫_{S_r} CS(A)（外向き法線を先にする向き）
# CS(A) = tr(A∧dA + (2/3) A∧A∧A)。S^3_r 上で密度は SU(2)_L 不変（x→qx で A 不変）なので、
# 点 x=(r,0,0,0) で (e2,e3,e4)（境界の向きで正）に評価して 2π^2 r^3 倍する。
def cs_density_at(A, pt):
    # 3 形式 CS を (e1,e2,e3)=(∂2,∂3,∂4) に評価
    vs = [1, 2, 3]
    def Aof(i): return A[i]
    def dA(i, j): return tuple(sp.diff(A[j][c], X[i]) - sp.diff(A[i][c], X[j]) for c in range(4))
    # (α∧β)(u,v,w) = α(u)β(v,w) - α(v)β(u,w) + α(w)β(u,v)
    u, v, w = vs
    AdA = qadd(qadd(qmul(Aof(u), dA(v, w)), qsc(-1, qmul(Aof(v), dA(u, w)))), qmul(Aof(w), dA(u, v)))
    AAA = Z
    for perm in itertools.permutations(vs):
        sg = eps4(tuple(perm) + (0,)) * eps4((1, 2, 3, 0))  # 置換の符号
        AAA = qadd(AAA, qsc(sg, qmul(qmul(Aof(perm[0]), Aof(perm[1])), Aof(perm[2]))))
    tot = qadd(AdA, qsc(sp.Rational(2, 3), AAA))
    val = qtr(tot)
    return simp(val.subs(dict(zip(X, pt))))
dens = cs_density_at(A_lam, (r, 0, 0, 0))
CSr = sp.simplify(dens*2*sp.pi**2*r**3)
check("[2a] ∫_{S_r} CS(A) = E(r)（Stokes と向きの規約の確認）", sp.simplify(CSr - ER) == 0)

# [3] 特異ゲージ：g = x/|x|、h = g^{-1}。h·A = -(λ^2/(λ^2+|x|^2)) dg g^{-1}、λ→0 で 0 に収束
nx = sp.sqrt(rho2)
gq = qsc(1/nx, xq); ginv = qconj(gq)
def qdiff(q, i): return tuple(sp.diff(c, X[i]) for c in q)
hA = []
for m in range(4):
    # h = g^{-1} なので h^{-1} A h + h^{-1} dh = g A g^{-1} + g d(g^{-1})
    term = qadd(qmul(qmul(gq, A_lam[m]), ginv), qmul(gq, qdiff(ginv, m)))
    hA.append(term)
dgginv = [qmul(qdiff(gq, m), ginv) for m in range(4)]
check("[3a] h·A = -λ^2/(λ^2+|x|^2) · dg g^{-1}（h = (x/|x|)^{-1}）",
      all(iszero(hA[m][c] + lam**2/(lam**2+rho2)*dgginv[m][c]) for m in range(4) for c in range(4)))
# |dg g^{-1}| = √3/|x|（各成分の <,> ノルムの和）
ng = sum(-qtr(qmul(dgginv[m], dgginv[m])) for m in range(4))
check("[3b] |dg g^{-1}|^2 = 6/|x|^2（<a,b> = -tr(ab) で）", iszero(ng - 6/rho2))
# 特異ゲージの形の曲率も ASD（ゲージ変換で ASD は保たれる：確認）
check("[3c] 特異ゲージでも ASD", asd(curv(hA)))

# [4] 反転 y = x^{-1}（向きを保つ）。密度の変換 (a,λ) → (ā/(|a|^2+λ^2), λ/(|a|^2+λ^2))
# 4 次元の計算：|x-a|^2 + λ^2 を y = x^{-1} で書く
Y = sp.symbols('y1:5', real=True); a = sp.symbols('a1:5', real=True)
yq = tuple(Y); ny2 = sum(c**2 for c in Y); na2 = sum(c**2 for c in a)
xinv = qsc(1/ny2, qconj(yq))  # x = y^{-1}
diff_ = qadd(xinv, qsc(-1, tuple(a)))
lhs = sum(c**2 for c in diff_) + lam**2
ap = qsc(1/(na2+lam**2), qconj(tuple(a))); lp2 = lam**2/(na2+lam**2)**2
rhs = (na2+lam**2)*(sum((Y[i]-ap[i])**2 for i in range(4)) + lp2)/ny2
check("[4a] λ^2+|y^{-1}-a|^2 = (|a|^2+λ^2)(|y-a'|^2+λ'^2)/|y|^2", iszero(lhs - rhs))
# ヤコビアン：x = y^{-1} の dx1..dx4 = -? 向き。det(∂x/∂y) = +|y|^{-8}（向きを保つ）
J = sp.Matrix(4, 4, lambda i, j: sp.diff(xinv[i], Y[j]))
check("[4b] y ↦ y^{-1} の Jacobi 行列式 = |y|^{-8} > 0（向きを保つ）", iszero(J.det() - 1/ny2**4, numeric_only=True, trials=10))
dens_x = 48*lam**4/lhs**4
dens_y = dens_x*J.det()
check("[4c] 密度の引き戻し = 48 λ'^4/(λ'^2+|y-a'|^2)^4",
      iszero(dens_y - 48*lp2**2/(sum((Y[i]-ap[i])**2 for i in range(4)) + lp2)**4, numeric_only=True, trials=10))
# 共役 x ↦ x̄ と反転 x ↦ x/|x|^2 はそれぞれ向きを逆にする
Jc = sp.diag(1, -1, -1, -1); check("[4d] 共役は向きを逆にする", Jc.det() == -1)
xi = qsc(1/ny2, yq); Ji = sp.Matrix(4, 4, lambda i, j: sp.diff(xi[i], Y[j]))
check("[4e] 反転 y/|y|^2 は向きを逆にする", iszero(Ji.det() + 1/ny2**4, numeric_only=True, trials=10))

# [5] Cayley 写像 Φ(a,λ) = (2a, |a|^2+λ^2-1)/(|a|^2+(1+λ)^2)：上半空間 → B^5
A2 = sp.symbols('A2', nonnegative=True)  # |a|^2
den = A2 + (1+lam)**2
num = 4*A2 + (A2+lam**2-1)**2
check("[5a] 1-|Φ|^2 = 4λ/(|a|^2+(1+λ)^2) > 0", sp.simplify(1 - num/den**2 - 4*lam/den) == 0)
# 逆写像：w=(w', w5) ∈ B^5 に対し λ = (1-|w|^2)/|w'-(0,1)|^2... 具体形：λ = (1-|w|^2)/((1-w5)^2+|w'|^2), a = w'/((1-w5)^2+|w'|^2)
wp2 = 4*A2/den**2; w5 = (A2+lam**2-1)/den
lam_back = sp.simplify((1-wp2-w5**2)/((1-w5)**2+wp2))
check("[5b] 逆写像 λ = (1-|w|^2)/((1-w5)^2+|w'|^2)", sp.simplify(lam_back - lam) == 0)
a_scale = sp.simplify(2*(2/den)/((1-w5)**2+wp2))  # a = 2w'/((1-w5)^2+|w'|^2) の a に対する倍率
check("[5c] 逆写像 a = 2w'/((1-w5)^2+|w'|^2)", sp.simplify(a_scale - 1) == 0)
# 境界：λ→0 で立体射影 ι(a) = (2a, |a|^2-1)/(|a|^2+1)、|a|^2+λ^2→∞ で北極 (0,1)
check("[5d] λ→0 で Φ → ι(a)（|Φ|=1）", sp.simplify((num/den**2).subs(lam, 0) - 1) == 0)
Rr = sp.symbols('R', positive=True); th = sp.symbols('theta', real=True)
w5polar = ((Rr**2*sp.cos(th)**2 + Rr**2*sp.sin(th)**2 - 1)/(Rr**2*sp.cos(th)**2 + (1+Rr*sp.sin(th))**2))
check("[5e] |a|^2+λ^2 = R^2 → ∞ で w5 → 1（θ によらない）", sp.limit(sp.simplify(w5polar), Rr, sp.oo) == 1)

# [5f] 逆向き：B^5 の点 w（w ≠ (0,1)）から λ, a を作ると Φ(a,λ) = w（Φ は全単射）
okf = True
for _ in range(20):
    w = [_rng.uniform(-0.6, 0.6) for _ in range(5)]
    nw2 = sum(c*c for c in w)
    if nw2 >= 1: continue
    q = (1-w[4])**2 + sum(c*c for c in w[:4])
    lam_ = (1-nw2)/q; a_ = [2*c/q for c in w[:4]]
    den_ = sum(c*c for c in a_) + (1+lam_)**2
    Phi_ = [2*c/den_ for c in a_] + [(sum(c*c for c in a_)+lam_**2-1)/den_]
    okf &= lam_ > 0 and max(abs(Phi_[i]-w[i]) for i in range(5)) < 1e-12
check("[5f] Φ(逆写像(w)) = w（B^5 の 20 点）", okf)
# [1i] 問 D_cyl(c)：λ=1 で E(r)/(E(er)-E(r/e)) → 1/(e^4-e^{-4})、この定数から得る指数 α = (1/2)log(1+1/C)
Cq = 1/(math.e**4 - math.e**-4); alq = 0.5*math.log(1+1/Cq)
Ef = lambda rr_: 8*math.pi**2*rr_**4*(rr_**2+3)/(rr_**2+1)**3
rat = Ef(1e-3)/(Ef(math.e*1e-3)-Ef(1e-3/math.e))
check("[1i] E(r)/(E(er)-E(r/e)) → 1/(e^4-e^-4) ≈ %.5f、α = %.4f" % (Cq, alq), abs(rat-Cq) < 1e-4 and abs(alq-2.0089) < 1e-3)
# [6] 円柱への共形写像 x = e^s θ：計量 e^{2s}(ds^2 + g_{S^3})、向き ds∧vol_{S^3} が dx1234 と同じ
# θ を S^3 の点 (1,0,0,0) の近くで θ = (√(1-u^2), u1, u2, u3) と表し、(s,u) での Jacobi 行列式の符号を見る
u = sp.symbols('u1:4', real=True)
th_ = (sp.sqrt(1-sum(c**2 for c in u)),) + u
xs = [sp.exp(s)*c for c in th_]
Jc = sp.Matrix(4, 4, lambda i, j: sp.diff(xs[i], ([s]+list(u))[j]))
d0 = sp.simplify(Jc.det().subs({u[0]: 0, u[1]: 0, u[2]: 0}))
check("[6a] x = e^s θ の Jacobi 行列式 = e^{4s} > 0（u は S^3 の境界の向きの座標）", sp.simplify(d0 - sp.exp(4*s)) == 0)
# (u1,u2,u3) が点 (1,0,0,0) で外向き法線 e1 を先にした境界の向き (e2,e3,e4) と一致することは定義どおり。
G = sp.simplify((Jc.T*Jc).subs({u[0]: 0, u[1]: 0, u[2]: 0}))
check("[6b] 計量 = e^{2s}(ds^2 + du^2)（点で）", sp.simplify(G - sp.exp(2*s)*sp.eye(4)) == sp.zeros(4))
# 2 形式のノルム：g_cyl = e^{-2s} g_flat なので |F|_cyl = e^{2s}|F|_flat = |x|^2 |F|_flat、|F|^2 dvol は不変
check("[6c] |F|_cyl^2 dvol_cyl = |F|_flat^2 dvol_flat（4 次元の 2 形式）", sp.simplify((sp.exp(2*s))**2 * sp.exp(-4*s) - 1) == 0)
# 球 B(x,|x|/2) は円環 {|x|/e < |y| < e|x|} に入る
check("[6d] 1/2 > 1/e かつ 3/2 < e", (sp.Rational(1, 2) > sp.exp(-1)) and (sp.Rational(3, 2) < sp.E))

# [7] 等周不等式の定数：動径ゲージ |B(v)| ≤ tan(r/2) sup|F|（r ≤ 3π/4）
rr = sp.symbols('rr', positive=True)
check("[7a] (1/sin r)∫_0^r sin t dt = tan(r/2)", iszero((1-sp.cos(rr))/sp.sin(rr) - sp.tan(rr/2), numeric_only=True))
check("[7b] tan(3π/8) = 1+√2 < 5/2", sp.simplify(sp.tan(3*sp.pi/8) - (1+sp.sqrt(2))) == 0 and float(1+math.sqrt(2)) < 2.5)

# [8] 指数的減衰：E(r/e) ≤ θ E(er)、θ = C/(1+C) から E(r) ≤ θ^{-1}E(ρ0)(r/ρ0)^α、α = (1/2) log(1/θ)
Cc = 7.0; theta = Cc/(1+Cc); alpha = 0.5*math.log(1/theta); rho0 = 0.3; E0 = 1.0
okdec = True
for j in range(0, 30):
    for frac in [1.0, 0.7, 0.4, math.exp(-2)+1e-9]:
        rv = rho0*math.exp(-2*j)*frac
        if rv > rho0*math.exp(-2*(j+1)):
            bound_j = theta**j*E0              # E(r) ≤ E(e^{-2j}ρ0) ≤ θ^j E0
            okdec &= bound_j <= (1/theta)*E0*(rv/rho0)**alpha*(1+1e-12)
check("[8] θ^j ≤ θ^{-1}(r/ρ0)^α（r ∈ (e^{-2(j+1)}ρ0, e^{-2j}ρ0]）", okdec)

# [9] 強圧評価の定数：‖∇a‖ ≤ (1/(1-√2/4))(‖d*a‖+√2‖π_g^+ da‖) ≤ 2‖d*a‖+3‖π_g^+ da‖
c0 = 1/(1-math.sqrt(2)/4)
check("[9] 1/(1-√2/4) ≤ 2 かつ √2/(1-√2/4) ≤ 3", c0 <= 2 and math.sqrt(2)*c0 <= 3)

# [10] 層の次元：dim M_k = 8k - 3(1 - b1 + b+)、dim M_{k-l} × Sym^l X = dim M_k - 4l
k, l, b1, bp = sp.symbols('k l b1 bp', integer=True)
dimM = lambda kk: 8*kk - 3*(1-b1+bp)
check("[10] dim(M_{k-l}×Sym^l X) = dim M_k - 4l", sp.simplify(dimM(k-l) + 4*l - (dimM(k) - 4*l)) == 0)
check("[10b] S^4（b1=b+=0）：k=1 で 5、k=2 で 13、層 M_1×S^4 は 9、Sym^2 S^4 は 8",
      [dimM(1).subs({b1: 0, bp: 0}), dimM(2).subs({b1: 0, bp: 0}), dimM(1).subs({b1: 0, bp: 0})+4, 8] == [5, 13, 9, 8])

# [11] 5 次元の例：π(x)=x/|x| による S^4 の instanton の引き戻しは B^5 で有限エネルギー
# |π^*F|^2(x) = |x|^{-4} |F|^2_{S^4}(π x)、dvol = |x|^4 d|x| dvol_{S^4} なので ∫_{B^5} = ∫_{S^4}|F|^2 = 8π^2
check("[11] ∫_0^1 ρ^{-4}·ρ^4 dρ = 1（5 次元では有限、4 次元の同じ構成 ∫ρ^{-4}ρ^3 は発散）",
      sp.integrate(t**(-4)*t**4, (t, 0, 1)) == 1 and sp.integrate(t**(-4)*t**3, (t, sp.Rational(1, 10**6), 1)) > 10)

# [12] S^3 上の純ゲージの CS：g(x) = x（単位四元数）について (1/3)∫_{S^3} tr((g^{-1}dg)^3) = ±8π^2
# g^{-1}dg = x̄ dx（|x|=1 上）。密度は SU(2)_L 不変なので点 (1,0,0,0) で評価
MC = [qIm(qmul(xb, E[m])) for m in range(4)]

AAA = Z
for perm in itertools.permutations([1, 2, 3]):
    sg = eps4(tuple(perm) + (0,))*eps4((1, 2, 3, 0))
    AAA = qadd(AAA, qsc(sg, qmul(qmul(MC[perm[0]], MC[perm[1]]), MC[perm[2]])))
val = sp.simplify(qtr(AAA).subs({X[0]: 1, X[1]: 0, X[2]: 0, X[3]: 0}))
tot_mc = sp.simplify(sp.Rational(1, 3)*val*2*sp.pi**2)
check("[12] (1/3)∫_{S^3} tr((x̄dx)^3) = ±8π^2（CS のゲージ変化は 8π^2 Z）", sp.simplify(abs(tot_mc) - 8*sp.pi**2) == 0)
# 純ゲージ a = g^{-1}dg では da = -a∧a なので CS(a) = tr(-a^3 + (2/3)a^3) = -(1/3)tr(a^3)。
# g = x/|x|（S^3 は境界の向き）で (1/3)∫tr(a^3) = -8π^2、したがって ∫CS(g^{-1}dg) = +8π^2 = E(∞)（[2a] の r→∞）と整合。
check("[12b] 符号：(1/3)∫_{S^3} tr((g^{-1}dg)^3) = -8π^2、∫CS(g^{-1}dg) = +8π^2（g = x/|x|）", sp.simplify(tot_mc + 8*sp.pi**2) == 0)

print("ALL OK" if ok_all else "SOME CHECK FAILED")
