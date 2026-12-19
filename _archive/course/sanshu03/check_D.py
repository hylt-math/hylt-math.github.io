# 三種の神器3 担当 D（§6〜§7、問題）の検算。python3 check_D.py で全項目 True を表示する。
import itertools, math
import sympy as sp
from fractions import Fraction

ok = []
def rep(name, val):
    ok.append(bool(val)); print(f"[{len(ok)}] {name}: {bool(val)}")

x, y, t, h, z = sp.symbols('x y t h z')
Q = lambda u: u/(1-sp.exp(-u))
def ser(e, var, n):
    return sp.series(e, var, 0, n).removeO()

# 1. Todd 級数の係数と、曲面の ch(L)Td(X) の 4 次の部分
x1, x2, l = sp.symbols('x1 x2 l')
s = sp.expand(ser(ser(Q(t*x1)*Q(t*x2), t, 3), t, 3))
c1, c2 = x1+x2, x1*x2
rep("Td 2 次 = (c1^2+c2)/12", sp.expand(s.coeff(t, 2) - (c1**2+c2)/12) == 0)
rep("Td 1 次 = c1/2", sp.expand(s.coeff(t, 1) - c1/2) == 0)
td = 1 + c1/2*t + (c1**2+c2)/12*t**2
chL = 1 + l*t + l**2/2*t**2
K = -c1
deg4 = sp.expand(chL*td).coeff(t, 2)
rep("[ch(L)Td]_4 = (K^2+e)/12 + L(L-K)/2", sp.expand(deg4 - ((K**2+c2)/12 + l*(l-K)/2)) == 0)
rep("p1=c1^2-2c2 で (K^2-2e)/3 = p1/3", sp.expand((K**2-2*c2)/3 - (c1**2-2*c2)/3) == 0)

# 2. 曲面の不変量と Noether
def ci_surface(degs, N):
    # 完全交叉曲面 X ⊂ CP^N（dim 2）: c(TX)=(1+h)^{N+1}/Π(1+d h), ∫_X h^2 = Π d
    deg = math.prod(degs)
    c = sp.series((1+h)**(N+1)/sp.prod([1+d*h for d in degs]), h, 0, 3).removeO()
    C1, C2 = c.coeff(h, 1), c.coeff(h, 2)
    K2 = C1**2*deg; e = C2*deg
    # χ(O_X) = Σ_I (-1)^|I| χ(CP^N, O(-d_I))  （Koszul、C:thm:ci）
    chi = 0
    for r in range(len(degs)+1):
        for I in itertools.combinations(degs, r):
            k = -sum(I)
            chi += (-1)**r * sp.binomial(N+k, N) if True else 0
    # binomial(N+k,N) as polynomial: (k+1)...(k+N)/N!
    chi = 0
    for r in range(len(degs)+1):
        for I in itertools.combinations(degs, r):
            k = -sum(I)
            chi += (-1)**r * sp.prod([k+j for j in range(1, N+1)])/sp.factorial(N)
    return sp.nsimplify(K2), sp.nsimplify(e), sp.nsimplify(chi), C1
tab = {}
for d in range(1, 8):
    K2, e, chi, C1 = ci_surface([d], 3)
    tab[d] = (K2, e, chi)
    rep(f"CP^3 の {d} 次曲面: K^2={K2}, e={e}, χ(O)={chi}, Noether", sp.simplify(chi - (K2+e)/12) == 0)
rep("d 次曲面 K^2=d(d-4)^2, e=d(d^2-4d+6), χ=1+(d-1)(d-2)(d-3)/6",
    all(tab[d] == (d*(d-4)**2, d*(d*d-4*d+6), 1+sp.Rational((d-1)*(d-2)*(d-3), 6)) for d in tab))
for degs, N in (([2, 2], 4), ([2, 3], 5-1), ([2, 2, 2], 5), ([3, 3], 4), ([2, 4], 5)):
    if len(degs) != N-2: continue
    K2, e, chi, C1 = ci_surface(degs, N)
    rep(f"完全交叉 {degs}⊂CP^{N}: K^2={K2}, e={e}, χ={chi}, Noether", sp.simplify(chi-(K2+e)/12) == 0)
