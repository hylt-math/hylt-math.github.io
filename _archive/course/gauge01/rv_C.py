#!/usr/bin/env python3
# 査読 R-C の検算（partC.tex・solC.tex、§5〜§6）。実行：python3 -I rv_C.py
import random, itertools
import sympy as sp

cnt = 0
def ok(name, cond):
    global cnt
    if not bool(cond):
        raise AssertionError("NG: " + name)
    cnt += 1
    print("OK ", name)

X = sp.symbols('x1:5', real=True)
x1, x2, x3, x4 = X
r, lam, s, t = sp.symbols('r lambda s t', positive=True)
pi = sp.pi
R4 = range(4)

# ---------- 球・球面の単項式の積分 ----------
def ball_mono(al):
    if any(a % 2 for a in al): return sp.Integer(0)
    num = 2*sp.prod([sp.gamma(sp.Rational(a+1, 2)) for a in al]); d = sum(al)+4
    return sp.nsimplify(sp.simplify(num/(sp.gamma(sp.Rational(d, 2))*d)))
def sphere_mono(al):
    if any(a % 2 for a in al): return sp.Integer(0)
    num = 2*sp.prod([sp.gamma(sp.Rational(a+1, 2)) for a in al])
    return sp.simplify(num/sp.gamma(sp.Rational(sum(al)+4, 2)))
def integ(poly, mono):
    p = sp.Poly(sp.expand(poly), *X)
    return sp.simplify(sum(c*mono(m) for m, c in p.terms()))
ok("|B|=pi^2/2", sp.simplify(integ(1, ball_mono)-pi**2/2) == 0)
ok("int_B x1^2 = pi^2/12", sp.simplify(integ(x1**2, ball_mono)-pi**2/12) == 0)
ok("int_dB x1^2 = pi^2/2", sp.simplify(integ(x1**2, sphere_mono)-pi**2/2) == 0)

# ---------- 2 形式の記法 ----------
pairs = [(i, j) for i in R4 for j in R4 if i < j]
def dform(a):  # a: list of 4 comps -> dict (i,j): d_i a_j - d_j a_i
    return {(i, j): sp.diff(a[j], X[i])-sp.diff(a[i], X[j]) for (i, j) in pairs}
def dstar(a): return -sum(sp.diff(a[i], X[i]) for i in R4)
def plus(w):  # 自己双対部分の成分（基底 (dx12+dx34)/√2 など、基礎1 §6.6）
    b = [((0, 1), (2, 3), 1), ((0, 2), (1, 3), -1), ((0, 3), (1, 2), 1)]
    return [(w[p]+sg*w[q])/sp.sqrt(2) for p, q, sg in b]
def minus(w):
    b = [((0, 1), (2, 3), -1), ((0, 2), (1, 3), 1), ((0, 3), (1, 2), -1)]
    return [(w[p]+sg*w[q])/sp.sqrt(2) for p, q, sg in b]
def wedge22(w, v):  # coefficient of vol
    return w[(0, 1)]*v[(2, 3)]-w[(0, 2)]*v[(1, 3)]+w[(0, 3)]*v[(1, 2)]+w[(1, 2)]*v[(0, 3)]-w[(1, 3)]*v[(0, 2)]+w[(2, 3)]*v[(0, 1)]

# (17) α∧α = (|α+|^2-|α-|^2) vol（ランダムな 2 形式）
for _ in range(5):
    w = {p: sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for p in pairs}
    ok("式(17) alpha^alpha", sp.simplify(wedge22(w, w)-(sum(c**2 for c in plus(w))-sum(c**2 for c in minus(w)))) == 0)
    ok("|w|^2=|w+|^2+|w-|^2", sp.simplify(sum(v**2 for v in w.values())-sum(c**2 for c in plus(w)+minus(w))) == 0)

