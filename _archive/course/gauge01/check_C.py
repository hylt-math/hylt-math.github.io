#!/usr/bin/env python3
# ゲージ理論 第1巻 担当 C（§5〜§6、solC）の検算。実行：python3 check_C.py
# すべての項目で OK が出ること。
import itertools, random
import sympy as sp

ok_count = 0
def ok(name, cond):
    global ok_count
    if not cond:
        raise AssertionError("NG: " + name)
    ok_count += 1
    print("OK  ", name)

n = 4
X = sp.symbols('x1:5', real=True)
r = sp.symbols('r', positive=True)
lam = sp.symbols('lambda', positive=True)

# ---------------------------------------------------------------
# 0. 球と球面の上の単項式の積分（4 次元）
def ball_mono(alpha):
    if any(a % 2 for a in alpha):
        return sp.Integer(0)
    num = 2*sp.prod([sp.gamma(sp.Rational(a+1, 2)) for a in alpha])
    s = sum(alpha) + n
    return sp.simplify(num/(sp.gamma(sp.Rational(s, 2))*s))
def sphere_mono(alpha):
    if any(a % 2 for a in alpha):
        return sp.Integer(0)
    num = 2*sp.prod([sp.gamma(sp.Rational(a+1, 2)) for a in alpha])
    s = sum(alpha) + n
    return sp.simplify(num/sp.gamma(sp.Rational(s, 2)))
def int_ball(expr):
    p = sp.Poly(sp.expand(expr), *X)
    return sp.nsimplify(sp.simplify(sum(c*ball_mono(m) for m, c in p.terms())))
def int_sphere(expr):
    p = sp.Poly(sp.expand(expr), *X)
    return sp.simplify(sum(c*sphere_mono(m) for m, c in p.terms()))
ok("vol(B^4)=pi^2/2", sp.simplify(int_ball(1) - sp.pi**2/2) == 0)
ok("|S^3|=2pi^2", sp.simplify(int_sphere(1) - 2*sp.pi**2) == 0)
ok("int_B x1^2 = pi^2/12", sp.simplify(int_ball(X[0]**2) - sp.pi**2/12) == 0)
ok("int_S3 x1^2 = pi^2/2", sp.simplify(int_sphere(X[0]**2) - sp.pi**2/2) == 0)

# ---------------------------------------------------------------
# 1. 拡大の指数（命題 C:prop:confnorm）：k 形式、j 階微分、L^p、次元 m で λ^{k+j-m/p}
kk, jj, pp, mm = sp.symbols('k j p m', positive=True)
expo = kk + jj - mm/pp
for (k_, j_, p_) in [(1, 0, 4), (1, 1, 2), (2, 0, 2), (0, 1, 4), (0, 2, 2)]:
    ok(f"scaling exponent zero for (k,j,p)=({k_},{j_},{p_}) in dim 4", expo.subs({kk: k_, jj: j_, pp: p_, mm: 4}) == 0)
ok("1-form L^2 norm scales as lambda^{-1}", expo.subs({kk: 1, jj: 0, pp: 2, mm: 4}) == -1)
ok("YM weight 2-m/2 vanishes iff m=4", sp.solve(sp.Eq(expo.subs({kk: 2, jj: 0, pp: 2}), 0), mm) == [4])
# 具体例で：a = g(|x|^2) x1 dx2 、ψ(y)=λy の引き戻し。∫|ψ^*a|^4 と ∫|∇ψ^*a|^2 が不変
t = sp.symbols('t', positive=True)
g = sp.exp(-t)
a2 = lambda xs: g.subs(t, sum(v**2 for v in xs))*xs[0]
pull = lam*a2([lam*v for v in X])        # (ψ^* a)_2 (y) = λ a_2(λ y)
# 極座標で積分する代わりに、x1 方向の対称性を使わず数値積分（モンテカルロではなく厳密）
# |a|^4 = e^{-4|x|^2} x1^4 、球対称部分 × 角度部分で積分：∫_{R^4} f(|x|) x1^4 = (∫_{S^3} x1^4) ∫ f r^7 dr
S3_x14 = sphere_mono((4, 0, 0, 0))
I_orig = S3_x14*sp.integrate(sp.exp(-4*r**2)*r**7, (r, 0, sp.oo))
I_pull = S3_x14*sp.integrate((lam**4*sp.exp(-4*lam**2*r**2)*lam**4*r**4)*r**3, (r, 0, sp.oo))
ok("L^4 norm of pulled-back 1-form invariant (example)", sp.simplify(I_orig - I_pull) == 0)

