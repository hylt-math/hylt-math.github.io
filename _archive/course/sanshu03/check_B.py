#!/usr/bin/env python3
"""三種の神器 第3巻 担当 B（§3 特性類の計算）の検算。

規約：c(E) = prod(1 + x_i)（Chern 根 x_i）、ch = sum e^{x_i}、Td = prod x_i/(1 - e^{-x_i})、
CP^n では h = c_1(O(1))、int h^n = 1、c(T CP^n) = (1 + h)^{n+1}。
Pontryagin：p(E_R) = prod(1 + x_i^2)、L = prod x/tanh x、Ahat = prod (x/2)/sinh(x/2)。

[1] ch・Td の c による展開（4 次まで）、Newton の式
[2] 乗法的な列 L・Ahat の p による展開（2 次まで）、Td = e^{c1/2} Ahat
[3] CP^n：int c_n = n+1、int Td = 1、int L(CP^{2k}) = 1、int Ahat(CP^2) = -1/8、ch(T)
[4] Todd の特徴づけ：[x^n] Q^{n+1} = 1 から係数が一意に決まり x/(1-e^{-x}) になる
[5] 完全交叉の Chern 類・Chern 数・Euler 数・Todd 種数・中央 Betti 数（表 B:tab:ci）
[6] 零点定理の模型：C^r（r = 1, 2, 3）の接続 d + f(|v|^2) A^1 の c_r が
    (r!/pi^r) f^{r-1} f'(t) t^{-(r-1)} dVol に等しく、積分が 1
[7] 問題の数値（問 B_tdexp, B_vf, B_ci, B_pont, B_hirz）
"""
import itertools
import sympy as sp

ok_all = True


def check(name, cond):
    global ok_all
    print(f"{name}: {bool(cond)}")
    ok_all = ok_all and bool(cond)


x, t, h = sp.symbols('x t h')
N4 = 4
xs = sp.symbols('x1:5')


def esym(k, vars_):
    return sum(sp.Mul(*c) for c in itertools.combinations(vars_, k)) if k > 0 else sp.Integer(1)


def trunc_series(expr, var, n):
    return sp.series(expr, var, 0, n + 1).removeO()


# ---------------------------------------------------------------- [1]
c1, c2, c3, c4 = sp.symbols('c1:5')
e = [esym(k, xs) for k in range(5)]
csub = {}


def in_c(poly_sym):
    """4 変数の対称多項式を c1..c4 で書く（係数比較で解く）。"""
    poly_sym = sp.expand(poly_sym)
    deg = sp.Poly(poly_sym, *xs).total_degree() if poly_sym != 0 else 0
    # weight deg の単項式 c^a
    mons = []
    for a in itertools.product(range(deg + 1), repeat=4):
        if a[0] + 2 * a[1] + 3 * a[2] + 4 * a[3] == deg:
            mons.append(a)
    coeffs = sp.symbols(f'k0:{len(mons)}')
    cand = sum(k * e[1]**a[0] * e[2]**a[1] * e[3]**a[2] * e[4]**a[3] for k, a in zip(coeffs, mons))
    sol = sp.solve(sp.Poly(sp.expand(cand - poly_sym), *xs).coeffs(), coeffs, dict=True)[0]
    return sp.expand(sum(sol[k] * c1**a[0] * c2**a[1] * c3**a[2] * c4**a[3] for k, a in zip(coeffs, mons)))


# Newton
p = [sum(xi**k for xi in xs) for k in range(5)]
newton = {1: c1, 2: c1**2 - 2 * c2, 3: c1**3 - 3 * c1 * c2 + 3 * c3,
          4: c1**4 - 4 * c1**2 * c2 + 4 * c1 * c3 + 2 * c2**2 - 4 * c4}
for k in range(1, 5):
    check(f"[1] Newton p_{k}", sp.expand(in_c(p[k]) - newton[k]) == 0)

# Td
Q = trunc_series(x / (1 - sp.exp(-x)), x, 4)
check("[1] x/(1-e^-x) = 1 + x/2 + x^2/12 - x^4/720",
      sp.expand(Q - (1 + x / 2 + x**2 / 12 - x**4 / 720)) == 0)