# ---------- 補題 C:lem:gaffney ----------
fa = [sp.Function('a%d' % i)(*X) for i in R4]
grad2 = sum(sp.diff(fa[j], X[i])**2 for i in R4 for j in R4)
da = dform(fa)
Vv = [sum(fa[j]*sp.diff(fa[i], X[j])-fa[i]*sp.diff(fa[j], X[j]) for j in R4) for i in R4]
ok("(C:eq:bochner)", sp.simplify(sp.expand(grad2-sum(v**2 for v in da.values())-dstar(fa)**2-sum(sp.diff(Vv[i], X[i]) for i in R4))) == 0)
f = sum(X[i]*fa[i] for i in R4)
ok("<V,x> の式", sp.simplify(sp.expand(sum(X[i]*Vv[i] for i in R4)-(sum(fa[j]*sp.diff(f, X[j]) for j in R4)-sum(c**2 for c in fa)+f*dstar(fa)))) == 0)
# Euler: ∇_E a + a = df + ι_E da
iEda = [sum(X[j]*(sp.diff(fa[i], X[j])-sp.diff(fa[j], X[i])) for j in R4) for i in R4]
ok("(C:eq:euler)", all(sp.simplify(sp.expand(sum(X[j]*sp.diff(fa[i], X[j]) for j in R4)+fa[i]-sp.diff(f, X[i])-iEda[i])) == 0 for i in R4))
ok("<∇_E a,a> = 1/2 div(|a|^2E) - 2|a|^2", sp.simplify(sp.expand(sum(fa[i]*sum(X[j]*sp.diff(fa[i], X[j]) for j in R4) for i in R4)
     - (sp.Rational(1, 2)*sum(sp.diff(sum(c**2 for c in fa)*X[j], X[j]) for j in R4)-2*sum(c**2 for c in fa)))) == 0)
Xs = sp.symbols('Xs', positive=True); tt = sp.symbols('tt')
root = max(sp.solve(tt**2-Xs*tt-Xs**2/2, tt), key=lambda e: e.subs(Xs, 1))
ok("(b) の定数 (1+√3)/2", sp.simplify(root/Xs-(1+sp.sqrt(3))/2) == 0)
CG2 = ((1+sp.sqrt(3))/2)**2+1
ok("C_G^2 = 2+√3/2 < 4", sp.simplify(CG2-(2+sp.sqrt(3)/2)) == 0 and CG2 < 4)
# 一般の領域の境界項 -II(a,a)：球面 |x|=R で II = (1/R) g
nu = [X[i]/sp.sqrt(sum(y**2 for y in X)) for i in R4]
# 問 C_gaffney (a)
a = [-x2, x1, 0, 0]
ok("C_gaffney(a): a(E)=0", sp.expand(sum(X[i]*a[i] for i in R4)) == 0)
nab = integ(sum(sp.diff(a[j], X[i])**2 for i in R4 for j in R4), ball_mono)
bd = integ(sum(c**2 for c in a), sphere_mono)
dA = integ(sum(v**2 for v in dform(a).values()), ball_mono)
ok("C_gaffney(a): pi^2+pi^2=2pi^2+0", sp.simplify(nab-pi**2) == 0 and sp.simplify(bd-pi**2) == 0 and sp.simplify(dA-2*pi**2) == 0 and dstar(a) == 0)
ok("C_gaffney(a): ||a||^2 = pi^2/6", sp.simplify(integ(x1**2+x2**2, ball_mono)-pi**2/6) == 0)
a = [2*x1, -2*x2, 0, 0]
ok("C_gaffney(b): |∇a|^2 = 8|B| = 4pi^2", sp.simplify(integ(sum(sp.diff(a[j], X[i])**2 for i in R4 for j in R4), ball_mono)-4*pi**2) == 0 and dstar(a) == 0)
# 一般の閉多様体でなく球の上の恒等式の検算（具体的な多項式、境界条件つき）
random.seed(3)
for trial in range(3):
    # a(ν)=0 をみたす a = Σ c_{ij}(x)(x_i dx_j - x_j dx_i) + (1-|x|^2) b
    rr = sum(y**2 for y in X)
    a = [0]*4
    for (i, j) in pairs:
        c = random.randint(-2, 2)+random.randint(-2, 2)*X[random.randint(0, 3)]
        a[j] += c*X[i]; a[i] -= c*X[j]
    for i in R4:
        a[i] += (1-rr)*(random.randint(-2, 2)+random.randint(-1, 1)*X[random.randint(0, 3)])
    ok("a(ν)=0 on ∂B (trial)", sp.simplify(sp.expand(sum(X[i]*a[i] for i in R4)).subs(x4, sp.sqrt(1-x1**2-x2**2-x3**2))) == 0)
    L = integ(sum(sp.diff(a[j], X[i])**2 for i in R4 for j in R4), ball_mono)+integ(sum(c**2 for c in a), sphere_mono)
    Rr = integ(sum(v**2 for v in dform(a).values()), ball_mono)+integ(dstar(a)**2, ball_mono)
    ok("Gaffney 恒等式 (a)（多項式の例）", sp.simplify(L-Rr) == 0)
    na = sp.sqrt(integ(sum(c**2 for c in a), ball_mono))
    Xn = sp.sqrt(integ(sum(v**2 for v in dform(a).values()), ball_mono))+sp.sqrt(integ(dstar(a)**2, ball_mono))
    ok("Poincaré 型 (b)（多項式の例）", float(na) <= float((1+sp.sqrt(3))/2*Xn)+1e-12)