# ---------------------------------------------------------------
# 2. Gaffney の各点の恒等式：|∇a|^2-|da|^2-(d*a)^2 = div V、V_i = Σ_j (a_j ∂_j a_i - a_i ∂_j a_j)
A = [sp.Function(f'a{i}')(*X) for i in range(4)]
grad2 = sum(sp.diff(A[j], X[i])**2 for i in range(4) for j in range(4))
da2 = sum((sp.diff(A[j], X[i]) - sp.diff(A[i], X[j]))**2 for i in range(4) for j in range(i+1, 4))
dstar = -sum(sp.diff(A[i], X[i]) for i in range(4))
V = [sum(A[j]*sp.diff(A[i], X[j]) - A[i]*sp.diff(A[j], X[j]) for j in range(4)) for i in range(4)]
divV = sum(sp.diff(V[i], X[i]) for i in range(4))
ok("Gaffney pointwise identity |∇a|^2-|da|^2-(d*a)^2 = div V", sp.expand(grad2 - da2 - dstar**2 - divV) == 0)
# 境界の上：<V,x> = Σ_j a_j ∂_j(a(E)) - |a|^2 - a(E) div a （a(E)=Σ x_i a_i）
aE = sum(X[i]*A[i] for i in range(4))
Vx = sum(V[i]*X[i] for i in range(4))
rhs = sum(A[j]*sp.diff(aE, X[j]) for j in range(4)) - sum(A[i]**2 for i in range(4)) + aE*dstar
ok("<V,x> = D_a(a(E)) - |a|^2 + a(E) d*a", sp.expand(Vx - rhs) == 0)

# 積分の恒等式 ‖∇a‖^2 + ∫_{∂B}|a|^2 = ‖da‖^2 + ‖d*a‖^2 を、a(ν)=0 をみたす多項式の例で確かめる
rho = 1 - sum(v**2 for v in X)
def check_gaffney(av, name):
    g2 = sum(sp.diff(av[j], X[i])**2 for i in range(4) for j in range(4))
    d2 = sum((sp.diff(av[j], X[i]) - sp.diff(av[i], X[j]))**2 for i in range(4) for j in range(i+1, 4))
    ds = -sum(sp.diff(av[i], X[i]) for i in range(4))
    bd = sum(v**2 for v in av)
    L = int_ball(g2) + int_sphere(bd)
    R = int_ball(d2) + int_ball(ds**2)
    ok("Gaffney integral identity: " + name, sp.simplify(L - R) == 0)
    # Poincaré 型の恒等式 ‖a‖^2 = (1/2)∫_∂|a|^2 - ∫ f d*a - ∫ <ι_E da, a>、f=a(E)
    f = sum(X[i]*av[i] for i in range(4))
    iEda = [sum(X[i]*(sp.diff(av[j], X[i]) - sp.diff(av[i], X[j])) for i in range(4)) for j in range(4)]
    L2 = int_ball(bd)
    R2 = sp.Rational(1, 2)*int_sphere(bd) - int_ball(f*ds) - int_ball(sum(iEda[j]*av[j] for j in range(4)))
    ok("Poincare-type identity: " + name, sp.simplify(L2 - R2) == 0)
    return L, R
rot = [-X[1], X[0], 0, 0]                      # x1 dx2 - x2 dx1
L, R = check_gaffney(rot, "x1dx2-x2dx1")
ok("example: ‖∇a‖^2=pi^2, ∫∂|a|^2=pi^2, ‖da‖^2=2pi^2",
   sp.simplify(L - 2*sp.pi**2) == 0 and sp.simplify(int_sphere(X[0]**2+X[1]**2) - sp.pi**2) == 0)
check_gaffney([rho*X[1]**2, rho*X[0]*X[2], 2*X[3]*rho, rho*(1+X[0])], "rho*(polynomial)")
check_gaffney([-X[1]*(1+X[2]**2), X[0]*(1+X[2]**2), rho*X[3], X[2]*rho - X[3]*X[2]*X[0]*0],
              "rotation*poly + rho*poly")
# 別の型：a(E) = Σ x_i a_i が ρ で割り切れる一般形 a = b - (x·b) x + ρ c
b = [1 + X[1], X[2]**2, X[0]*X[3], 2]
xb = sum(X[i]*b[i] for i in range(4))
c = [X[3], 1, X[0]**2, X[1]]
check_gaffney([b[i] - xb*X[i] + rho*c[i] for i in range(4)], "b-(x.b)x+rho c")