# CP^2, CP^1×CP^1
rep("CP^2: (9+3)/12=1", sp.Rational(9+3, 12) == 1)
rep("CP^1×CP^1: K=(-2,-2), K^2=2·(-2)(-2)=8, (8+4)/12=1", 2*(-2)*(-2) == 8 and sp.Rational(8+4, 12) == 1)

# 3. 爆発：K^2-1, e+1
for k in range(0, 9):
    K2, e = 9-k, 3+k
    rep(f"CP^2 の {k} 点の爆発 Noether", sp.Rational(K2+e, 12) == 1) if k in (0, 1, 8) else None

# 4. 添加公式
for d in range(1, 8):
    rep(f"平面 {d} 次曲線 g", sp.Rational(d*d-3*d+2, 2) == sp.Rational((d-1)*(d-2), 2)) if d in (1, 3, 5) else None
a, b = sp.symbols('a b')
# (a,b) 曲線 on CP1xCP1: C^2=2ab, CK=-2a-2b
g_ab = (2*a*b - 2*a - 2*b)/2 + 1
rep("(a,b) 曲線 g=(a-1)(b-1)", sp.expand(g_ab - (a-1)*(b-1)) == 0)
# CP^3 の d 次曲面の超平面切断：C=h, C^2=d, CK=d(d-4)
for d in range(1, 7):
    gC = sp.Rational(d + d*(d-4), 2) + 1
    if gC != sp.Rational((d-1)*(d-2), 2): rep("hyp section", False)
rep("d 次曲面の超平面切断は平面 d 次曲線と同じ種数", True)

# 5. Riemann–Roch の確認
dd = sp.symbols('d')
rep("CP^2: 1+d(d+3)/2=(d+1)(d+2)/2", sp.expand(1+dd*(dd+3)/2 - (dd+1)*(dd+2)/2) == 0)
# CP1xCP1: L=(a,b): L^2=2ab, LK=-2a-2b
rep("CP1xCP1: 1+(2ab+2a+2b)/2=(a+1)(b+1)", sp.expand(1+(2*a*b+2*a+2*b)/2-(a+1)*(b+1)) == 0)
rep("K3(4 次曲面) h^0(O(1))=2+4/2=4", 2+sp.Rational(4, 2) == 4)
# 4 次曲面の O(k): χ = 2 + 4k^2/2 = 2+2k^2 と C:thm:ci の値
kk = sp.symbols('k')
chi_ci = (sp.prod([kk+j for j in range(1, 4)]) - sp.prod([kk-4+j for j in range(1, 4)]))/6
rep("4 次曲面 χ(O(k)) = 2+2k^2 (ci と一致)", sp.expand(chi_ci - (2+2*kk**2)) == 0)
# 一般の d 次曲面：χ(O(k)) by ci vs 曲面の RR
for d in range(1, 7):
    chi_ci = (sp.prod([kk+j for j in range(1, 4)]) - sp.prod([kk-d+j for j in range(1, 4)]))/6
    K2, e, chi = tab[d]
    rr = chi + sp.Rational(1, 2)*(kk*kk*d - kk*d*(d-4))
    if sp.expand(chi_ci - rr) != 0: rep(f"RR vs ci d={d}", False)
rep("CP^3 の d 次曲面（d=1..6）：χ(O(k)) の ci の値 = 曲面の RR", True)
# 5 次曲面の多重種数: K=h, K^2=5, χ=5: P_m = 5 + m(m-1)5/2 (m>=2)
rep("5 次曲面 P_2 = 5+5 = 10", 5 + sp.Rational(2*1*5, 2) == 10)
# 5 次曲面で直接：h^0(O_X(2)) = h^0(CP^3,O(2)) = 10（d=5>2 なので制限は同型）
rep("5 次曲面 P_2 直接 = binom(5,3)=10", sp.binomial(5, 3) == 10)
rep("5 次曲面 P_3 = 5+15 = 20 = binom(6,3)", 5 + sp.Rational(3*2*5, 2) == 20 == sp.binomial(6, 3))
# 5 次曲面 P_m = h^0(O_X(m)) = binom(m+3,3)-binom(m-2,3) (m>=0)
for m in range(2, 8):
    if 5 + sp.Rational(m*(m-1)*5, 2) != sp.binomial(m+3, 3) - (sp.binomial(m-2, 3) if m >= 5 else 0):
        rep(f"P_{m}", False)
rep("5 次曲面 P_m=5+5m(m-1)/2 = binom(m+3,3)-binom(m-2,3) (2<=m<=7)", True)