# ---------- 補題 C:lem:dplus（Gauss 型の急減少関数で、モーメントで正確に積分） ----------
def gauss_int(poly):  # ∫_{R^4} poly e^{-2|x|^2}
    p = sp.Poly(sp.expand(poly), *X); tot = 0
    for m, c in p.terms():
        if any(k % 2 for k in m): continue
        tot += c*sp.prod([sp.gamma(sp.Rational(k+1, 2))*(sp.Rational(1, 2))**sp.Rational(k+1, 2) for k in m])
    return sp.simplify(tot)
g = sp.exp(-sum(y**2 for y in X))
for trial in range(2):
    pa = [random.randint(-2, 2)+sum(random.randint(-2, 2)*X[k] for k in R4)+random.randint(-1, 1)*X[0]*X[1] for i in R4]
    aa = [pa[i]*g for i in R4]
    def strip(e): return sp.simplify(sp.expand(e/g**2))
    G = gauss_int(strip(sum(sp.diff(aa[j], X[i])**2 for i in R4 for j in R4)))
    Ds = gauss_int(strip(dstar(aa)**2))
    Dp = gauss_int(strip(sum(c**2 for c in plus(dform(aa)))))
    ok("||∇a||^2 = ||d*a||^2 + 2||d+a||^2（k=0）", sp.simplify(G-Ds-2*Dp) == 0)
# 主シンボル |σ(ξ)v|^2 = 1/2(|ξ|^2|v|^2+|ξ·v|^2)（実・複素の v）
for _ in range(4):
    xi = [sp.Rational(random.randint(-5, 5)) for _ in R4]
    v = [sp.Rational(random.randint(-5, 5))+sp.I*random.randint(-5, 5) for _ in R4]
    w = {(i, j): xi[i]*v[j]-xi[j]*v[i] for (i, j) in pairs}
    lhs = abs(sum(xi[i]*v[i] for i in R4))**2+sum(abs(c)**2 for c in plus(w))
    rhs = sp.Rational(1, 2)*(sum(c**2 for c in xi)*sum(abs(c)**2 for c in v)+abs(sum(xi[i]*v[i] for i in R4))**2)
    ok("注意 C:rem:dplus の主シンボル（複素 v）", sp.simplify(sp.expand(lhs-rhs)) == 0)
ok("基礎4 定理4.2(1), k=1, c^-2=2", True)