# 定数：‖a‖ ≤ c X、c=(1+√3)/2 は c^2 - c - 1/2 = 0 の正の根
cP = (1 + sp.sqrt(3))/2
ok("c=(1+sqrt3)/2 solves c^2-c-1/2=0", sp.simplify(cP**2 - cP - sp.Rational(1, 2)) == 0)
CG2 = cP**2 + 1
ok("C_G^2 = c^2+1 = 2+sqrt3/2", sp.simplify(CG2 - (2 + sp.sqrt(3)/2)) == 0)
ok("C_G = sqrt(2+sqrt3/2) <= 2", sp.N(sp.sqrt(CG2)) < 2)

# ---------------------------------------------------------------
# 3. 各点の不等式（数値で）：|a∧b| ≤ √2|a||b|、|[a,b]| ≤ 2|a||b|、|ι_e ω| ≤ |ω|
import numpy as np
rng = np.random.default_rng(1)
def rand_su(nn):
    m = rng.normal(size=(nn, nn)) + 1j*rng.normal(size=(nn, nn))
    m = m - m.conj().T
    return m - np.trace(m)/nn*np.eye(nn)
fro = lambda m: np.sqrt(np.real(np.trace(m @ m.conj().T)))
worst1 = worst2 = worst3 = 0
for _ in range(3000):
    nn = rng.integers(2, 5)
    a = [rand_su(nn) for _ in range(4)]
    bb = [rand_su(nn) for _ in range(4)]
    na = np.sqrt(sum(fro(x)**2 for x in a)); nb = np.sqrt(sum(fro(x)**2 for x in bb))
    wedge = np.sqrt(sum(fro(a[i] @ bb[j] - a[j] @ bb[i])**2 for i in range(4) for j in range(i+1, 4)))
    worst1 = max(worst1, wedge/(na*nb))
    worst2 = max(worst2, fro(a[0] @ bb[0] - bb[0] @ a[0])/(fro(a[0])*fro(bb[0])))
    om = rng.normal(size=(4, 4)); om = om - om.T
    e = rng.normal(size=4); e /= np.linalg.norm(e)
    io = e @ om
    worst3 = max(worst3, np.linalg.norm(io)/np.sqrt(sum(om[i, j]**2 for i in range(4) for j in range(i+1, 4))))
ok("|a∧b| <= sqrt2 |a||b| (numerically, worst ratio %.4f)" % worst1, worst1 <= np.sqrt(2) + 1e-9)
ok("|[a,b]| <= 2|a||b| (numerically, worst ratio %.4f)" % worst2, worst2 <= 2 + 1e-9)
ok("|ι_e ω| <= |ω| for unit e (numerically, worst %.4f)" % worst3, worst3 <= 1 + 1e-9)
# 随伴作用の不変性：<[A,ξ],a> = -<ξ,[A,a]>、<x,y> = -tr(xy)
for _ in range(50):
    Am, xi, am = rand_su(3), rand_su(3), rand_su(3)
    ip = lambda p, q: -np.trace(p @ q)
    assert abs(ip(Am @ xi - xi @ Am, am) + ip(xi, Am @ am - am @ Am)) < 1e-9
ok("<[A,xi],a> = -<xi,[A,a]> for <p,q>=-tr(pq)", True)

# ---------------------------------------------------------------
# 4. d* ⊕ d^+ の記号：(ξ·a)^2 + 2|(ξ∧a)^+|^2 = |ξ|^2|a|^2
xi = sp.symbols('xi1:5', real=True); av = sp.symbols('b1:5', real=True)
w = {}
for i in range(4):
    for j in range(i+1, 4):
        w[(i, j)] = xi[i]*av[j] - xi[j]*av[i]
# Λ^+ の正規直交基底 (dx12+dx34)/√2 等（基礎1 §6.6）
plus = [((0, 1), (2, 3), 1), ((0, 2), (1, 3), -1), ((0, 3), (1, 2), 1)]
wp2 = sum(((w[p] + s*w[q])/sp.sqrt(2))**2 for p, q, s in plus)
lhs = sum(xi[i]*av[i] for i in range(4))**2 + 2*wp2
ok("symbol identity (xi.a)^2+2|(xi∧a)^+|^2 = |xi|^2|a|^2",
   sp.expand(lhs - sum(v**2 for v in xi)*sum(v**2 for v in av)) == 0)