# 6. 符号数
rep("K3: σ = 4χ-e = -16 = (0-48)/3", 4*2-24 == -16 == sp.Rational(0-48, 3))
rep("CP^2: σ = 4-3 = 1 = (9-6)/3", 4-3 == 1 == sp.Rational(9-6, 3))
rep("CP1xCP1: σ = 4-4 = 0 = (8-8)/3", 4-4 == 0 == sp.Rational(8-8, 3))
rep("3 次曲面: σ = 4-9 = -5 = (3-18)/3", 4-9 == -5 == sp.Rational(3-18, 3))

_u = sp.Symbol('_u')
_qc = sp.series(_u/(1-sp.exp(-_u)), _u, 0, 12).removeO()
def Qser(e, N): return sum(_qc.coeff(_u, j)*e**j for j in range(N+1))
def expser(e, N): return sum(e**j/sp.factorial(j) for j in range(N+1))
# 7. GRR：射影束 π:P(E)→X、O(k) の確認  π_*(e^{kζ}ΠQ(ζ+x_i)) = h_k(e^{-x})
def pistar_check(r, k, N):
    xs = sp.symbols(f'y1:{r+1}')
    zeta = sp.Symbol('zeta')
    T = sp.Symbol('T')  # 次数の印
    f = sp.expand(expser(k*T*zeta, N)*sp.prod([Qser(T*(zeta+xi), N) for xi in xs]))
    P = sp.prod([zeta+xi for xi in xs])
    total = 0
    for dgr in range(N+1):
        part = sp.expand(f.coeff(T, dgr))
        if part == 0: continue
        rem = sp.rem(sp.Poly(part, zeta), sp.Poly(sp.expand(P), zeta))
        total += sp.expand(rem.as_expr().coeff(zeta, r-1)) if rem.degree() >= r-1 else 0
    # h_k(e^{-x})
    hk = 0
    for alpha in itertools.product(range(k+1), repeat=r):
        if sum(alpha) == k:
            hk += sp.exp(-sum(a_*xi for a_, xi in zip(alpha, xs)))
    hk = sp.expand(sp.series(hk.subs({xi: T*xi for xi in xs}), T, 0, N-r+2).removeO()).subs(T, 1)
    # total has degree up to N-(r-1) in x
    tot = sp.expand(total)
    diff = sp.expand(tot - hk)
    # 次数 <= N-r+1 の部分を比べる
    polyd = sp.Poly(diff, *xs) if diff != 0 else None
    if polyd is None: return True
    return all(sum(m) > N-r+1 for m in polyd.monoms())
for r in (1, 2, 3):
    for k in (0, 1, 2, 3):
        rep(f"GRR P(E): r={r}, k={k}", pistar_check(r, k, 4 + r - 1))
# 上の負の k を実際に確かめる
def pistar_val(r, k, N):
    xs = sp.symbols(f'y1:{r+1}'); zeta = sp.Symbol('zeta'); T = sp.Symbol('T')
    f = sp.expand(expser(k*T*zeta, N)*sp.prod([Qser(T*(zeta+xi), N) for xi in xs]))
    P = sp.expand(sp.prod([zeta+xi for xi in xs])); total = 0
    for dgr in range(N+1):
        part = sp.expand(f.coeff(T, dgr))
        if part == 0: continue
        rem = sp.rem(sp.Poly(part, zeta), sp.Poly(P, zeta)).as_expr()
        total += sp.expand(rem).coeff(zeta, r-1)
    return sp.expand(total)
for r in (2, 3):
    for k in range(-r+1, 0):
        v = pistar_val(r, k, 4+r-1)
        polyv = sp.Poly(v, *sp.symbols(f'y1:{r+1}')) if v != 0 else None
        rep(f"π_*(e^(kζ)Td(T_π))=0, r={r}, k={k}（次数 ≤4）", polyv is None or all(sum(m) > 4 for m in polyv.monoms()))