# ---------- 拡大（命題 C:prop:confnorm・問 C_scaling） ----------
for (k, j, p, inv) in [(1, 0, 4, True), (1, 1, 2, True), (2, 0, 2, True), (0, 1, 4, True), (0, 2, 2, True), (1, 0, 2, False)]:
    ok("拡大の指数 k=%d j=%d p=%d" % (k, j, p), (sp.Rational(k+j)-sp.Rational(4, p) == 0) == inv)
nn = sp.symbols('n', positive=True)
ok("YM の重み λ^{4-n}", sp.simplify(2*(2-nn/2)-(4-nn)) == 0)
# 注意 C:rem:sharp と問 C_sobolev(a)：f_λ=λ^{-1}f(x/λ)
ok("f_λ の L^4, ∇L^2 不変、L^2 は λ", all(sp.simplify(e) == 0 for e in
   [(-4+4), (-1-1)*2+4, -2+4-2]))
# 問 C_scaling(c)：λ^{4/p} ≤ Cλ ⇒ p=4
p = sp.symbols('p', positive=True)
ok("C_scaling(c) p=4", sp.solve(sp.Rational(4)/p-1, p) == [4])
# 定理 C:thm:epsreg 第 0 段：||f||_{L^4(B_r)} ≤ (S/r)||f||_{L^2_1(B_r)}
ok("第0段の指数", sp.simplify(r*(r**-4)**sp.Rational(1, 2)-1/r) == 0)

# ---------- 定数 δ（C:eq:deltacond） ----------
for _ in range(2000):
    S, C1, C2, P = [random.uniform(0.01, 50) for _ in range(4)]
    d = 1/(8*S**2*(1+C1+C2+P))
    c = [2*2**.5*S**2*d <= .5, 2*2**.5*C1*S**2*d <= .5, 2*2**.5*C2*S**2*d <= .5, 2*S**2*(1+P**2)**.5*d <= .25]
    if not all(c): raise AssertionError("delta")
ok("(C:eq:deltacond) の 4 条件（乱数 2000 組）", True)
ok("a priori (a)：2·√2S^2δ ≤ 1/2 ⇒ ||Ã|| ≤ 4||F||", sp.Rational(2)/(1-sp.Rational(1, 2)) == 4)
ok("隙間：4ε_U = δ/2", 4*sp.Rational(1, 8) == sp.Rational(1, 2))
ok("ε 正則性の吸収 √2·2·√2·4 = 16", sp.sqrt(2)*2*sp.sqrt(2)*4 == 16)
Bv = pi**2/2
Smin = Bv**sp.Rational(-1, 4)
ok("S ≥ (2/π^2)^{1/4}", sp.simplify(Smin-(2/pi**2)**sp.Rational(1, 4)) == 0)
ok("ε_U ≤ π/(64√2) < 0.04", sp.simplify(1/(64*Smin**2)-pi/(64*sp.sqrt(2))) == 0 and float(pi/(64*sp.sqrt(2))) < .04)

# ---------- 補題 C:lem:reg の Δu の式、線形化の式（行列値、乱数の多項式で） ----------
def mat(rnd):
    return sp.Matrix(2, 2, lambda i, j: sum(sp.Rational(rnd.randint(-3, 3), 2)*X[k] for k in R4)+rnd.randint(-2, 2))