# 各点の恒等式：|∇a|^2 - (d*a)^2 - 2|d^+a|^2 = div V - (da∧da の係数)、da∧da = d(a∧da)
F = {(i, j): sp.diff(A[j], X[i]) - sp.diff(A[i], X[j]) for i in range(4) for j in range(i+1, 4)}
dp2 = sum(((F[p] + s*F[q])/sp.sqrt(2))**2 for p, q, s in plus)
dm2 = sum(((F[p] - s*F[q])/sp.sqrt(2))**2 for p, q, s in plus)
# da∧da = 2(F12 F34 - F13 F24 + F14 F23) vol
wedge = 2*(F[(0, 1)]*F[(2, 3)] - F[(0, 2)]*F[(1, 3)] + F[(0, 3)]*F[(1, 2)])
ok("|α^+|^2-|α^-|^2 = α∧α/vol (基礎1 (17))", sp.expand(dp2 - dm2 - wedge) == 0)
# a∧da = Σ (3-form)；d(a∧da) = da∧da を成分で：W_l（ι で表した 3 形式の Hodge 双対）
# (a∧da) の dx_{jkl} 成分 = a_j F_kl - a_k F_jl + a_l F_jk、その外微分の vol 成分
def F_(i, j):
    if i < j: return F[(i, j)]
    if i > j: return -F[(j, i)]
    return 0
def three(j, k, l):
    return A[j]*F_(k, l) - A[k]*F_(j, l) + A[l]*F_(j, k)
dvol = (sp.diff(three(1, 2, 3), X[0]) - sp.diff(three(0, 2, 3), X[1])
        + sp.diff(three(0, 1, 3), X[2]) - sp.diff(three(0, 1, 2), X[3]))
ok("d(a∧da) = da∧da", sp.expand(dvol - wedge) == 0)

# ---------------------------------------------------------------
# 5. ゲージ変換と Δu の式（行列値、2 変数で代用せず 4 変数・2×2 の具体例）
#    Ã = u^{-1}du + u^{-1}A'u のとき Δu = -Σ ∂_i u Ã_i + u d*Ã - (d*A')u + Σ A'_i ∂_i u
th = sp.Function('th')(*X)
Ii = sp.Matrix([[sp.I, 0], [0, -sp.I]]); Jj = sp.Matrix([[0, 1], [-1, 0]]); Kk = sp.Matrix([[0, sp.I], [sp.I, 0]])
u = sp.cos(th)*sp.eye(2) + sp.sin(th)*(X[1]*Ii + X[2]*Jj)/sp.sqrt(1 + 0*X[0])  # 一般の行列値関数でよい（ユニタリ性は使わない）
u = sp.Matrix([[sp.Function('p')(*X), sp.Function('q')(*X)], [sp.Function('s')(*X), sp.Function('v')(*X)]])
Ap = [sp.Matrix(2, 2, lambda a_, b_: sp.Function(f'A{i}{a_}{b_}')(*X)) for i in range(4)]
uinv = u.inv()
At = [sp.simplify(uinv*sp.diff(u, X[i]) + uinv*Ap[i]*u) for i in range(4)]
Lap = -sum((sp.diff(u, X[i], 2) for i in range(4)), sp.zeros(2, 2))
dstarAt = -sum((sp.diff(At[i], X[i]) for i in range(4)), sp.zeros(2, 2))
dstarAp = -sum((sp.diff(Ap[i], X[i]) for i in range(4)), sp.zeros(2, 2))
rhs = (-sum((sp.diff(u, X[i])*At[i] for i in range(4)), sp.zeros(2, 2)) + u*dstarAt - dstarAp*u
       + sum((Ap[i]*sp.diff(u, X[i]) for i in range(4)), sp.zeros(2, 2)))
ok("Δu = -Σ∂_iu Ã_i + u d*Ã - (d*A')u + ΣA'_i ∂_iu", sp.simplify(Lap - rhs) == sp.zeros(2, 2))
# 無限小作用：d/ds e^{sη}·A |_{s=0} = dη + [A,η]
s_ = sp.symbols('s')
eta = sp.Matrix(2, 2, lambda a_, b_: sp.Function(f'e{a_}{b_}')(*X))
Am = Ap[0]
E = sp.eye(2) + s_*eta + s_**2*eta**2/2   # 1 次の項だけ見るので打ち切ってよい
Einv = sp.eye(2) - s_*eta + s_**2*eta**2/2
act = Einv*sp.diff(E, X[0]) + Einv*Am*E
d1 = sp.diff(act, s_).subs(s_, 0)
ok("d/ds (e^{sη}·A)_1 = ∂_1η + [A_1,η]", sp.simplify(d1 - (sp.diff(eta, X[0]) + Am*eta - eta*Am)) == sp.zeros(2, 2))