prodQ = sp.expand(sp.Mul(*[Q.subs(x, xi) for xi in xs]))
td_expected = {1: c1 / 2, 2: (c1**2 + c2) / 12, 3: c1 * c2 / 24,
               4: (-c1**4 + 4 * c1**2 * c2 + 3 * c2**2 + c1 * c3 - c4) / 720}
for k in range(1, 5):
    part = sum(term for term in sp.Add.make_args(prodQ)
               if sp.Poly(term, *xs).total_degree() == k)
    check(f"[1] Td_{k}", sp.expand(in_c(part) - td_expected[k]) == 0)

# Td(E) = e^{c1} Td(E^*) : x/(1-e^{-x}) = e^x (-x)/(1-e^x)
check("[1] x/(1-e^-x) = e^x (-x)/(1-e^x)",
      sp.simplify(x / (1 - sp.exp(-x)) - sp.exp(x) * (-x) / (1 - sp.exp(x))) == 0)

# ---------------------------------------------------------------- [2]
ys = sp.symbols('y1:3')
p1s, p2s = sp.symbols('p1 p2')
Lser = trunc_series(x / sp.tanh(x), x, 4)
Aser = trunc_series((x / 2) / sp.sinh(x / 2), x, 4)
check("[2] x/tanh x = 1 + x^2/3 - x^4/45", sp.expand(Lser - (1 + x**2 / 3 - x**4 / 45)) == 0)
check("[2] (x/2)/sinh(x/2) = 1 - x^2/24 + 7x^4/5760",
      sp.expand(Aser - (1 - x**2 / 24 + 7 * x**4 / 5760)) == 0)


def mult_in_p(ser):
    prod = sp.expand(sp.Mul(*[ser.subs(x, yi) for yi in ys]))
    P1 = ys[0]**2 + ys[1]**2
    P2 = ys[0]**2 * ys[1]**2
    deg2 = sum(tm for tm in sp.Add.make_args(prod) if sp.Poly(tm, *ys).total_degree() == 2)
    deg4 = sum(tm for tm in sp.Add.make_args(prod) if sp.Poly(tm, *ys).total_degree() == 4)
    a = sp.symbols('a0:3')
    sol = sp.solve(sp.Poly(sp.expand(a[0] * P1**2 + a[1] * P2 - deg4), *ys).coeffs(), a[:2], dict=True)[0]
    b = sp.solve(sp.Poly(sp.expand(a[2] * P1 - deg2), *ys).coeffs(), [a[2]], dict=True)[0]
    return b[a[2]] * p1s, sol[a[0]] * p1s**2 + sol[a[1]] * p2s


L1, L2 = mult_in_p(Lser)
A1, A2 = mult_in_p(Aser)
check("[2] L_1 = p1/3", sp.expand(L1 - p1s / 3) == 0)
check("[2] L_2 = (7p2 - p1^2)/45", sp.expand(L2 - (7 * p2s - p1s**2) / 45) == 0)
check("[2] Ahat_1 = -p1/24", sp.expand(A1 + p1s / 24) == 0)
check("[2] Ahat_2 = (-4p2 + 7p1^2)/5760", sp.expand(A2 - (-4 * p2s + 7 * p1s**2) / 5760) == 0)
check("[2] x/(1-e^-x) = e^{x/2} (x/2)/sinh(x/2)（x^8 まで）",
      sp.expand(trunc_series(x / (1 - sp.exp(-x)) - sp.exp(x / 2) * (x / 2) / sp.sinh(x / 2), x, 8)) == 0
      and sp.simplify((x / (1 - sp.exp(-x)) - sp.exp(x / 2) * (x / 2) / sp.sinh(x / 2)).rewrite(sp.exp)) == 0)
# 曲面で Td_2 = c1^2/8 + Ahat_1 、p1 = c1^2 - 2c2
check("[2] 曲面 Td_2 = c1^2/8 - (c1^2-2c2)/24 = (c1^2+c2)/12",
      sp.expand(c1**2 / 8 - (c1**2 - 2 * c2) / 24 - (c1**2 + c2) / 12) == 0)


# ---------------------------------------------------------------- [3]
def coeff_h(expr, n):
    return sp.series(expr, h, 0, n + 1).removeO().coeff(h, n)