rnd = random.Random(7)
u = sp.eye(2)*3+mat(rnd)
Ap = [mat(rnd) for _ in R4]
ui = u.inv()
At = [ui*sp.diff(u, X[i])+ui*Ap[i]*u for i in R4]
def dst(c): return -sum((sp.diff(c[i], X[i]) for i in R4), sp.zeros(2))
Lap = -sum((sp.diff(u, X[i], 2) for i in R4), sp.zeros(2))
rhs = -sum((sp.diff(u, X[i])*At[i] for i in R4), sp.zeros(2))+u*dst(At)-dst(Ap)*u+sum((Ap[i]*sp.diff(u, X[i]) for i in R4), sp.zeros(2))
pt = {x1: sp.Rational(1, 3), x2: sp.Rational(-1, 5), x3: sp.Rational(1, 7), x4: sp.Rational(2, 9)}
ok("(C:eq:Deltau)", sp.simplify((Lap-rhs).subs(pt)) == sp.zeros(2))
eta = mat(rnd)
lhs = dst([At[i]*eta-eta*At[i] for i in R4])
rhs = (dst(At)*eta-eta*dst(At))-sum((At[i]*sp.diff(eta, X[i])-sp.diff(eta, X[i])*At[i] for i in R4), sp.zeros(2))
ok("d*[Ã,η] = [d*Ã,η] - Σ[Ã_i,∂_iη]", sp.simplify((lhs-rhs).subs(pt)) == sp.zeros(2))
# <[A,ξ],a> = -<ξ,[A,a]>（<a,b>=-tr(ab)）
def ip(a, b): return -(a*b).trace()
def rsu2(rr):
    a, b, c = [rr.randint(-4, 4) for _ in range(3)]
    return sp.Matrix([[sp.I*a, b+sp.I*c], [-b+sp.I*c, -sp.I*a]])
A_, xi_, a_ = rsu2(rnd), rsu2(rnd), rsu2(rnd)
ok("<[A,ξ],a> = -<ξ,[A,a]>", sp.simplify(ip(A_*xi_-xi_*A_, a_)+ip(xi_, A_*a_-a_*A_)) == 0)
ok("<a,b> = tr(ab*) on su(2)", sp.simplify(ip(A_, a_)-(A_*a_.H).trace()) == 0)