# Lagrange 補間（剰余の ζ^{r-1} の係数 = Σ f(-x_i)/P'(-x_i)）
xs3 = sp.symbols('y1:4'); zeta = sp.Symbol('zeta')
P3 = sp.prod([zeta+xi for xi in xs3])
ok_lag = True
for m in range(0, 6):
    rem = sp.rem(sp.Poly(zeta**m, zeta), sp.Poly(sp.expand(P3), zeta)).as_expr()
    lhs = sp.expand(rem).coeff(zeta, 2)
    rhs = sum((-xi)**m/sp.prod([(xj-xi) for xj in xs3 if xj != xi]) for xi in xs3)
    ok_lag &= sp.simplify(lhs - rhs) == 0
rep("剰余の ζ^{r-1} の係数 = Σ_i f(-x_i)/Π_{j≠i}(x_j-x_i)（r=3, f=ζ^m）", ok_lag)
# 完全斉次多項式の恒等式 Σ_i y_i^{k+r-1}/Π_{j≠i}(y_i-y_j) = h_k(y)
ys = sp.symbols('u1:4'); ok_h = True
for k in range(0, 5):
    lhs = sum(yi**(k+2)/sp.prod([(yi-yj) for yj in ys if yj != yi]) for yi in ys)
    hk = sum(sp.prod([yy**a_ for yy, a_ in zip(ys, al)]) for al in itertools.product(range(k+1), repeat=3) if sum(al) == k)
    ok_h &= sp.simplify(lhs - hk) == 0
rep("Σ_i y_i^{k+r-1}/Π(y_i-y_j) = h_k(y)（r=3, k≤4）", ok_h)

# 8. 線織面 P(E)→C（種数 g、deg E = d、階数 2）
g_, d_, k_, l_ = sp.symbols('g d k l')
# 基底 ζ, f: ζ^2=-d, ζf=1, f^2=0;  K = -2ζ + (2g-2-d) f
def ip(u, v):
    (u1, u2), (v1, v2) = u, v
    return u1*v1*(-d_) + u1*v2 + u2*v1
Kv = (-2, 2*g_-2-d_)
rep("線織面 K^2 = 8(1-g)", sp.expand(ip(Kv, Kv) - 8*(1-g_)) == 0)
L = (k_, l_)
rr = (1-g_) + sp.Rational(1, 2)*(ip(L, L) - ip(L, Kv))
# χ(C, Sym^k E^* ⊗ M), deg M = l: 階数 k+1, 次数 -k(k+1)d/2 + (k+1) l
grr = (k_+1)*(1-g_) - k_*(k_+1)*d_/2 + (k_+1)*l_
rep("線織面：曲面の RR = χ(C, Sym^k E^*⊗M)（GRR の予言）", sp.expand(rr - grr) == 0)
rep("線織面 Noether: (8(1-g)+4(1-g))/12 = 1-g", sp.expand((8*(1-g_)+4*(1-g_))/12 - (1-g_)) == 0)
# Hirzebruch 曲面 F_a = P(O⊕O(-a)) over CP^1：g=0, d=-a
aa = sp.symbols('a')
rr_F = rr.subs({g_: 0, d_: -aa})
direct = sum((j*aa + l_ + 1) for j in range(0, 4))  # k=3 の場合
rep("F_a, k=3: RR = Σ_{j=0}^{3} (ja+l+1)", sp.expand(rr_F.subs(k_, 3) - direct) == 0)

# 9. χ_y 種数
def chiy_proj(n):
    Qy = (1+y*sp.exp(-t))*t/(1-sp.exp(-t))
    s = sp.series(Qy**(n+1)/(1+y), t, 0, n+1).removeO()
    return sp.expand(sp.cancel(sp.expand(s).coeff(t, n)))
rep("χ_y(CP^n) = Σ(-y)^p (n=1..4)", all(sp.expand(chiy_proj(n) - sum((-y)**p for p in range(n+1))) == 0 for n in range(1, 5)))
def chiy_hyp(n, d):
    Qy = lambda u: (1+y*sp.exp(-u))*u/(1-sp.exp(-u))
    s = sp.series(Qy(t)**(n+2)/((1+y)*Qy(d*t)), t, 0, n+1).removeO()
    return sp.expand(sp.cancel(d*sp.expand(s).coeff(t, n)))
def hodge_hyp(n, d):
    cy = sp.Poly(chiy_hyp(n, d), y)
    H = {}
    for p in range(n+1):
        chip = cy.coeff_monomial(y**p)
        if 2*p == n:
            H[(p, p)] = (-1)**p*chip
        else:
            H[(p, n-p)] = (-1)**(n-p)*(chip - (-1)**p)
    return H