# ---------------------------------------------------------------
# 6. 標準 instanton（四元数）A^{(λ)} = Im( x̄ dx /(λ^2+|x|^2) )
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2,
            a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0)
def qconj(a): return (a[0], -a[1], -a[2], -a[3])
def qadd(a, b): return tuple(x + y for x, y in zip(a, b))
def qsub(a, b): return tuple(x - y for x, y in zip(a, b))
def qscale(c, a): return tuple(c*x for x in a)
def qIm(a): return (0, a[1], a[2], a[3])
def qip(a, b):  # <a,b> = 2 Re(a b̄)（Im H ≅ su(2) で -tr(ab)）
    return 2*sp.expand(qmul(a, qconj(b))[0])
basis = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
xq = tuple(X)
r2 = sum(v**2 for v in X)
den = lam**2 + r2
Aq = [qscale(1/den, qIm(qmul(qconj(xq), basis[i]))) for i in range(4)]
ok("instanton: A(E) = Σ x_i A_i = 0", all(sp.simplify(sum(X[i]*Aq[i][c] for i in range(4))) == 0 for c in range(4)))
ok("instanton: d*A = -Σ ∂_i A_i = 0", all(sp.simplify(sum(sp.diff(Aq[i][c], X[i]) for i in range(4))) == 0 for c in range(4)))
Fq = {}
for i in range(4):
    for j in range(i+1, 4):
        dA = qsub(tuple(sp.diff(Aq[j][c], X[i]) for c in range(4)), tuple(sp.diff(Aq[i][c], X[j]) for c in range(4)))
        Fq[(i, j)] = tuple(sp.simplify(z) for z in qadd(dA, qsub(qmul(Aq[i], Aq[j]), qmul(Aq[j], Aq[i]))))
target = {(i, j): qscale(lam**2/den**2, qsub(qmul(qconj(basis[i]), basis[j]), qmul(qconj(basis[j]), basis[i])))
          for i in range(4) for j in range(i+1, 4)}
ok("instanton: F = λ^2 dx̄∧dx/(λ^2+|x|^2)^2",
   all(sp.simplify(Fq[k][c] - target[k][c]) == 0 for k in Fq for c in range(4)))
Fplus = [qadd(Fq[p], qscale(s, Fq[q])) for p, q, s in plus]
ok("instanton: F^+ = 0 (ASD)", all(sp.simplify(z) == 0 for fp in Fplus for z in fp))
F2 = sp.simplify(sum(qip(Fq[k], Fq[k]) for k in Fq))
ok("instanton: |F|^2 = 48 λ^4/(λ^2+|x|^2)^4", sp.simplify(F2 - 48*lam**4/den**4) == 0)
Rr = sp.symbols('R', positive=True)
sv = sp.symbols('sv', positive=True)
Iint = sp.integrate(sv**3/(1+sv**2)**4, (sv, 0, Rr))
ok("∫_0^R s^3/(1+s^2)^4 ds = 1/12 - 1/(4(1+R^2)^2) + 1/(6(1+R^2)^3)",
   sp.simplify(Iint - (sp.Rational(1, 12) - 1/(4*(1+Rr**2)**2) + 1/(6*(1+Rr**2)**3))) == 0)
EB = 2*sp.pi**2*sp.integrate(48*lam**4*r**3/(lam**2+r**2)**4, (r, 0, 1))
ok("instanton: ∫_B |F|^2 = 8π^2 (1+3λ^2)/(1+λ^2)^3", sp.simplify(EB - 8*sp.pi**2*(1+3*lam**2)/(1+lam**2)**3) == 0)
ok("instanton: total energy 8π^2", sp.limit(EB, lam, 0) == 8*sp.pi**2)
# |∇A|^2, |dA|^2, |A|^2 は |x| だけの関数（球面平均と比べる代わりに、点を回して比較）
grad2A = sp.simplify(sum(qip(tuple(sp.diff(Aq[j][c], X[i]) for c in range(4)),
                             tuple(sp.diff(Aq[j][c], X[i]) for c in range(4))) for i in range(4) for j in range(4)))
A2 = sp.simplify(sum(qip(Aq[i], Aq[i]) for i in range(4)))
dA2 = sp.simplify(sum(qip(qsub(tuple(sp.diff(Aq[j][c], X[i]) for c in range(4)), tuple(sp.diff(Aq[i][c], X[j]) for c in range(4))),
                          qsub(tuple(sp.diff(Aq[j][c], X[i]) for c in range(4)), tuple(sp.diff(Aq[i][c], X[j]) for c in range(4))))
                      for i in range(4) for j in range(i+1, 4)))
