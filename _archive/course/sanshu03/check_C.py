#!/usr/bin/env python3
"""三種の神器 第3巻 担当 C（§4・§5、解答 C）の計算の検算（sympy）。

実行：python3 check_C.py   （すべて assert。最後に OK を表示）
"""
import itertools
from sympy import (symbols, binomial, series, exp, Rational, simplify, expand,
                   factorial, Poly, tanh, log, prod, ff, S)

h, x, y, w, k, t = symbols('h x y w k t')


def coeff_series(expr, var, n):
    """expr の var についての冪級数の var^n の係数。"""
    s = series(expr, var, 0, n + 1).removeO()
    return expand(s).coeff(var, n)


def P(n, kk):
    """P_n(k) = (k+1)(k+2)...(k+n)/n!（χ(CP^n, O(k))）。"""
    return prod([kk + j for j in range(1, n + 1)]) / factorial(n)


def todd_series(var, order):
    return series(var / (1 - exp(-var)), var, 0, order + 1).removeO()


# ---------- §4：Todd 級数の係数 ----------
td = todd_series(x, 6)
assert [expand(td).coeff(x, j) for j in range(5)] == [1, Rational(1, 2), Rational(1, 12), 0, Rational(-1, 720)]

# Q(-x) = e^{-x} Q(x)（命題 C:prop:chiadd(d) の補題）
q = x / (1 - exp(-x))
assert simplify(q.subs(x, -x) - exp(-x) * q) == 0

# ---------- §4：C:prop:HRRcpn  ∫_{CP^n} e^{kh} Td = binom(n+k, n) ----------
for n in range(0, 6):
    for kk in range(-9, 8):
        lhs = coeff_series(exp(kk * h) * (h / (1 - exp(-h)))**(n + 1), h, n)
        assert lhs == P(n, kk), (n, kk, lhs)
        # 留数の変数変換：w^n の係数 of (1-w)^{-k-1}
        assert coeff_series((1 - w)**(-kk - 1), w, n) == P(n, kk)

# 多項式として binom(n+k, n) = P_n(k)、Serre の対称性 P_n(-n-1-k) = (-1)^n P_n(k)
for n in range(0, 7):
    assert expand(P(n, -n - 1 - k) - (-1)**n * P(n, k)) == 0
    # Pascal：P_n(k) - P_n(k-1) = P_{n-1}(k)
    if n >= 1:
        assert expand(P(n, k) - P(n, k - 1) - P(n - 1, k)) == 0

# C:thm:cpncoh の次元：h^0 = #{m>=0, |m|=k}、h^n = #{m<=-1, |m|=k}
for n in range(1, 5):
    for kk in range(-10, 6):
        h0 = sum(1 for m in itertools.product(range(0, max(kk, 0) + 1), repeat=n + 1) if sum(m) == kk) if kk >= 0 else 0
        hn = 0
        if kk <= -n - 1:
            hn = sum(1 for m in itertools.product(range(kk, 0), repeat=n + 1) if sum(m) == kk)
        assert h0 == (binomial(n + kk, n) if kk >= 0 else 0)
        assert hn == (binomial(-kk - 1, n) if kk <= -n - 1 else 0)
        assert h0 + (-1)**n * hn == P(n, kk), (n, kk)

# ---------- §4：単体の複体 C_N の可縮性（ホモトピー h の符号）----------
def sgn(i, J):
    return (-1)**sum(1 for j in J if j < i)


def check_homotopy(nn, N):
    """{0..nn} の部分集合 I ⊃ N（I≠∅）の複体で δh+hδ = id（N≠∅ のとき）を乱数で確かめる。"""
    import random
    idx = list(range(nn + 1))
    T = [i for i in idx if i not in N]
    tt = min(T)
    subsets = [frozenset(c) for r in range(0, nn + 2) for c in itertools.combinations(idx, r)
               if set(N) <= set(c) and len(c) >= 1]
    for p in range(0, nn + 1):
        cs = {I: random.randint(-5, 5) for I in subsets if len(I) == p + 1}
        allI = {I: 0 for I in subsets}

        def delta(c, deg):  # c on |I|=deg+1 -> on |I|=deg+2
            out = {}
            for I in subsets:
                if len(I) == deg + 2:
                    out[I] = sum(sgn(i, I - {i}) * c.get(I - {i}, 0) for i in I if (I - {i}) in c or len(I - {i}) == deg + 1)
            return out

        def hop(c, deg):  # c on |I|=deg+1 -> |J|=deg
            out = {}
            for J in subsets:
                if len(J) == deg:
                    out[J] = 0 if tt in J else sgn(tt, J) * c.get(J | {tt}, 0)
            return out
        dc = delta(cs, p)
        hdc = hop(dc, p + 1)
        if p >= 1:
            hc = hop(cs, p)
            dhc = delta(hc, p - 1)
        else:
            dhc = {}
        for I in cs:
            val = hdc.get(I, 0) + dhc.get(I, 0)
            if N or p >= 1:
                assert val == cs[I], (nn, N, p, I)
    return True


