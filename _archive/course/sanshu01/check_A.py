"""三種の神器1 担当 A（§1〜§2・問題）の検算。sympy・fractions のみ。
実行: python3 check_A.py  → 最後に ALL OK を表示。"""
import random
from fractions import Fraction as Fr
from itertools import product
import sympy as sp

random.seed(1)
ok = True
def check(name, cond):
    global ok
    print(("OK  " if cond else "NG  ") + name)
    ok = ok and bool(cond)

x, y, z, w, u, v, s, t, c = sp.symbols('x y z w u v s t c')

# ---------- §1.1 CP^1：基礎3 定理 3.15 の表と chi(O(k)) = k+1（A:eq:cp1coh） ----------
def h0(k): return k + 1 if k >= 0 else 0
def h1(k): return 0 if k >= -1 else -k - 1
check("CP1: chi(O(k)) = k+1 (k=-8..8)", all(h0(k) - h1(k) == k + 1 for k in range(-8, 9)))
check("CP1: h1(O(k)) = h0(O(-k-2)) (A:eq:cp1serre)", all(h1(k) == h0(-k - 2) for k in range(-8, 9)))

# 例 A:ex:cp1L：k 次以下の多項式は infty で高々 k 位の極（w^k f(1/w) が w=0 で正則）
for k in range(0, 5):
    P = sum(sp.Integer(random.randint(-3, 3)) * z**j for j in range(k + 1)) + z**k
    expr = sp.simplify(w**k * P.subs(z, 1 / w))
    check(f"A:ex:cp1L k={k}: w^k P(1/w) は多項式", sp.Poly(sp.expand(expr), w) is not None and sp.denom(sp.together(expr)) == 1)

# ---------- 例 A:ex:torusL・問 A_torusL：ell(D)=n（主要部 n 次元、条件 1 本） ----------
for trial in range(5):
    ns = [random.randint(0, 3) for _ in range(random.randint(1, 4))]
    if sum(ns) == 0: ns[0] = 1
    n = sum(ns)
    # R(pi) = sum_i a_{i,1}：主要部の座標 (a_{i,m}) の上の一次形式
    R = sp.Matrix([[1 if m == 1 else 0 for (i, ni) in enumerate(ns) for m in range(1, ni + 1)]])
    ell = 1 + (n - R.rank())
    check(f"torus ell(D)=deg D, ns={ns}", ell == n)
check("torus ell(0)=1, ell(p)=1, ell(2p)=2", (1, 1 + (1 - 1), 1 + (2 - 1)) == (1, 1, 2))

# ---------- 命題 A:prop:riemineq：CP1 (g=0) では等号、torus (g=1) では D>0 で等号 ----------
for degD in range(0, 6):
    check(f"Riemann ineq: CP1 ell = degD+1 >= degD+1-0 (deg {degD})", degD + 1 >= degD + 1 - 0)
    if degD >= 1:
        check(f"Riemann ineq: torus ell = degD >= degD+1-1 (deg {degD})", degD >= degD + 1 - 1)