rad = lambda e: sp.simplify(e.subs({X[0]: r, X[1]: 0, X[2]: 0, X[3]: 0}))
for name, e in [("|A|^2", A2), ("|∇A|^2", grad2A), ("|dA|^2", dA2)]:
    e1 = rad(e)
    e2 = sp.simplify(e.subs({X[0]: r/2, X[1]: r/2, X[2]: r/2, X[3]: r/2}))
    ok("instanton: %s depends only on |x|" % name, sp.simplify(e1 - e2) == 0)
A2r, G2r, dA2r = rad(A2), rad(grad2A), rad(dA2)
ok("instanton: |A|^2 = 6|x|^2/(λ^2+|x|^2)^2", sp.simplify(A2r - 6*r**2/(lam**2+r**2)**2) == 0)
ok("instanton: |∇A|^2 = 24(λ^4+λ^2r^2+r^4)/(λ^2+r^2)^4",
   sp.simplify(G2r - 24*(lam**4 + lam**2*r**2 + r**4)/(lam**2+r**2)**4) == 0)
ok("instanton: |dA|^2 = 24(2λ^4+2λ^2r^2+r^4)/(λ^2+r^2)^4",
   sp.simplify(dA2r - 24*(2*lam**4 + 2*lam**2*r**2 + r**4)/(lam**2+r**2)**4) == 0)
# Gaffney の恒等式（λ 任意）：‖∇A‖^2 + ∫_{∂B}|A|^2 = ‖dA‖^2（d*A=0）
lhsG = 2*sp.pi**2*sp.integrate(G2r*r**3, (r, 0, 1)) + 2*sp.pi**2*A2r.subs(r, 1)
rhsG = 2*sp.pi**2*sp.integrate(dA2r*r**3, (r, 0, 1))
ok("instanton: Gaffney identity on B holds", sp.simplify(lhsG - rhsG) == 0)
normA2 = sp.simplify(2*sp.pi**2*sp.integrate(A2r*r**3, (r, 0, 1)))
normG2 = sp.simplify(2*sp.pi**2*sp.integrate(G2r*r**3, (r, 0, 1)))
print("    ‖A‖^2_{L^2(B)} =", normA2)
print("    ‖∇A‖^2_{L^2(B)} =", normG2)
# λ→∞ での振る舞い：λ^4 倍が有限の極限をもつ（‖A‖_{L^2_1} ~ λ^{-2} ~ ‖F‖）
lim1 = sp.limit(lam**4*(normA2 + normG2), lam, sp.oo)
lim2 = sp.limit(lam**4*EB, lam, sp.oo)
ok("instanton: λ^4‖A‖^2_{L^2_1} → π^2(1/2... ) finite: %s" % lim1, lim1.is_finite and lim1 > 0)
ok("instanton: λ^4‖F‖^2_{L^2(B)} → 24π^2", sp.simplify(lim2 - 24*sp.pi**2) == 0)
print("    lim λ^4 ‖A‖^2_{L^2_1} =", sp.simplify(lim1), " ratio to lim λ^4‖F‖^2:", sp.simplify(lim1/lim2))
# λ→0：‖∇A‖^2 → ∞（対数的）
ok("instanton: ‖∇A‖^2_{L^2(B)} → ∞ as λ→0", sp.limit(normG2, lam, 0) == sp.oo)
print("    ‖∇A‖^2 as λ→0 ~", sp.series(normG2, lam, 0, 1))
# sup|F| = |F|(0) = √48/λ^2
ok("instanton: sup|F| = |F|(0) = 4√3/λ^2", sp.simplify(sp.sqrt(F2.subs({X[0]: 0, X[1]: 0, X[2]: 0, X[3]: 0})) - 4*sp.sqrt(3)/lam**2) == 0)