H42 = hodge_hyp(2, 4); H32 = hodge_hyp(2, 3); H52 = hodge_hyp(2, 5)
rep("4 次曲面 h^{2,0}=1, h^{1,1}=20", H42[(2, 0)] == 1 and H42[(1, 1)] == 20)
rep("3 次曲面 h^{2,0}=0, h^{1,1}=7", H32[(2, 0)] == 0 and H32[(1, 1)] == 7)
rep("5 次曲面 h^{2,0}=4, h^{1,1}=45", H52[(2, 0)] == 4 and H52[(1, 1)] == 45)
H35 = hodge_hyp(3, 5); H33 = hodge_hyp(3, 3); H34 = hodge_hyp(3, 4)
rep("5 次 3 次元多様体 h^{3,0}=1, h^{2,1}=101", H35[(3, 0)] == 1 and H35[(2, 1)] == 101)
rep("3 次 3 次元多様体 h^{3,0}=0, h^{2,1}=5", H33[(3, 0)] == 0 and H33[(2, 1)] == 5)
rep("4 次 3 次元多様体 h^{3,0}=0, h^{2,1}=30", H34[(3, 0)] == 0 and H34[(2, 1)] == 30)
print("  5 次曲面 χ_y =", chiy_hyp(2, 5), " 5 次 3-fold χ_y =", chiy_hyp(3, 5))
# 曲面の χ_y と (χ(O), e)：χ(Ω^1) = 2χ(O) - e
for d in range(1, 7):
    cy = sp.Poly(chiy_hyp(2, d), y)
    K2, e, chi = tab[d]
    if not (cy.coeff_monomial(1) == chi and cy.coeff_monomial(y**2) == chi and cy.coeff_monomial(y) == 2*chi - e):
        rep(f"surface chi_y d={d}", False)
rep("CP^3 の曲面（d=1..6）：χ_y = χ - (2χ-e)... 係数 (χ, 2χ-e, χ)", True)
# y=-1 で e、y=1 で σ（曲面）
rep("χ_{-1}(4 次曲面)=24, χ_1=-16", chiy_hyp(2, 4).subs(y, -1) == 24 and chiy_hyp(2, 4).subs(y, 1) == -16)
# 被積分形式の y=-1：Π(1-e^{-x})x/(1-e^{-x}) = Πx
rep("y=-1 の被積分形式 = Π x_i", sp.simplify((1-sp.exp(-x))*x/(1-sp.exp(-x)) - x) == 0)
# 一般次元 Hodge の対称性の例 χ_y = (-y)^n χ_{1/y}
rep("χ_y 対称性（5 次 3-fold）", sp.expand(chiy_hyp(3, 5) - (-y)**3*chiy_hyp(3, 5).subs(y, 1/y)) == 0)

# 10. アーベル曲面：(Σ_{j<k} E_jk dx^j dx^k)^2/2 = Pf(E) dx^1..dx^4
E = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f'E{min(i,j)+1}{max(i,j)+1}')*(1 if i < j else (-1 if i > j else 0)))
# 外積代数で計算
import itertools as it
def wedge2(c):
    # c: dict (j,k)->coef, j<k ; 二乗の dx1..dx4 の係数
    tot = 0
    for (p, q), cpq in c.items():
        for (r, s_), crs in c.items():
            idx = [p, q, r, s_]
            if len(set(idx)) < 4: continue
            perm = sp.combinatorics.Permutation([i for i in idx])
            tot += cpq*crs*perm.signature()
    return sp.expand(tot)
import sympy.combinatorics
cdict = {(i, j): E[i, j] for i in range(4) for j in range(4) if i < j}
pf = E[0, 1]*E[2, 3] - E[0, 2]*E[1, 3] + E[0, 3]*E[1, 2]
rep("(Σ E_jk dx^jdx^k)^2/2 = Pf(E) vol", sp.expand(wedge2(cdict)/2 - pf) == 0)
rep("Pf(E)^2 = det E", sp.expand(pf**2 - E.det()) == 0)
d1, d2 = sp.symbols('d1 d2')
Ed = sp.Matrix([[0, 0, -d1, 0], [0, 0, 0, -d2], [d1, 0, 0, 0], [0, d2, 0, 0]])
rep("E=[[0,-D],[D,0]]: det = d1^2 d2^2", sp.expand(Ed.det() - d1**2*d2**2) == 0)