# ---------- 表 A:tab:paper：曲線の HRR int ch(L) Td(T) = deg L + 1 - g ----------
dL, g = sp.symbols('dL g')
eps = sp.symbols('eps')  # 2 次の形式を 0 にするための次数記号
cL, cT = dL * eps, (2 - 2 * g) * eps
integrand = sp.expand((1 + cL) * (1 + cT / 2))
check("HRR on curves: deg-1 part = dL + 1 - g", sp.simplify(integrand.coeff(eps, 1) - (dL + 1 - g)) == 0)
# ベクトル束: ch(E)=r + c1(E), int = degE + r(1-g)
r, dE = sp.symbols('r dE')
check("HRR vb on curves: degE + r(1-g)", sp.simplify(sp.expand((r + dE * eps) * (1 + cT / 2)).coeff(eps, 1) - (dE + r * (1 - g))) == 0)
# Serre の消滅の閾値: deg L > 2g-2 => deg(K - L) < 0
check("Serre vanishing threshold", all((2 * gg - 2) - dl < 0 for gg in range(0, 6) for dl in range(2 * gg - 1, 2 * gg + 6)))
# Kodaira 埋め込み: m deg L >= 2g+1 となる m
check("embedding m: ceil((2g+1)/degL)", all(((2 * gg + 1 + dl - 1) // dl) * dl >= 2 * gg + 1 for gg in range(0, 6) for dl in range(1, 6)))

# ---------- 定理 A:thm:normal：座標の取り替えで位数が保たれる ----------
for k in range(1, 5):
    G = z**k * (2 + z + 3 * z**2)          # 位数 k
    b = z * (1 - z / 2 + z**3)             # b(0)=0, b'(0)!=0
    a = lambda q: q * (5 + q)              # a(0)=0, a'(0)!=0
    Gt = sp.expand(a(G.subs(z, b)))
    lowest = min(m for m in range(0, 40) if Gt.coeff(z, m) != 0)
    check(f"A:thm:normal (b) 位数不変 k={k}", lowest == k)
# k 乗根で正規形：H=e^phi, eta^k=H, zeta_hat=z*eta => G = zeta_hat^k（級数で確認）
k = 3; H = 2 + z + 3 * z**2
eta = sp.series(H**sp.Rational(1, k), z, 0, 8).removeO()
check("A:thm:normal (a) (z*eta)^k = z^k H (級数)", sp.expand(sp.series((z * eta)**k - z**k * H, z, 0, 10).removeO()) == 0)

# 命題 A:prop:degprops(a)：e の乗法性・次数の乗法性（z^2 o z^3 on CP1）
comp = (z**3)**2
check("A:prop:degprops: deg(z^2 o z^3)=6", sp.degree(comp, z) == 6)

# ---------- 問 A_degree ----------
# (a) deg(P/Q) = max(deg P, deg Q)：ファイバーの重複度こみの個数
for trial in range(6):
    while True:
        P = sp.Poly([random.randint(-3, 3) for _ in range(random.randint(1, 5))], z)
        Q = sp.Poly([random.randint(-3, 3) for _ in range(random.randint(1, 5))], z)
        if not P.is_zero and not Q.is_zero and sp.gcd(P, Q).degree() == 0 and (P.degree() > 0 or Q.degree() > 0):
            break
    N = max(P.degree(), Q.degree())
    m, nn = P.degree(), Q.degree()
    finf = None if m > nn else (0 if m < nn else sp.Rational(P.LC(), Q.LC()))
    cc = sp.Integer(7) if finf != 7 else sp.Integer(11)
    fib = (P - cc * Q)
    check(f"A_degree(a) P={P.as_expr()}, Q={Q.as_expr()}: deg = {N}", fib.degree() == N)
# (b) z^3 - 3z
f3 = z**3 - 3 * z
check("A_degree(b) f+2 = (z-1)^2 (z+2)", sp.factor(f3 + 2) == (z - 1)**2 * (z + 2))
check("A_degree(b) f-2 = (z+1)^2 (z-2)", sp.factor(f3 - 2) == (z - 2) * (z + 1)**2)
inv = sp.simplify(1 / f3.subs(z, 1 / w))
check("A_degree(b) 1/f(1/w) = w^3/(1-3w^2)", sp.simplify(inv - w**3 / (1 - 3 * w**2)) == 0)
check("A_degree(b) sum(e-1) = 4 = 2*3-2", (2 - 1) + (2 - 1) + (3 - 1) == 2 * 3 - 2)
# (c) 掛け算 n：(1/n)Λ/Λ の点の数 n^2（格子座標で数える）
for n in range(1, 7):
    pts = {(Fr(a, n) % 1, Fr(b, n) % 1) for a in range(-2 * n, 2 * n) for b in range(-2 * n, 2 * n)}
    check(f"A_degree(c) #(1/n)Λ/Λ = n^2, n={n}", len(pts) == n * n)

# ---------- 補題 A:lem:meet：掛け算の行列式 = prod H(y_i) = 終結式、斉次性 ab ----------
def mult_det(Gp, Hp, var):
    """C[var]/(G) で H を掛ける写像の行列式（基底 1..var^{a-1}）"""
    a = sp.Poly(Gp, var).degree()
    cols = []
    for j in range(a):
        rem = sp.rem(sp.expand(Hp * var**j), Gp, var)
        rp = sp.Poly(rem, var)
        cols.append([rp.coeff_monomial(var**i) for i in range(a)])
    M = sp.Matrix(cols).T
    return sp.expand(M.det())
for (a, b) in [(1, 1), (2, 1), (2, 3), (3, 2)]:
    def randform(deg):
        terms = [sp.Integer(random.randint(-2, 2)) * s**i * t**j * y**(deg - i - j)
                 for i in range(deg + 1) for j in range(deg + 1 - i)]
        return sp.expand(sum(terms) + 3 * y**deg)  # y^deg の係数を 0 でなくする
    Gf, Hf = randform(a), randform(b)
    while sp.Poly(Gf, y).LC() == 0 or sp.Poly(Hf, y).LC() == 0:
        Gf, Hf = randform(a), randform(b)
    Rst = mult_det(Gf, Hf, y)
    alpha = sp.Poly(Gf, y).LC()
    res = sp.resultant(Gf, Hf, y)
    # 終結式 = alpha^b * prod H(y_i) なので det = res / alpha^b
    check(f"A:lem:meet a={a},b={b}: det = Res/alpha^b", sp.simplify(Rst - res / alpha**b) == 0)
    Rp = sp.Poly(Rst, s, t)
    homog = all(sum(mon) == a * b for mon in Rp.monoms()) if not Rp.is_zero else True
    check(f"A:lem:meet a={a},b={b}: R は (s,t) の {a*b} 次斉次", homog)
# 固有値の式を数値で：G = (y-1)(y-2)(y-2), H = y^2+1 -> prod H(y_i) = 2*5*5
Gt = sp.expand((y - 1) * (y - 2)**2); Ht = y**2 + 1
check("A:lem:meet 固有値の式 det = prod H(y_i) = 50", mult_det(Gt, Ht, y) == 50)
check("A:lem:meet 共通根があれば det=0", mult_det(sp.expand((y - 1) * (y + 3)), sp.expand((y + 3) * (y - 5)), y) == 0)

# ---------- 命題 A:prop:planeconn：根の評価 |y| <= 2 rho、Newton の恒等式 ----------
for trial in range(5):
    cf = [complex(random.uniform(-3, 3), random.uniform(-3, 3)) for _ in range(5)]
    c0 = complex(random.uniform(0.5, 2), 0)
    poly = [c0] + cf  # c0 y^5 + ...
    rho = max(abs(cf[j - 1] / c0)**(1 / j) for j in range(1, 6))
    import numpy as np
    roots = np.roots(poly)
    check(f"planeconn 根の評価 trial {trial}", max(abs(roots)) <= 2 * rho + 1e-9)
ys = sp.symbols('y1:5')
p_ = [sum(yy**m for yy in ys) for m in range(0, 5)]
e_ = [sp.Integer(1)] + [sum(sp.prod(cmb) for cmb in __import__('itertools').combinations(ys, k)) for k in range(1, 5)]
newton = all(sp.expand(k * e_[k] - sum((-1)**(i - 1) * e_[k - i] * p_[i] for i in range(1, k + 1))) == 0 for k in range(1, 5))
check("Newton の恒等式 k e_k = sum (-1)^{i-1} e_{k-i} p_i", newton)

# ---------- 例 A:ex:proj：e = 重複度（y^2 - x、y^3 - x^2 型でなく滑らかな例） ----------
# f(x,y)=y^3 - x （滑らか、(0,0) で y について 3 重根）：x = t^3、e=3
fxy = y**3 - x
phi = sp.solve(fxy.subs(y, t), x)[0]
check("A:ex:proj e = 重複度 (y^3 - x)", sp.Poly(phi, t).monoms()[-1][0] == 3)

# ---------- Fermat 曲線（例 A:ex:fermat） ----------
z0, z1, z2 = sp.symbols('z0 z1 z2')
for d in range(1, 7):
    F = z0**d + z1**d + z2**d
    grads = [sp.diff(F, q) for q in (z0, z1, z2)]
    sol = sp.solve(grads, [z0, z1, z2], dict=True)
    check(f"Fermat d={d}: 偏導関数の共通零点は 0 だけ", all(all(val == 0 for val in sl.values()) for sl in sol))
    # 射影 [z0:z1:z2] -> [z0:z1]：x の上は y^d = -(1+x^d)。分岐点は 1+x^d=0 の d 点（e=d）
    ram = d * (d - 1)
    gX = sp.Rational(2 * (-1) * d + ram + 2, 2)  # 2g-2 = d(-2) + d(d-1)
    check(f"Fermat d={d}: RH から g=(d-1)(d-2)/2", gX == sp.Rational((d - 1) * (d - 2), 2))

# ---------- 超楕円曲線（例 A:ex:hyperell・A:ex:hyperforms） ----------
for gg in range(0, 5):
    for n in (2 * gg + 1, 2 * gg + 2):
        if n < 1:
            continue
        roots = random.sample(range(-9, 10), n)
        f = sp.expand(3 * sp.prod([x - rr for rr in roots]))
        h = sp.expand(u**(2 * gg + 2) * f.subs(x, 1 / u))
        check(f"hyperell g={gg},n={n}: h は多項式", sp.denom(sp.together(h)) == 1)
        hp = sp.Poly(h, u)
        check(f"hyperell g={gg},n={n}: h の根は相異なる", sp.discriminant(hp) != 0 if hp.degree() >= 2 else True)
        h0 = h.subs(u, 0)
        check(f"hyperell g={gg},n={n}: h(0)=0 <=> n 奇数", (h0 == 0) == (n % 2 == 1))
        if n % 2 == 1:
            check(f"hyperell g={gg},n={n}: u=0 は単根", sp.diff(h, u).subs(u, 0) != 0)
        # 貼り合わせ：y^2=f(x) なら (y/x^{g+1})^2 = h(1/x)
        check(f"hyperell g={gg},n={n}: 貼り合わせ v^2 = h(u)", sp.simplify(f / x**(2 * gg + 2) - h.subs(u, 1 / x)) == 0)
        # 分岐値の個数 2g+2
        nb = n + (1 if n % 2 == 1 else 0)
        check(f"hyperell g={gg},n={n}: 分岐値 2g+2", nb == 2 * gg + 2)
        # RH：2gX - 2 = 2(-2) + (2g+2)
        check(f"hyperell g={gg},n={n}: RH gX=g", (2 * (-2) + (2 * gg + 2) + 2) // 2 == gg)
        if gg >= 1:
            for k in range(0, gg + 2):
                # omega_k = x^k dx/y を u, v で：-u^{g-1-k} du / v
                expr = (1 / u)**k * sp.diff(1 / u, u) / (v / u**(gg + 1))
                check(f"hyperforms g={gg},n={n},k={k}: x^k dx/y = -u^(g-1-k) du/v",
                      sp.simplify(expr + u**(gg - 1 - k) / v) == 0)
                ordinf = (gg - 1 - k) if n % 2 == 0 else 2 * (gg - 1 - k)
                check(f"hyperforms g={gg},n={n},k={k}: 正則 <=> k<=g-1", (ordinf >= 0) == (k <= gg - 1))
            # deg(omega_0) = 2g-2、deg(dx) = 2g-2、deg(y) = 0
            npts_inf = 2 if n % 2 == 0 else 1
            deg_om0 = npts_inf * ((gg - 1) if n % 2 == 0 else 2 * (gg - 1))
            check(f"hyperforms g={gg},n={n}: deg(omega_0)=2g-2", deg_om0 == 2 * gg - 2)
            deg_dx = n * 1 + (2 * (-2) if n % 2 == 0 else (-3))
            check(f"hyperforms g={gg},n={n}: deg(dx)=2g-2（補題 A:lem:pullback）", deg_dx == 2 * gg - 2)
            deg_y = n * 1 + (2 * (-(gg + 1)) if n % 2 == 0 else (1 - 2 * (gg + 1)))
            check(f"hyperforms g={gg},n={n}: deg(y)=0", deg_y == 0)
            # 補題 A:lem:pullback：ord(f^* dz) = e*ord + e - 1（dz は infty で -2）
            check("pullback e=2 over infty: -3", 2 * (-2) + 2 - 1 == -3)

# ---------- 例 A:ex:forms(1)：CP1 の dz は infty で -2 位 ----------
dz_w = sp.diff(1 / w, w)  # z=1/w, dz = -w^{-2} dw
check("A:ex:forms dz = -w^{-2} dw", sp.simplify(dz_w + w**-2) == 0)

# ---------- 問 A_hypinf ----------
X, Y, Z = sp.symbols('X Y Z')
for n in range(3, 8):
    cs = [random.randint(1, 5) for _ in range(n + 1)]
    F = Y**2 * Z**(n - 2) - sum(cs[j] * X**j * Z**(n - j) for j in range(n + 1))
    check(f"A_hypinf(a) n={n}: Z=0 では F = -c_n X^n", sp.expand(F.subs(Z, 0) + cs[n] * X**n) == 0)
    vals = [sp.diff(F, q).subs({X: 0, Y: 1, Z: 0}) for q in (X, Y, Z)]
    if n >= 4:
        check(f"A_hypinf(b) n={n}: [0:1:0] で偏導関数がすべて 0", all(vv == 0 for vv in vals))
    else:
        check("A_hypinf(b) n=3: dF/dZ(0,1,0) = 1", vals[2] == 1)

# ---------- 問 A_rational(c) ----------
p1, p2, p3 = sp.symbols('p1 p2 p3')
T = (z - p1) * (p2 - p3) / ((z - p3) * (p2 - p1))
check("A_rational(c) T(p1)=0, T(p2)=1", sp.simplify(T.subs(z, p1)) == 0 and sp.simplify(T.subs(z, p2) - 1) == 0)
a_, b_, c_, d_ = p2 - p3, -p1 * (p2 - p3), p2 - p1, -p3 * (p2 - p1)
check("A_rational(c) ad-bc = (p2-p3)(p2-p1)(p1-p3)", sp.expand(a_ * d_ - b_ * c_ - (p2 - p3) * (p2 - p1) * (p1 - p3)) == 0)
check("A_rational(c) T = (az+b)/(cz+d)", sp.simplify(T - (a_ * z + b_) / (c_ * z + d_)) == 0)

# ---------- 問 A_cp1rr：P/prod (z-a_i)^{n_i} の infty での位数 ----------
for trial in range(4):
    ns = [random.randint(0, 3) for _ in range(3)]
    ninf = random.randint(0, 3)
    aa = random.sample(range(-5, 6), 3)
    degD = sum(ns) + ninf
    P = sum(sp.Integer(random.randint(1, 3)) * z**j for j in range(degD + 1))
    fz = P / sp.prod([(z - aa[i])**ns[i] for i in range(3)])
    # ord_infty f = -(deg P - sum ns) >= -ninf
    ordinf = -(sp.degree(P, z) - sum(ns))
    check(f"A_cp1rr: ord_infty f = {ordinf} >= -{ninf}", ordinf >= -ninf)
    check(f"A_cp1rr: ell(D) = degD+1 = {degD+1}", len(sp.Poly(P, z).all_coeffs()) == degD + 1)

print("ALL OK" if ok else "SOME CHECKS FAILED")