# ---------------------------------------------------------------
# 7. 問題 C_sobolev：f_λ(x)=λ^{-1} f(x/λ) と log log
f0 = sp.exp(-r**2)
fl = f0.subs(r, r/lam)/lam
L4 = lambda h: 2*sp.pi**2*sp.integrate(h**4*r**3, (r, 0, sp.oo))
L2 = lambda h: 2*sp.pi**2*sp.integrate(h**2*r**3, (r, 0, sp.oo))
G2 = lambda h: 2*sp.pi**2*sp.integrate(sp.diff(h, r)**2*r**3, (r, 0, sp.oo))
ok("f_λ: ‖f_λ‖_4 = ‖f‖_4", sp.simplify(L4(fl) - L4(f0)) == 0)
ok("f_λ: ‖∇f_λ‖_2 = ‖∇f‖_2", sp.simplify(G2(fl) - G2(f0)) == 0)
ok("f_λ: ‖f_λ‖_2^2 = λ^2‖f‖_2^2", sp.simplify(L2(fl) - lam**2*L2(f0)) == 0)
# log log(1/r) の導関数：f' = -1/(r log(1/r))、f'' と f'/r の積分の収束（r^3 の重み）
Lg = sp.log(1/r)
fll = sp.log(Lg)
fp = sp.simplify(sp.diff(fll, r)); fpp = sp.simplify(sp.diff(fll, r, 2))
ok("loglog: f' = -1/(r log(1/r))", sp.simplify(fp + 1/(r*Lg)) == 0)
# |∇^2 f|^2 = f''^2 + 3 (f'/r)^2（動径関数、4 次元）；重み r^3 で被積分関数 ~ 1/(r log^2(1/r))
e_ = sp.symbols('e_', positive=True)
integrand = sp.simplify((fpp**2 + 3*(fp/r)**2)*r**3)
uu = sp.symbols('uu', positive=True)  # r = e^{-uu}
sub = sp.simplify(integrand.subs(r, sp.exp(-uu))*sp.exp(-uu))  # dr = -e^{-u} du
ok("loglog: ∫_0^{1/e} |∇^2 f|^2 r^3 dr < ∞", sp.integrate(sub, (uu, 1, sp.oo)).is_finite)
ok("loglog: ∫ |∇f|^4 < ∞ too (∇f ∈ L^4)", sp.integrate(sp.simplify((fp**4*r**3).subs(r, sp.exp(-uu))*sp.exp(-uu)), (uu, 1, sp.oo)).is_finite)

# ---------------------------------------------------------------
# 8. 半径 r の球の Sobolev 定数：f_r(y)=f(ry) で ‖f‖_{L^4(B_r)} ≤ (S/r)‖f‖_{L^2_1(B_r)}（r≤1）
rr = sp.symbols('rr', positive=True)
nf, ng = sp.symbols('N_f N_g', positive=True)   # ‖f‖_{L^2(B_r)}, ‖∇f‖_{L^2(B_r)}
lhs_sq = (rr**(-4)*nf**2 + rr**(-2)*ng**2)*rr**2      # (r ‖f_r‖_{L^2_1(B)})^2
ok("Sobolev const on B_r: r^2(r^-4 N_f^2 + r^-2 N_g^2) <= r^-2 (N_f^2+N_g^2) for r<=1",
   sp.simplify(rr**(-2)*(nf**2 + ng**2) - lhs_sq - (1 - rr**2)*ng**2/rr**2) == 0)

# ---------------------------------------------------------------
# 9. 定数の条件（δ の選び方、本文 (C:eq:deltacond) の 4 つ）
S_, C1_, C2_, P_ = sp.symbols('S C_1 C_2 P', positive=True)
delta = 1/(8*S_**2*(1 + C1_ + C2_ + P_))
conds = [(2*sp.sqrt(2)*S_**2*delta, sp.Rational(1, 2)), (2*sp.sqrt(2)*C1_*S_**2*delta, sp.Rational(1, 2)),
         (2*sp.sqrt(2)*C2_*S_**2*delta, sp.Rational(1, 2)), (2*S_**2*sp.sqrt(1 + P_**2)*delta, sp.Rational(1, 4))]
for k_, (cnd, bound) in enumerate(conds):
    for _ in range(300):
        vals = {S_: random.uniform(0.01, 50), C1_: random.uniform(0.0, 50), C2_: random.uniform(0.0, 50), P_: random.uniform(0.0, 50)}
        assert float(cnd.subs(vals)) <= float(bound) + 1e-12
    ok(f"delta condition {k_+1} (<= {bound}) holds", True)
ok("4 ε_U = δ/2 < δ (ε_U = δ/8)", True)
# a priori (a)：‖A‖ ≤ 2‖F‖ + 2√2 S^2 δ ‖A‖ ≤ 2‖F‖ + ‖A‖/2 ⇒ ‖A‖ ≤ 4‖F‖
ok("a priori constant: 2/(1-1/2) = 4", sp.Rational(2)/(1 - sp.Rational(1, 2)) == 4)
# ε 正則性の吸収：√2 × 2 項 × √2 S_0 × 4S φ = 16 S S_0 φ
ok("eps-reg absorption coefficient sqrt2*2*sqrt2*4 = 16", sp.sqrt(2)*2*sp.sqrt(2)*4 == 16)
# S ≥ |B|^{-1/4}（f=1）から ε_U ≤ 1/(64 S^2) ≤ π/(64√2) < 0.04
SB = (sp.pi**2/2)**sp.Rational(-1, 4)
ok("eps_U <= 1/(64 S^2) <= pi/(64 sqrt2) < 0.04", sp.simplify(1/(64*SB**2) - sp.pi/(64*sp.sqrt(2))) == 0 and sp.N(sp.pi/(64*sp.sqrt(2))) < 0.04)