ok = all(coeff_h((1 + h)**(n + 1), n) == n + 1 for n in range(1, 9))
check("[3] int_{CP^n} c_n = n+1 (n<=8)", ok)
ok = all(sp.simplify(coeff_h((h / (1 - sp.exp(-h)))**(n + 1), n) - 1) == 0 for n in range(1, 9))
check("[3] int_{CP^n} Td = 1 (n<=8)", ok)
ok = all(sp.simplify(coeff_h((h / sp.tanh(h))**(2 * k + 1), 2 * k) - 1) == 0 for k in range(1, 5))
check("[3] int_{CP^{2k}} L = 1 (k<=4)", ok)
check("[3] int_{CP^2} Ahat = -1/8", sp.simplify(coeff_h(((h / 2) / sp.sinh(h / 2))**3, 2) + sp.Rational(1, 8)) == 0)
check("[3] int_{CP^4} Ahat = 3/128",
      sp.simplify(coeff_h(((h / 2) / sp.sinh(h / 2))**5, 4) - sp.Rational(3, 128)) == 0)
# ch(T CP^n) = (n+1)e^h - 1 は (1+h)^{n+1} の Chern 根からも
n = 3
chT = sp.series((n + 1) * sp.exp(h) - 1, h, 0, 4).removeO()
check("[3] ch(T CP^3) の 1 次 = c1 = 4h", chT.coeff(h, 1) == 4)
check("[3] ch(T CP^3) の 2 次 = (c1^2-2c2)/2 = (16-12)/2 h^2 = 2h^2",
      sp.Rational(16 - 2 * 6, 2) == chT.coeff(h, 2))
# int_{CP^n} e^{kh} Td = binom(n+k, n)
kk = sp.symbols('k')
ok = all(sp.simplify(coeff_h(sp.exp(kv * h) * (h / (1 - sp.exp(-h)))**(nv + 1), nv) - sp.binomial(nv + kv, nv)) == 0
         for nv in range(1, 5) for kv in range(-6, 6))
check("[3] int e^{kh}Td(CP^n) = binom(n+k,n) (n<=4, |k|<=6)", ok)


# ---------------------------------------------------------------- [4]
def todd_from_condition(nmax):
    bs = sp.symbols(f'b1:{nmax + 1}')
    sol = {}
    for nn in range(1, nmax + 1):
        Qp = 1 + sum(bs[i] * x**(i + 1) for i in range(nn))
        cf = sp.expand(Qp**(nn + 1)).coeff(x, nn)
        cf = cf.subs(sol)
        sol[bs[nn - 1]] = sp.solve(sp.Eq(cf, 1), bs[nn - 1])[0]
        # (n+1) b_n の係数を確かめる
    return [sol[b] for b in bs]


bvals = todd_from_condition(6)
tser = sp.series(x / (1 - sp.exp(-x)), x, 0, 7).removeO()
check("[4] [x^n]Q^{n+1}=1 (n<=6) で Q = x/(1-e^{-x})",
      all(sp.simplify(bvals[i] - tser.coeff(x, i + 1)) == 0 for i in range(6)))
# [x^n]Q^{n+1} = (n+1) b_n + (b_1..b_{n-1} の多項式)
bs = sp.symbols('b1:6')
ok = True
for nn in range(1, 6):
    Qp = 1 + sum(bs[i] * x**(i + 1) for i in range(nn))
    cf = sp.expand(Qp**(nn + 1)).coeff(x, nn)
    ok = ok and sp.diff(cf, bs[nn - 1]) == nn + 1 and sp.diff(cf, bs[nn - 1], 2) == 0
check("[4] [x^n]Q^{n+1} は b_n について (n+1)b_n + …", ok)


# ---------------------------------------------------------------- [5]
def ci_data(Nn, ds):
    nn = Nn - len(ds)
    cpoly = sp.series((1 + h)**(Nn + 1) / sp.Mul(*[(1 + d * h) for d in ds]), h, 0, nn + 1).removeO()
    cs = [cpoly.coeff(h, k) for k in range(nn + 1)]
    deg = sp.Mul(*ds)
    return nn, cs, deg


def betti_mid(nn, e):
    # b_k(X) = b_k(CP^n) (k != n)
    s = sum((-1)**k * (1 if k % 2 == 0 else 0) for k in range(2 * nn + 1) if k != nn)
    return (-1)**nn * (e - s)