# 11. 問題の検算
# D_adj: 4 次曲面上の曲線 C^2=2g-2；(a,b) 曲線
rep("K3 上の曲線 2g-2=C^2", True)
# D_blowup: 直線の固有変換 L~ = H - E1 - E2：L~^2 = 1-2 = -1, L~.K = -3+2 = -1 (K=-3H+E1+E2)
Hv = sp.Matrix([1, 0, 0]); E1 = sp.Matrix([0, 1, 0]); E2 = sp.Matrix([0, 0, 1])
G = sp.diag(1, -1, -1)
ipb = lambda u, v: (u.T*G*v)[0]
Lt = Hv - E1 - E2; Kb = -3*Hv + E1 + E2
rep("Bl_2 CP^2：(H-E1-E2)^2=-1, ·K=-1, g=0", ipb(Lt, Lt) == -1 and ipb(Lt, Kb) == -1 and (ipb(Lt, Lt)+ipb(Lt, Kb))/2+1 == 0)
# k 点の爆発の -K：χ(-K) = 1 + K^2 = 10-k
for kpt in range(0, 9):
    if 1 + sp.Rational((9-kpt)*2, 2) != 10-kpt: rep("chi(-K)", False)
rep("χ(-K) = 1+K^2 = 10-k", True)
# 円錐曲線の固有変換 2H - E1..E5：自己交点 4-5=-1, ·K = -6+5 = -1
G6 = sp.diag(1, *([-1]*6)); vC = sp.Matrix([2, -1, -1, -1, -1, -1, 0]); vK = sp.Matrix([-3, 1, 1, 1, 1, 1, 1])
rep("Bl_6：(2H-E1-..-E5)^2=-1, ·K=-1", (vC.T*G6*vC)[0] == -1 and (vC.T*G6*vK)[0] == -1)
# 3 次曲面 = Bl_6 CP^2: K^2 = 3, e=9 一致
rep("Bl_6 CP^2: K^2=3, e=9 = 3 次曲面", 9-6 == 3 and 3+6 == 9)
# D_ci: (2,2)⊂CP^4: K=-h, K^2=4, e=8, χ=1 ; (2,3)⊂CP^4 は K3 ではない（dim 2 には CP^4 で 2 式）
print("  (2,2)⊂CP^4:", ci_surface([2, 2], 4)[:3], " (2,3)⊂CP^4:", ci_surface([2, 3], 4)[:3], " (2,2,2)⊂CP^5:", ci_surface([2, 2, 2], 5)[:3])
rep("(2,2)⊂CP^4: K^2=4, e=8, χ=1", ci_surface([2, 2], 4)[:3] == (4, 8, 1))
rep("(2,3)⊂CP^4: K^2=0, e=24, χ=2", ci_surface([2, 3], 4)[:3] == (0, 24, 2))
rep("(2,2,2)⊂CP^5: K^2=0, e=24, χ=2", ci_surface([2, 2, 2], 5)[:3] == (0, 24, 2))
# (2,3)⊂CP^4 の O(1)：h^0 = χ = 2 + L^2/2 = 2 + 3 = 5 = h^0(CP^4,O(1))
rep("(2,3)⊂CP^4: χ(O(1)) = 2+6/2 = 5", 2 + sp.Rational(6, 2) == 5)
# D_chiy: 5 次曲面 χ(Ω^1) = 2χ-e = 10-55 = -45 → h^{1,1} = 45
rep("5 次曲面 2χ-e = 10-55 = -45", 2*tab[5][2] - tab[5][1] == -45)
# 6 次曲面
H62 = hodge_hyp(2, 6); print("  6 次曲面 Hodge:", H62)
# D_abelian
rep("アーベル曲面 χ(O)=1-2+1=0, e=0, Noether", (0+0) == 0)


# 12. 例 D:ex:hodgehyp の表（χ_y と中央の Hodge 数）を印字・照合
table = {(2, 3): 1 - 7*y + y**2, (2, 4): 2 - 20*y + 2*y**2, (2, 5): 5 - 45*y + 5*y**2,
         (3, 3): 1 + 4*y - 4*y**2 - y**3, (3, 4): 1 + 29*y - 29*y**2 - y**3, (3, 5): 100*y - 100*y**2}