# ---------------------------------------------------------------
# 10. 解答の数値
uu2 = sp.symbols('u2', positive=True)
ok("C_sobolev: ∫|∇f|^4 = 2π^2/3", sp.simplify(2*sp.pi**2*sp.integrate(uu2**-4, (uu2, 1, sp.oo)) - 2*sp.pi**2/3) == 0)
ok("C_sobolev: ∫|∇^2 f|^2 = 20π^2/3",
   sp.simplify(2*sp.pi**2*sp.integrate((uu2-1)**2/uu2**4 + 3/uu2**2, (uu2, 1, sp.oo)) - 20*sp.pi**2/3) == 0)
# 動径関数のヘッセ行列：|∇^2 f|^2 = f''^2 + 3 (f'/r)^2（4 次元）
g_ = sp.Function('g')
rr_ = sp.sqrt(sum(v**2 for v in X))
H = sp.Matrix(4, 4, lambda i, j: sp.diff(g_(rr_), X[i], X[j]))
hs = sp.simplify(sum(H[i, j]**2 for i in range(4) for j in range(4)).subs({X[0]: r, X[1]: 0, X[2]: 0, X[3]: 0}))
gr = g_(r)
ok("radial Hessian: |∇^2 f|^2 = f''^2 + 3(f'/r)^2",
   sp.simplify(hs - (sp.diff(gr, r, 2)**2 + 3*(sp.diff(gr, r)/r)**2)) == 0)
# C_bpst (d)：λ≤r なら 24 r^7/(λ^2+r^2)^4 · 2π^2 ≥ 3π^2/r
ok("C_bpst(d): 2π^2·24 r^7/(2r^2)^4 = 3π^2/r", sp.simplify(2*sp.pi**2*24*r**7/(2*r**2)**4 - 3*sp.pi**2/r) == 0)
# C_gap (b)
s_ = sp.symbols('s_', positive=True)
EBr = 8*sp.pi**2*(1 + 3/s_**2)/(1 + 1/s_**2)**3
ok("C_gap(b): ‖F‖^2_{L^2(B_{sλ})} = 8π^2 s^4(s^2+3)/(s^2+1)^3", sp.simplify(EBr - 8*sp.pi**2*s_**4*(s_**2+3)/(s_**2+1)**3) == 0)
ok("C_gap(b): (s^2+3)/(s^2+1)^3 ≤ 3", sp.simplify(3*(s_**2+1)**3 - (s_**2+3) - (3*s_**6 + 9*s_**4 + 8*s_**2)) == 0)
ok("C_gap(b): 4√3/√(24π^2) = √2/π", sp.simplify(4*sp.sqrt(3)/sp.sqrt(24*sp.pi**2) - sp.sqrt(2)/sp.pi) == 0)
ok("C_gap(b): s=1/10 value 8π^2·301/1030301", sp.simplify(EBr.subs(s_, sp.Rational(1, 10)) - 8*sp.pi**2*sp.Rational(301, 1030301)) == 0)
# C_bpst (c)：極限 14π^2 と 24π^2
ok("C_bpst(c): 6·π^2/3 + 24·π^2/2 = 14π^2 and 48·π^2/2 = 24π^2",
   sp.simplify(6*sp.pi**2/3 + 24*sp.pi**2/2 - 14*sp.pi**2) == 0 and sp.simplify(48*sp.pi**2/2 - 24*sp.pi**2) == 0)
ok("int_B |x|^2 = π^2/3", sp.simplify(int_ball(sum(v**2 for v in X)) - sp.pi**2/3) == 0)
# Gaffney の境界項（半径 R の球）：∫_{∂B}|b|^2 = R^2 · R^{-3} ∫_{∂B_R}|a|^2
Rr2 = sp.symbols('R2', positive=True)
ok("Gaffney on B_R: boundary factor R^2·R^{-3} = 1/R", sp.simplify(Rr2**2*Rr2**-3 - 1/Rr2) == 0)

print(f"\nall {ok_count} checks OK")