# 平面曲線
ok = True
for d in range(1, 8):
    nn, cs, deg = ci_data(2, [d])
    e = deg * cs[1]
    g = sp.Rational((d - 1) * (d - 2), 2)
    ok = ok and e == d * (3 - d) and betti_mid(1, e) == 2 * g and e == 2 - 2 * g
check("[5] 平面 d 次曲線 e = d(3-d) = 2-2g、b1 = 2g", ok)
# CP^3 の曲面
table = {}
for d in range(1, 7):
    nn, cs, deg = ci_data(3, [d])
    K2 = deg * cs[1]**2
    e = deg * cs[2]
    td = sp.Rational(K2 + e, 12)
    table[d] = (cs[1], cs[2], K2, e, td, betti_mid(2, e))
check("[5] 曲面 c1 = (4-d)h, c2 = (d^2-4d+6)h^2",
      all(table[d][0] == 4 - d and table[d][1] == d * d - 4 * d + 6 for d in table))
check("[5] 曲面 K^2 = d(4-d)^2, e = d(d^2-4d+6)",
      all(table[d][2] == d * (4 - d)**2 and table[d][3] == d * (d * d - 4 * d + 6) for d in table))
check("[5] d=1,2,3,4,5 の (K^2, e, Td, b2)",
      [table[d][2:] for d in range(1, 6)] ==
      [(9, 3, 1, 1), (8, 4, 1, 2), (3, 9, 1, 7), (0, 24, 2, 22), (5, 55, 5, 53)])
for d in range(1, 6):
    print("   surface d=%d: K^2=%s e=%s Td=%s b2=%s" % (d, *table[d][2:]))
# K3 の完全交叉
for (Nn, ds) in [(4, [2, 3]), (5, [2, 2, 2])]:
    nn, cs, deg = ci_data(Nn, ds)
    check(f"[5] CP^{Nn} の {ds}：c1 = 0, e = 24, Td = 2",
          cs[1] == 0 and deg * cs[2] == 24 and sp.Rational(deg * (cs[1]**2 + cs[2]), 12) == 2)
# (2,2) in CP^4: del Pezzo 4 次
nn, cs, deg = ci_data(4, [2, 2])
check("[5] CP^4 の (2,2)：c1 = h, K^2 = 4, e = 8, Td = 1, b2 = 6",
      cs[1] == 1 and deg * cs[1]**2 == 4 and deg * cs[2] == 8 and sp.Rational(4 + 8, 12) == 1
      and betti_mid(2, 8) == 6)
# 5 次 3 次元多様体
nn, cs, deg = ci_data(4, [5])
check("[5] 5 次 3 次元：c1 = 0, c2 = 10h^2, c3 = -40h^3, e = -200, int c2 h = 50, b3 = 204",
      cs[1] == 0 and cs[2] == 10 and cs[3] == -40 and deg * cs[3] == -200 and deg * cs[2] == 50
      and betti_mid(3, -200) == 204)
# 3 次元の Todd：Td_3 = c1 c2 / 24、c1=0 で 0
check("[5] 5 次 3 次元の int Td = 0", deg * cs[1] * cs[2] / 24 == 0)
# 3 次 3 次元（CP^4）
nn, cs, deg = ci_data(4, [3])
check("[5] CP^4 の 3 次超曲面：e = -6, b3 = 10", deg * cs[3] == -6 and betti_mid(3, deg * cs[3]) == 10)
# 4 次 CP^4 超曲面
nn, cs, deg = ci_data(4, [4])
check("[5] CP^4 の 4 次超曲面：e = -56, b3 = 60", deg * cs[3] == -56 and betti_mid(3, deg * cs[3]) == 60)

# ---------------------------------------------------------------- [6]


class Form:
    """外積代数：基底インデックスの昇順タプル -> 係数。"""

    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}

    def __add__(self, o):
        r = dict(self.d)
        for k, v in o.d.items():
            r[k] = r.get(k, 0) + v
        return Form(r)

    def __neg__(self):
        return Form({k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        return self + (-o)

    def scale(self, c):
        return Form({k: c * v for k, v in self.d.items()})

    def wedge(self, o):
        r = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                if set(k1) & set(k2):
                    continue
                seq = list(k1) + list(k2)
                # 転倒数で符号
                inv = sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq)) if seq[i] > seq[j])
                key = tuple(sorted(seq))
                r[key] = r.get(key, 0) + (-1)**inv * v1 * v2
        return Form(r)

    def simplify(self):
        return Form({k: sp.simplify(v) for k, v in self.d.items()})


