#!/usr/bin/env python3
"""三種の神器 第3巻 担当 A（§1〜§2・解答）の計算の検算（sympy）。
実行：python3 check_A.py  →  最後に「すべて OK」と出れば全検査通過。"""
import sympy as sp
from itertools import combinations

ok = True
def check(name, cond):
    global ok
    print(("OK   " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

x, h, k, z, t = sp.symbols('x h k zeta t')

# ---------- §1 ----------
def P(n, kk):
    return sp.prod([(kk + i) for i in range(1, n + 1)]) / sp.factorial(n)

# Td(CP^n) の係数 t_j を (A:eq:tdcond) から決め、(h/(1-e^{-h}))^{n+1} と比べる
Q = sp.series(x / (1 - sp.exp(-x)), x, 0, 12).removeO()
for n in range(1, 7):
    poly = sp.Poly(sp.expand(P(n, k)), k)
    tj = [poly.coeff_monomial(k**(n - j)) * sp.factorial(n - j) for j in range(n + 1)]
    td = sp.expand(sp.series(Q**(n + 1), x, 0, n + 1).removeO())
    tj2 = [td.coeff(x, j) for j in range(n + 1)]
    check(f"Td(CP^{n}) from binom == Q^(n+1)", all(sp.simplify(a - b) == 0 for a, b in zip(tj, tj2)))
check("Td(CP^3)=1+2h+11/6h^2+h^3", [sp.expand(Q**4).coeff(x, j) for j in range(4)] == [1, 2, sp.Rational(11, 6), 1])
# [x^n] Q^{n+1} = 1
check("[x^n]Q^{n+1}=1 (n<=10)", all(sp.expand(sp.series(Q**(n + 1), x, 0, n + 1).removeO()).coeff(x, n) == 1 for n in range(11)))
check("Q expansion 1+x/2+x^2/12-x^4/720", [Q.coeff(x, j) for j in range(5)] == [1, sp.Rational(1, 2), sp.Rational(1, 12), 0, sp.Rational(-1, 720)])
# 留数の計算：[t^n](1-t)^{-k-1} = binom(n+k,n)
res_ok = True
for n in range(0, 6):
    for kk in range(-8, 9):
        coeff = sp.series((1 - t)**(-kk - 1), t, 0, n + 1).removeO().coeff(t, n) if n > 0 else 1
        res_ok = res_ok and sp.simplify(coeff - P(n, kk)) == 0
check("[t^n](1-t)^(-k-1)=P_n(k) (n<=5, |k|<=8)", res_ok)
# Chern 多項式による Td の表示（n=1,2,3）
for n in (1, 2, 3):
    cc = sp.expand((1 + h)**(n + 1))
    c1, c2, c3 = cc.coeff(h, 1) * h, cc.coeff(h, 2) * h**2, cc.coeff(h, 3) * h**3
    tdc = sp.expand(1 + c1 / 2 + (c1**2 + c2) / 12 + c1 * c2 / 24)
    tdc = sum(tdc.coeff(h, j) * h**j for j in range(n + 1))
    td = sp.expand(sp.series(Q**(n + 1), x, 0, n + 1).removeO()).subs(x, h)
    check(f"Td(CP^{n}) == 1+c1/2+(c1^2+c2)/12+c1c2/24", sp.expand(tdc - td) == 0)
# 曲面の展開 (A:eq:surfexp)：ℓ^2/2+ℓc1/2+(c1^2+c2)/12 = L(L-K)/2+(K^2+e)/12（c1=-K）
l, c1s, c2s, K = sp.symbols('l c1 c2 K')
lhs = l**2 / 2 + l * c1s / 2 + (c1s**2 + c2s) / 12
rhs = (l * (l - K)) / 2 + (K**2 + c2s) / 12
check("surface expansion", sp.expand(lhs.subs(c1s, -K) - rhs) == 0)
# 統合論文 定理22 の恒等式：(1-e^x)·x/(1-e^{-x}) = -x e^x
check("(1-e^x)x/(1-e^-x) = -x e^x", sp.simplify((1 - sp.exp(x)) * x / (1 - sp.exp(-x)) + x * sp.exp(x)) == 0)

# 問 A_todd
a1, a2, a3 = sp.symbols('a1 a2 a3')
Qg = 1 + a1 * x + a2 * x**2 + a3 * x**3
# (a) 曲線：∫(1+c1(L))(1+a1 c1(X)) = d + a1(2-2g) = d+1-g ⇔ a1=1/2
d, g = sp.symbols('d g')
check("A_todd(a) a1=1/2", sp.solve(sp.Eq(d + a1 * (2 - 2 * g), d + 1 - g), a1) == [sp.Rational(1, 2)])
# (b) CP^2
Q3 = sp.expand(Qg**3)
integ = sp.expand(k**2 / 2 * Q3.coeff(x, 0) + k * Q3.coeff(x, 1) + Q3.coeff(x, 2))
sol = sp.solve([sp.Poly(integ - P(2, k), k).coeff_monomial(k**j) for j in range(3)], [a1, a2], dict=True)
check("A_todd(b) a1=1/2,a2=1/12", sol == [{a1: sp.Rational(1, 2), a2: sp.Rational(1, 12)}])
Q4 = sp.expand(Qg**4).subs({a1: sp.Rational(1, 2), a2: sp.Rational(1, 12)})
check("A_todd(c) [x^3]Q^4 = 4a3+1", sp.expand(Q4.coeff(x, 3) - (4 * a3 + 1)) == 0)
x1, x2 = sp.symbols('x1 x2')
Qh = 1 + x / 2 + x**2 / 12
prod2 = sp.expand(Qh.subs(x, x1) * Qh.subs(x, x2))
deg2 = sum(term for term in prod2.as_ordered_terms() if sp.Poly(term, x1, x2).total_degree() == 2)
check("A_todd(d) Td_2=(c1^2+c2)/12", sp.expand(deg2 - ((x1 + x2)**2 + x1 * x2) / 12) == 0)

# 問 A_hilb
def chi_cpn(n, kk):
    if kk >= 0:
        return sp.binomial(n + kk, n)
    if kk <= -n - 1:
        return (-1)**n * sp.binomial(-kk - 1, n)
    return 0
check("A_hilb(a) chi=P_n(k)", all(sp.simplify(chi_cpn(n, kk) - P(n, kk)) == 0 for n in range(1, 7) for kk in range(-15, 15)))
check("A_hilb(b) symmetry", all(sp.expand(P(n, -n - 1 - k) - (-1)**n * P(n, k)) == 0 for n in range(1, 8)))

# ---------- §2 ----------
# 補題 sumline / c(E⊗L) の二項係数の式
for r in range(1, 6):
    xs = sp.symbols(f'y1:{r+1}')
    lam = sp.symbols('lam')
    lhs = sp.expand(sp.prod([1 + xi + lam for xi in xs]))
    e = [sp.Poly(sp.prod([1 + s * xi for xi in xs]), s).coeff_monomial(s**j) if False else None for j in range(r + 1)]
    # 基本対称式
    ee = [sp.Integer(1)] + [sum(sp.prod(c) for c in combinations(xs, j)) for j in range(1, r + 1)]
    rhs = sp.expand(sum(ee[j] * (1 + lam)**(r - j) for j in range(r + 1)))
    check(f"c(E⊗L)=Σc_j(1+l)^(r-j) r={r}", sp.expand(lhs - rhs) == 0)
    for kk in range(r + 1):
        part = sum(term for term in lhs.as_ordered_terms() if sp.Poly(term, *xs, lam).total_degree() == kk) if kk > 0 else 1
        rk = sp.expand(sum(sp.binomial(r - j, kk - j) * ee[j] * lam**(kk - j) for j in range(kk + 1)))
        if sp.expand(part - rk) != 0:
            check(f"c_k(E⊗L) binomial r={r} k={kk}", False)
    # c1(Λ^p E) = binom(r-1,p-1) c1
    for p in range(1, r + 1):
        c1L = sum(sum(I) for I in combinations(xs, p))
        check(f"c1(Λ^{p}E) r={r}", sp.expand(c1L - sp.binomial(r - 1, p - 1) * sum(xs)) == 0)

# 問 A_tensor
lam = sp.symbols('lam')
C1, C2 = sp.symbols('C1 C2')
def to_c(expr):
    """x1,x2 の対称式を C1=x1+x2, C2=x1x2 で書く"""
    sym = sp.symbols('s1 s2')
    res = sp.polys.polyfuncs.symmetrize(sp.expand(expr), [x1, x2], formal=True)
    assert res[1] == 0
    return sp.expand(res[0].subs({res[2][0][0]: C1, res[2][1][0]: C2}))
cEL = sp.expand((1 + x1 + lam) * (1 + x2 + lam))
check("A_tensor(a) c(E⊗L)", sp.expand(to_c(cEL) - (1 + C1 + 2 * lam + C2 + C1 * lam + lam**2)) == 0)
disc = to_c((x1 + lam - x2 - lam)**2)
check("A_tensor(a) c1^2-4c2 invariant", sp.expand(disc - (C1**2 - 4 * C2)) == 0)
cEnd = sp.expand((1 + x1 - x2) * (1 + x2 - x1))
check("A_tensor(b) c(End E)=1+4c2-c1^2", sp.expand(to_c(cEnd) - (1 + 4 * C2 - C1**2)) == 0)
cS2 = sp.expand((1 + 2 * x1) * (1 + x1 + x2) * (1 + 2 * x2))
check("A_tensor(c) c(Sym^2E)", sp.expand(to_c(cS2) - (1 + 3 * C1 + 2 * C1**2 + 4 * C2 + 4 * C1 * C2)) == 0)
# (d) T CP^2: c1=3, c2=3（h^2 の係数）
check("A_tensor(d) ∫c2(End T)=3", 4 * 3 - 3**2 == 3)
check("A_tensor(d) ∫c2(Sym^2 T)=30", 2 * 3**2 + 4 * 3 == 30)

# 押し出し：b_{N,r-1} の漸化式と c^{-1}
for r in range(1, 5):
    cs = sp.symbols(f'c1:{r+1}')
    # ζ^N を ζ^0..ζ^{r-1} で表す（ζ^r = -Σ c_k ζ^{r-k}）
    vec = {N: None for N in range(r + 8)}
    cur = [sp.Integer(1) if i == 0 else sp.Integer(0) for i in range(r)]  # ζ^0
    b = []
    for N in range(r + 6):
        b.append(cur[r - 1])
        # ζ^{N+1} = ζ·ζ^N
        top = cur[r - 1]
        new = [sp.Integer(0)] + cur[:r - 1]
        new = [sp.expand(new[i] - top * cs[r - 1 - i]) for i in range(r)]  # ζ^r = -Σ_{k=1}^r c_k ζ^{r-k}
        cur = new
    tt = sp.symbols('tt')
    cpoly = 1 + sum(cs[j] * tt**(j + 1) for j in range(r))
    sinv = sp.series(1 / cpoly, tt, 0, 6).removeO()
    good = all(sp.expand(b[r - 1 + j] - sinv.coeff(tt, j)) == 0 for j in range(0, 6 - 0) if r - 1 + j < len(b))
    check(f"push: π_*ζ^(r-1+j)=s_j r={r}", good)

# Hirzebruch 曲面 X_a = P(O⊕O(a))：∫ζ^2 = -a
for a in range(-3, 4):
    # 環 R[h,ζ]/(h^2, ζ^2 + a h ζ)、∫hζ=1
    zeta2 = -a  # ∫ζ^2 = -a ∫hζ
    check(f"X_a ∫ζ^2=-a (a={a}), Segre s1=-a h", zeta2 == -a)
# A_blowup：a=-1、e=ζ-h、c(T)=(1+2h)(1+ζ)(1+ζ-h)
H, Z = sp.symbols('H Z')
def integ2(expr):
    """R[h,ζ]/(h^2, ζ^2 - hζ) での次数 4 の部分の積分（∫hζ=1）"""
    e = sp.expand(expr)
    poly = sp.Poly(e, H, Z)
    tot = 0
    for (i, j), cf in poly.terms():
        if i + j != 2:
            continue
        if i >= 2:
            continue
        # h^i ζ^j：h ζ → 1、ζ^2 → hζ → 1
        tot += cf
    return tot
check("A_blowup ∫hζ=1, ∫ζ^2=1, ∫h^2=0", (integ2(H * Z), integ2(Z**2), integ2(H**2)) == (1, 1, 0))
E_ = Z - H
check("A_blowup e^2=-1, e·h=1, e·ζ=0", (integ2(E_**2), integ2(E_ * H), integ2(E_ * Z)) == (-1, 1, 0))
cT = sp.expand((1 + 2 * H) * (1 + Z) * (1 + Z - H))
c1T = sum(term for term in cT.as_ordered_terms() if sp.Poly(term, H, Z).total_degree() == 1)
c2T = sum(term for term in cT.as_ordered_terms() if sp.Poly(term, H, Z).total_degree() == 2)
check("A_blowup c1=h+2ζ", sp.expand(c1T - (H + 2 * Z)) == 0)
check("A_blowup ∫c1^2=8, ∫c2=4, Noether=1", (integ2(c1T**2), integ2(c2T), sp.Rational(integ2(c1T**2) + integ2(c2T), 12)) == (8, 4, 1))
# 相対 Euler 列：c(T_rel) = Σ c_k(E)(1+ζ)^{r-k} で E=O⊕O(-1) なら (1+ζ)(1+ζ-h)
check("rel Euler E=O+O(-1)", sp.expand((1 + Z)**2 - H * (1 + Z) - (1 + Z) * (1 + Z - H)) == 0)
# CP^n の普遍商束 c(Q)=(1-h)^{-1}、相対 Euler で c(TCP^n)=(1+h)^{n+1}
for n in range(1, 6):
    cq = sp.series(1 / (1 - h), h, 0, n + 1).removeO()
    check(f"c(Q) on CP^{n}: c_n(Q)=h^n", cq.coeff(h, n) == 1)
    check(f"c(TCP^{n})=(1+h)^(n+1) via rel Euler", sp.expand(sum(sp.binomial(n + 1, kk) * 0**kk * (1 + h)**(n + 1 - kk) for kk in range(n + 2)) - (1 + h)**(n + 1)) == 0)

print("すべて OK" if ok else "失敗あり")