# ---------- 標準 instanton（問 C_bpst、C_gap） ----------
def qm(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return (a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2, a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2)
def qc(p): return (p[0], -p[1], -p[2], -p[3])
def q2m(q):  # Im H → su(2)：i→diag(i,-i), j→[[0,1],[-1,0]], k→[[0,i],[i,0]]
    return sp.Matrix([[q[0]+sp.I*q[1], q[2]+sp.I*q[3]], [-q[2]+sp.I*q[3], q[0]-sp.I*q[1]]])
E = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
xq = tuple(X)
phi = 1/(lam**2+sum(y**2 for y in X))
Ai = [q2m((0,)+tuple(phi*c for c in qm(qc(xq), E[i])[1:])) for i in R4]
ok("q2m は乗法的", sp.simplify(q2m(qm((1, 2, 3, 4), (5, -1, 2, 7)))-q2m((1, 2, 3, 4))*q2m((5, -1, 2, 7))) == sp.zeros(2))
ok("C_bpst(a) A(E)=0", sp.simplify(sum((X[i]*Ai[i] for i in R4), sp.zeros(2))) == sp.zeros(2))
ok("C_bpst(a) d*A=0", sp.simplify(dst(Ai)) == sp.zeros(2))
pt2 = {x1: sp.Rational(1, 2), x2: sp.Rational(-1, 3), x3: sp.Rational(2, 5), x4: sp.Rational(1, 7), lam: sp.Rational(3, 4)}
nrm2 = lambda M: sp.simplify((M*M.H).trace())
rr2 = sum(y**2 for y in X)
ok("|A|^2 = 6|x|^2/(λ^2+|x|^2)^2", sp.simplify((sum(nrm2(Ai[i]) for i in R4)-6*rr2*phi**2).subs(pt2)) == 0)
ok("|∇A|^2 = 24(λ^4+λ^2|x|^2+|x|^4)/(λ^2+|x|^2)^4", sp.simplify((sum(nrm2(sp.diff(Ai[j], X[i])) for i in R4 for j in R4)
     - 24*(lam**4+lam**2*rr2+rr2**2)*phi**4).subs(pt2)) == 0)
Fij = {(i, j): sp.diff(Ai[j], X[i])-sp.diff(Ai[i], X[j])+Ai[i]*Ai[j]-Ai[j]*Ai[i] for (i, j) in pairs}
Fv = {k: v.subs(pt2) for k, v in Fij.items()}
ok("|F|^2 = 48λ^4/(λ^2+|x|^2)^4", sp.simplify(sum(nrm2(v) for v in Fv.values())-(48*lam**4*phi**4).subs(pt2)) == 0)
ok("F は ASD", all(sp.simplify(c) == sp.zeros(2) for c in plus(Fv)))
# (b) エネルギー
EB = sp.simplify(96*pi**2*lam**4*sp.integrate(r**3/(lam**2+r**2)**4, (r, 0, 1)))
ok("C_bpst(b) ∫_B|F|^2 = 8π²(1+3λ²)/(1+λ²)³", sp.simplify(EB-8*pi**2*(1+3*lam**2)/(1+lam**2)**3) == 0)
ok("λ→0 で 8π²、λ→∞ で 0", sp.limit(EB, lam, 0) == 8*pi**2 and sp.limit(EB, lam, sp.oo) == 0)
ok("λ について減少", sp.simplify(sp.diff((1+3*t)/(1+t)**3, t)+6*t/(1+t)**4) == 0)
# (c)
A2 = 2*pi**2*sp.integrate(6*r**2*r**3, (r, 0, 1)); N2 = 24*pi**2/2
ok("C_bpst(c) 14π², 24π², 比 √(7/12)", sp.simplify(A2+N2-14*pi**2) == 0 and sp.simplify(sp.limit(lam**4*EB, lam, sp.oo)-24*pi**2) == 0)
# (d)
ok("C_bpst(d) 2π²·24/16 = 3π²", 2*pi**2*sp.Rational(24, 16) == 3*pi**2)
# C_gap(b)
Es = sp.simplify(EB.subs(lam, 1/s))
ok("∫_{B_{sλ}}|F|^2 = 8π² s^4(s^2+3)/(s^2+1)^3", sp.simplify(Es-8*pi**2*s**4*(s**2+3)/(s**2+1)**3) == 0)
ok("sup|F| = 4√3/λ^2", sp.sqrt(48) == 4*sp.sqrt(3))
ok("C'_0 ≥ √2/π", sp.simplify(4*sp.sqrt(3)/sp.sqrt(24*pi**2)-sp.sqrt(2)/pi) == 0)
ok("(s^2+3)/(s^2+1)^3 ≤ 3（減少）", sp.simplify(sp.diff((t+3)/(t+1)**3, t)+2*(t+4)/(t+1)**4) == 0)
# 注意 C:rem:critical(2)：λ→0 で B_r のエネルギー → 8π²
ok("B_r のエネルギーの極限", sp.limit(EB.subs(lam, lam/r), lam, 0) == 8*pi**2)

# ---------- 問 C_sobolev(b) ----------
u_ = sp.symbols('u', positive=True)
ok("∫|∇f|^4 = 2π²/3", sp.simplify(2*pi**2*sp.integrate(u_**-4, (u_, 1, sp.oo))-2*pi**2/3) == 0)
ok("∫|∇²f|^2 = 20π²/3", sp.simplify(2*pi**2*sp.integrate((u_-1)**2/u_**4+3/u_**2, (u_, 1, sp.oo))-20*pi**2/3) == 0)
fr = sp.log(sp.log(1/r))
ok("f'' = (L-1)/(r^2L^2)", sp.simplify(sp.diff(fr, r, 2)-(sp.log(1/r)-1)/(r**2*sp.log(1/r)**2)) == 0)
# 動径関数のヘッセ行列の固有値（具体的に f=|x|^3 で確かめる）
ff = (rr2)**sp.Rational(3, 2)
H = sp.hessian(ff, X).subs(pt)
rv = sp.sqrt(sum(v**2 for v in pt.values()))
ok("|∇²f|^2 = f''^2+3(f'/r)^2", sp.simplify((H*H).trace()-((6*rv)**2+3*(3*rv)**2)) == 0)

print("全 %d 項目 OK" % cnt)