for nn in range(1, 4):
    for r in range(1, nn + 1):
        for N in itertools.combinations(range(nn + 1), r):
            check_homotopy(nn, N)
    check_homotopy(nn, ())

# ---------- §4：Todd の特徴づけ（Q^{n+1} の x^n の係数 = 1 から q_1, q_2, q_3）----------
q1, q2, q3, q4 = symbols('q1 q2 q3 q4')
Qgen = 1 + q1 * x + q2 * x**2 + q3 * x**3 + q4 * x**4
from sympy import solve
eqs = [expand(Qgen**(n + 1)).coeff(x, n) - 1 for n in range(1, 5)]
sol = solve(eqs, [q1, q2, q3, q4], dict=True)
assert sol == [{q1: Rational(1, 2), q2: Rational(1, 12), q3: 0, q4: Rational(-1, 720)}]
# L 種数：x/tanh x の Q^{n+1} の x^n の係数 = 1（n 偶数）、0（n 奇数）
Lq = x / tanh(x)
for n in range(0, 8):
    c = coeff_series(Lq**(n + 1), x, n)
    assert c == (1 if n % 2 == 0 else 0), (n, c)
Lser = series(Lq, x, 0, 6).removeO()
assert [expand(Lser).coeff(x, j) for j in range(5)] == [1, 0, Rational(1, 3), 0, Rational(-1, 45)]

# ---------- §5：完全交叉 C:thm:ci ----------
def chi_ci(N, ds, kk):
    tot = 0
    for r in range(len(ds) + 1):
        for I in itertools.combinations(ds, r):
            tot += (-1)**r * P(N, kk - sum(I))
    return expand(tot)


def rhs_ci(N, ds, kk):
    # ∫_{CP^N} e^{kh} Td(CP^N) Π(1 - e^{-d h})
    expr = exp(kk * h) * (h / (1 - exp(-h)))**(N + 1) * prod([(1 - exp(-d * h)) for d in ds])
    return coeff_series(expr, h, N)


def rhs_ci_adj(N, ds, kk):
    # ∫_X e^{kh} Td(X) = ∫_{CP^N} e^{kh} Td(CP^N)/Π Td(d h) · Π(d h)
    expr = exp(kk * h) * (h / (1 - exp(-h)))**(N + 1)
    for d in ds:
        expr = expr * (d * h) / ((d * h) / (1 - exp(-d * h)))
    return coeff_series(expr, h, N)


for (N, ds) in [(2, [1]), (2, [2]), (2, [3]), (2, [4]), (3, [4]), (3, [3]), (3, [2, 2]), (3, [2, 3]),
                (4, [2, 2]), (4, [5]), (5, [2, 2, 2]), (4, [3, 3])]:
    for kk in range(-4, 5):
        a = chi_ci(N, ds, kk)
        b = rhs_ci(N, ds, kk)
        c = rhs_ci_adj(N, ds, kk)
        assert a == b == c, (N, ds, kk, a, b, c)

# 平面曲線：χ(O_X(k)) = dk - d(d-3)/2、g = (d-1)(d-2)/2
for d in range(1, 8):
    assert expand(chi_ci(2, [d], k) - (d * k - Rational(d * (d - 3), 2))) == 0
    g = 1 - chi_ci(2, [d], 0)
    assert g == Rational((d - 1) * (d - 2), 2)

# CP^3 の (d1,d2) 完全交叉曲線：χ = d1 d2 k - d1 d2 (d1+d2-4)/2
for d1 in range(1, 5):
    for d2 in range(1, 5):
        assert expand(chi_ci(3, [d1, d2], k) - (d1 * d2 * k - Rational(d1 * d2 * (d1 + d2 - 4), 2))) == 0
assert 1 - chi_ci(3, [2, 2], 0) == 1 and 1 - chi_ci(3, [2, 3], 0) == 4

# CP^3 の d 次曲面：χ(O_X) = 1 + binom(d-1, 3)、K3（d=4）で χ(O_X(k)) = 2k^2 + 2
for d in range(1, 9):
    assert chi_ci(3, [d], 0) == 1 + binomial(d - 1, 3)
assert expand(chi_ci(3, [4], k) - (2 * k**2 + 2)) == 0
assert expand(chi_ci(3, [2], k) - (k + 1)**2) == 0   # 2 次曲面 = CP^1×CP^1
assert expand(chi_ci(3, [3], k) - Rational(3, 2) * k * (k + 1) - 1) == 0  # 3 次曲面