def model_check(r):
    # 変数 v_j, w_j（= conj v_j を独立変数として扱う）。基底 dv_j = j, dw_j = r + j
    v = sp.symbols(f'v1:{r + 1}')
    w = sp.symbols(f'w1:{r + 1}')
    tt = sum(v[j] * w[j] for j in range(r))
    f = sp.Function('f')

    def dfun(g):
        return Form({(j,): sp.diff(g, v[j]) for j in range(r)}) + Form({(r + j,): sp.diff(g, w[j]) for j in range(r)})

    def dform(F):
        res = Form()
        for k, coef in F.d.items():
            res = res + dfun(coef).wedge(Form({k: 1}))
        return res

    ft = f(tt)
    # A_{jk} = - f dv_j w_k / t
    A = [[Form({(j,): -ft * w[k] / tt}) for k in range(r)] for j in range(r)]
    F = [[dform(A[j][k]) + sum((A[j][l].wedge(A[l][k]) for l in range(r)), Form()) for k in range(r)] for j in range(r)]
    # det（2 形式は可換）
    det = Form()
    for perm in itertools.permutations(range(r)):
        sgn = sp.combinatorics.Permutation(list(perm)).signature()
        term = Form({(): 1})
        for j in range(r):
            term = term.wedge(F[j][perm[j]])
        det = det + term.scale(sgn)
    det = det.simplify()
    # 期待：(i/2pi)^r det F = (r!/pi^r) f^{r-1} f'(t) t^{-(r-1)} dVol、
    # dVol = prod dx_j dy_j、 prod (dv_j ^ dw_j) = (-2i)^r dVol
    top = tuple(sorted(list(range(2 * r))))
    pairs = Form({(): 1})
    for j in range(r):
        pairs = pairs.wedge(Form({(j, r + j): 1}))
    # det = coef * dv1..dvr dw1..dwr（キー top）。prod(dv_j^dw_j) の top 係数
    sgn_pairs = pairs.d[top]
    fp = sp.Subs(sp.Derivative(f(sp.Symbol('s')), sp.Symbol('s')), sp.Symbol('s'), tt).doit()
    expected_dvol = sp.factorial(r) / sp.pi**r * ft**(r - 1) * fp / tt**(r - 1)
    # (i/2pi)^r det = (i/2pi)^r coef * sgn_pairs^{-1} * (-2i)^r dVol
    got_dvol = (sp.I / (2 * sp.pi))**r * det.d.get(top, 0) / sgn_pairs * (-2 * sp.I)**r
    return sp.simplify(got_dvol - expected_dvol) == 0 and set(det.d.keys()) <= {top}


import sympy.combinatorics  # noqa: E402,F401
for r in (1, 2, 3):
    check(f"[6] 模型 r={r}：c_r = (r!/pi^r) f^(r-1) f' t^(1-r) dVol", model_check(r))
# 積分：int (r!/pi^r) f^{r-1} f'(t) t^{1-r} dVol = r [f^r/r] = 1（球面の面積 2 pi^r/(r-1)!）
rr, tt = sp.symbols('r t', positive=True)
for r in (1, 2, 3, 4):
    area = 2 * sp.pi**r / sp.factorial(r - 1)
    # dVol = area rho^{2r-1} d rho、t = rho^2：rho^{2r-1} d rho = t^{r-1} dt / 2
    const = sp.factorial(r) / sp.pi**r * area / 2
    check(f"[6] r={r}：定数 (r!/pi^r)(2pi^r/(r-1)!)(1/2) = r", sp.simplify(const - r) == 0)