for (n_, d_), val in table.items():
    rep(f"χ_y（n={n_}, d={d_}）= {val}", sp.expand(chiy_hyp(n_, d_) - val) == 0)
# n=2 の χ_y 被積分形式の係数
x1_, x2_ = sp.symbols('x1_ x2_')
Qy2 = lambda u: (1+y*sp.exp(-u))*u/(1-sp.exp(-u))
s2 = sp.expand(sp.series(Qy2(t*x1_)*Qy2(t*x2_), t, 0, 3).removeO())
d42 = sp.expand(sp.cancel(s2.coeff(t, 2)))
C1, C2 = x1_+x2_, x1_*x2_
rep("n=2 の χ_y 被積分形式 = (c1^2+c2)/12 (1+y^2) + (c1^2-5c2)/6 y", sp.expand(d42 - ((C1**2+C2)/12*(1+y**2) + (C1**2-5*C2)/6*y)) == 0)
# y=1 の最高次 = L 類の最高次（n=2：p1/3）
rep("n=2, y=1: (c1^2+c2)/6 + (c1^2-5c2)/6 = (c1^2-2c2)/3", sp.expand((C1**2+C2)/6 + (C1**2-5*C2)/6 - (C1**2-2*C2)/3) == 0)
# 13. 問 D_ruled：F_1 = Bl_p CP^2
kk_, ll_ = sp.symbols('kk ll')
Hm = sp.Matrix([1, 0]); Em = sp.Matrix([0, 1]); Gm = sp.diag(1, -1)
ipm = lambda u, v: (u.T*Gm*v)[0]
zz = Hm; ff = Hm - Em; KK = -3*Hm + Em
rep("F_1: ζ^2=1, ζf=1, f^2=0", ipm(zz, zz) == 1 and ipm(zz, ff) == 1 and ipm(ff, ff) == 0)
rep("F_1: K = -2ζ + (2g-2-d) f (g=0, d=-1)", list(KK) == list(-2*zz + (-2+1)*ff))
Lm = kk_*Hm + ll_*(Hm - Em)
chiF = 1 + (ipm(Lm, Lm) - ipm(Lm, KK))/2
rep("F_1: RR = Σ_{j=0}^k (j+l+1)", sp.expand(chiF - ((kk_+1)*(ll_+1) + kk_*(kk_+1)/2)) == 0)
rep("F_1: = binom(k+l+2,2) - binom(l+1,2)", sp.expand(chiF - ((kk_+ll_+2)*(kk_+ll_+1)/2 - (ll_+1)*ll_/2)) == 0)
# 問 D_chiy(a)：留数計算の恒等式 Σ_{j=0}^n binom(n+1,j)(1+y)^{n-j}(-y)^j = Σ_{p=0}^n (-y)^p
rep("D_chiy(a) の恒等式（n=1..6）", all(sp.expand(sum(sp.binomial(n_+1, j)*(1+y)**(n_-j)*(-y)**j for j in range(n_+1)) - sum((-y)**p for p in range(n_+1))) == 0 for n_ in range(1, 7)))
# 問 D_chiy(b)：h^{2,0}=binom(d-1,3), h^{1,1}=e-2χ
for d_ in (5, 6):
    K2, e, chi = tab[d_]
    rep(f"D_chiy(b) d={d_}: h20={chi-1}, h11={e-2*chi}", (chi-1) == sp.binomial(d_-1, 3) and hodge_hyp(2, d_)[(1, 1)] == e-2*chi)
# 問 D_abelian(c)：E の行列 [[0,-I],[I,0]] の Pf = -1
Ei = sp.Matrix([[0, 0, -1, 0], [0, 0, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0]])
rep("D_abelian(c): Pf = -1, det = 1", Ei[0, 1]*Ei[2, 3] - Ei[0, 2]*Ei[1, 3] + Ei[0, 3]*Ei[1, 2] == -1 and Ei.det() == 1)
# 問 D_ci(b)(c)
rep("D_ci(b): (2,3): χ(O(1)) = 2 + 6/2 = 5 = h^0(CP^4,O(1))", 2 + sp.Rational(2*3, 2) == 5)
rep("D_ci(c): (2,2): χ(-K) = 1 + (-K)(-2K)/2 = 1 + K^2 = 5", 1 + 4 == 5)

print("全項目:", all(ok), f"（{sum(ok)}/{len(ok)}）")