# 次数：先頭係数 Π d_i / n!
for (N, ds) in [(3, [2, 3]), (4, [2, 2]), (5, [2, 2, 2]), (3, [5])]:
    n = N - len(ds)
    pol = Poly(chi_ci(N, ds, k), k)
    assert pol.degree() == n and pol.LC() == Rational(prod(ds), factorial(n))

# 2 次曲面 CP^1×CP^1：HRR で χ(O(a,b)) = (a+1)(b+1)
a, b, h1, h2 = symbols('a b h1 h2')
chL = 1 + a * h1 + b * h2 + a * b * h1 * h2  # e^{a h1 + b h2}（h1^2 = h2^2 = 0）
tdX = (1 + h1) * (1 + h2)                     # Td(CP^1)=1+h、h^2=0
integrand = expand(chL * tdX)
top = integrand.coeff(h1, 1).coeff(h2, 1)
assert expand(top - (a + 1) * (b + 1)) == 0
# 2 次曲面での O_X(k) = O(k,k)、(k+1)^2 と一致
assert expand(top.subs({a: k, b: k}) - chi_ci(3, [2], k)) == 0

# CP^n の接束：χ(T) = (n+1) P_n(1) - 1 = n^2 + 2n
for n in range(1, 7):
    assert (n + 1) * P(n, 1) - 1 == n**2 + 2 * n
    # HRR 右辺：ch(T) = (n+1)e^h - 1
    expr = ((n + 1) * exp(h) - 1) * (h / (1 - exp(-h)))**(n + 1)
    assert coeff_series(expr, h, n) == n**2 + 2 * n

# H^2(CP^2, O(-5)) の単項式基底：6 個
mons = [m for m in itertools.product(range(-5, 0), repeat=3) if sum(m) == -5]
assert len(mons) == 6 == binomial(4, 2)
# 双対：H^0(O(2)) の単項式 z^a（|a|=2）との積が z^{-1,-1,-1} になる組はちょうど 1 対 1
pairs = [(m, aa) for m in mons for aa in itertools.product(range(0, 3), repeat=3)
         if sum(aa) == 2 and tuple(mi + ai for mi, ai in zip(m, aa)) == (-1, -1, -1)]
assert len(pairs) == 6 and len({p[0] for p in pairs}) == 6

# CP^2 の O(k) の表（k=-4..1）
for kk in range(-4, 2):
    h0 = binomial(2 + kk, 2) if kk >= 0 else 0
    h2 = binomial(-kk - 1, 2) if kk <= -3 else 0
    assert h0 + h2 == P(2, kk)

# 2 次曲線の双対：critical values of p は a1^2 - 4 a0 a2 = 0（C_bertini）
a0, a1, a2, s = symbols('a0 a1 a2 s')
# 円錐曲線 X = {z0 z2 = z1^2} = [1:s:s^2]、超平面 a0 + a1 s + a2 s^2 = 0 が重根をもつ条件
from sympy import discriminant
assert expand(discriminant(a2 * s**2 + a1 * s + a0, s) - (a1**2 - 4 * a0 * a2)) == 0


# C:prop:cihilb：平面 d 次曲線で k >= d なら h^0 = binom(k+2,2) - binom(k-d+2,2) = dk - d(d-3)/2
for d in range(1, 7):
    for kk in range(d, d + 6):
        assert binomial(kk + 2, 2) - binomial(kk - d + 2, 2) == d * kk - Rational(d * (d - 3), 2)

# 問 C_ci(a)：Δ_a Δ_b P_3(k) = ab(k - (a+b-4)/2)、Δ_b P_3 の式
aa, bb = symbols('aa bb')
D_b = expand(P(3, k) - P(3, k - bb))
assert expand(D_b - (3*bb*k**2 - 3*bb**2*k + bb**3 + 12*bb*k - 6*bb**2 + 11*bb) / 6) == 0
assert expand(D_b - D_b.subs(k, k - aa) - aa*bb*(k - (aa + bb - 4) / 2)) == 0

# 問 C_quadric(c)：双対 2 次曲面 a0 a3 - a1 a2、接平面 a = ∇F
z0, z1, z2, z3 = symbols('z0 z1 z2 z3')
F = z0*z3 - z1*z2
grad = [F.diff(v) for v in (z0, z1, z2, z3)]
assert expand(grad[0]*grad[3] - grad[1]*grad[2] - F) == 0

# 注意 C:rem:symm：Q(x) e^{-x/2} = (x/2)/sinh(x/2) は偶関数
from sympy import sinh
assert simplify((x / (1 - exp(-x)) * exp(-x / 2) - (x / 2) / sinh(x / 2)).rewrite(exp)) == 0
assert expand(series(x / (1 - exp(-x)) * exp(-x / 2), x, 0, 9).removeO() - series((x/2)/sinh(x/2), x, 0, 9).removeO()) == 0

print("OK")