# ---------------------------------------------------------------- [7]
# 問 B_tdexp(c)：ch(E ⊗ L) の 2 次 = ch_2(E) + c1(E) l + r l^2/2
rS, l = sp.symbols('r l')
xs3 = sp.symbols('z1:4')
r3 = 3
chEL = sum(sp.exp(zi + l) for zi in xs3)
ser = sp.series(chEL.subs({}), l, 0, 3)
# 直接展開して比べる
tot = sp.expand(sum(sp.series(sp.exp(zi + l), zi, 0, 3).removeO() for zi in xs3))
tot = sp.expand(sum(trunc_series(sp.exp(sp.Symbol('u')), sp.Symbol('u'), 2).subs(sp.Symbol('u'), zi + l) for zi in xs3))
deg2 = sum(tm for tm in sp.Add.make_args(tot) if sp.Poly(tm, *xs3, l).total_degree() == 2)
e1 = sum(xs3)
e2 = esym(2, xs3)
check("[7] ch_2(E⊗L) = (c1^2-2c2)/2 + c1 l + r l^2/2 (r=3)",
      sp.expand(deg2 - ((e1**2 - 2 * e2) / 2 + e1 * l + 3 * l**2 / 2)) == 0)
# c1(E⊗L) = c1 + r l, c2(E⊗L) = c2 + (r-1) c1 l + binom(r,2) l^2
cEL = sp.expand(sp.Mul(*[(1 + zi + l) for zi in xs3]))
deg1 = sum(tm for tm in sp.Add.make_args(cEL) if sp.Poly(tm, *xs3, l).total_degree() == 1)
deg2c = sum(tm for tm in sp.Add.make_args(cEL) if sp.Poly(tm, *xs3, l).total_degree() == 2)
check("[7] c1(E⊗L) = c1 + 3l, c2(E⊗L) = c2 + 2 c1 l + 3 l^2 (r=3)",
      sp.expand(deg1 - (e1 + 3 * l)) == 0 and sp.expand(deg2c - (e2 + 2 * e1 * l + 3 * l**2)) == 0)
# 問 B_vf：CP^1 x CP^1 の c_2 = 4（(1+2a)(1+2b) の ab 係数、int ab = 1）
a_, b_ = sp.symbols('a b')
check("[7] CP^1xCP^1：c = (1+2a)(1+2b)、c2 = 4ab、c1^2 = 8ab",
      sp.expand((1 + 2 * a_) * (1 + 2 * b_)).coeff(a_, 1).coeff(b_, 1) == 4
      and sp.expand((2 * a_ + 2 * b_)**2).subs({a_**2: 0, b_**2: 0}).coeff(a_, 1).coeff(b_, 1) == 8)
# 問 B_pont：曲面の int L = (c1^2 - 2c2)/3 = (K^2 - 2e)/3
check("[7] 曲面の符号数 (K^2-2e)/3：CP^2 1, CP^1xCP^1 0, 3 次曲面 -5, K3 -16",
      [sp.Rational(table[d][2] - 2 * table[d][3], 3) for d in (1, 2, 3, 4)] == [1, 0, -5, -16])
check("[7] 曲面の int Ahat = -(K^2-2e)/24：K3 2, 3 次曲面 5/8",
      [-sp.Rational(table[d][2] - 2 * table[d][3], 24) for d in (3, 4)] == [sp.Rational(5, 8), 2])
# 問 B_hirz：偶関数 Q で [x^{2k}] Q^{2k+1} = 1 (k<=4) なら x/tanh x
bs = sp.symbols('q1:5')
sol = {}
for k in range(1, 5):
    Qp = 1 + sum(bs[i] * x**(2 * (i + 1)) for i in range(k))
    cf = sp.expand(Qp**(2 * k + 1)).coeff(x, 2 * k).subs(sol)
    sol[bs[k - 1]] = sp.solve(sp.Eq(cf, 1), bs[k - 1])[0]
ls = sp.series(x / sp.tanh(x), x, 0, 10).removeO()
check("[7] 偶関数の特徴づけで x/tanh x（4 項）", all(sp.simplify(sol[bs[i]] - ls.coeff(x, 2 * (i + 1))) == 0 for i in range(4)))
# 問 B_hirz(c)：(1+h)^{n+1} の場合、K_Q(CP^n) = Q(h)^{n+1}、 Q=1+x のとき int = n+1
check("[7] 全 Chern 類（Q = 1+x）の int は n+1（≠1）", coeff_h((1 + h)**4, 3) == 4)

print("ALL OK" if ok_all else "SOME FAILED")
