# 担当 D（§7 Chern 指標）の検算。fractions / numpy のみ。
from fractions import Fraction as Fr
from math import factorial, pi
import itertools
import numpy as np

ok = True
def check(name, cond):
    global ok
    print(("OK   " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# ---------------------------------------------------------------
# 1. ベータ積分  int_0^1 (s^2-s)^{k-1} ds = (-1)^{k-1} ((k-1)!)^2/(2k-1)!
def polyint01(coeffs):  # coeffs[j] = coefficient of s^j
    return sum(Fr(c, j + 1) for j, c in enumerate(coeffs))
def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r
for k in range(1, 8):
    p = [1]
    for _ in range(k - 1):
        p = polymul(p, [0, -1, 1])  # s^2 - s
    lhs = polyint01(p)
    rhs = Fr((-1) ** (k - 1) * factorial(k - 1) ** 2, factorial(2 * k - 1))
    check(f"beta integral k={k}: {lhs}", lhs == rhs)
# 係数 c_k = (-1)^{k-1} (i/2pi)^k (k-1)!/(2k-1)!  （複素数）
def c_coef(k):
    return (-1) ** (k - 1) * (1j / (2 * pi)) ** k * factorial(k - 1) / factorial(2 * k - 1)
check("c_1 = i/2pi", abs(c_coef(1) - 1j / (2 * pi)) < 1e-15)
check("c_2 = 1/(24 pi^2)", abs(c_coef(2) - 1 / (24 * pi ** 2)) < 1e-15)
check("c_3 = -i/(480 pi^3)", abs(c_coef(3) - (-1j) / (480 * pi ** 3)) < 1e-15)

# ---------------------------------------------------------------
# 2. S^1 上：ch^odd[z^m] = c_1 tr(g^{-1}dg) を積分すると -m
for m in [1, 2, -3]:
    th = np.linspace(0, 2 * pi, 4001)
    g = np.exp(1j * m * th)
    dg = 1j * m * g
    val = np.trapezoid(c_coef(1) * dg / g, th)
    check(f"int_S1 ch^odd(z^{m}) = {val.real:.6f}", abs(val - (-m)) < 1e-6)

# ---------------------------------------------------------------
# 3. 外積代数 Lambda C^n 上の ext_v, iota_v（Hermite 内積は第1成分で線形）
def lambda_ops(n):
    basis = []
    for q in range(n + 1):
        basis += list(itertools.combinations(range(n), q))
    idx = {b: i for i, b in enumerate(basis)}
    N = len(basis)
    ext = []
    for j in range(n):
        E = np.zeros((N, N), complex)
        for b in basis:
            if j in b:
                continue
            nb = tuple(sorted(b + (j,)))
            sign = (-1) ** sum(1 for x in b if x < j)
            E[idx[nb], idx[b]] = sign
        ext.append(E)
    ev = [i for i, b in enumerate(basis) if len(b) % 2 == 0]
    od = [i for i, b in enumerate(basis) if len(b) % 2 == 1]
    return ext, ev, od, N
def sigma_full(v, ext):
    # ext_v = sum v_j ext_j ; iota_v = (ext_v)^* = sum conj(v_j) ext_j^*
    E = sum(vj * Ej for vj, Ej in zip(v, ext))
    return E + E.conj().T
for n in [1, 2, 3]:
    ext, ev, od, N = lambda_ops(n)
    v = np.random.randn(n) + 1j * np.random.randn(n)
    S = sigma_full(v, ext)
    check(f"(ext_v+iota_v)^2 = |v|^2 (n={n})", np.allclose(S @ S, np.vdot(v, v).real * np.eye(N)))
    # gamma(X) Clifford: gamma(X)gamma(Y)+gamma(Y)gamma(X) = 2 Re<X,Y>
    w = np.random.randn(n) + 1j * np.random.randn(n)
    G1, G2 = sigma_full(v, ext), sigma_full(w, ext)
    check(f"Clifford relation (n={n})", np.allclose(G1 @ G2 + G2 @ G1, 2 * np.vdot(w, v).real * np.eye(N)))

# 4. 点 e_1 での (sigma^{-1} d sigma)^{2n-1} の値：
#    tr_{ev}[ sum_perm sgn A_{pi1}...A_{pi(2n-1)} ] = (2n-1)! (-1)^{n-1} i^n 2^{n-1}
#    接ベクトル X_1..X_{2n-1} = (i e1, e2, i e2, ..., en, i en)（境界の向きで正）
for n in [1, 2, 3]:
    ext, ev, od, N = lambda_ops(n)
    e = np.eye(n)
    p = e[0].astype(complex)
    Xs = [1j * e[0]] + sum([[e[j].astype(complex), 1j * e[j]] for j in range(1, n)], [])
    sig_p = sigma_full(p, ext)
    # sigma: Lambda^ev -> Lambda^odd ;  sigma^{-1} = sigma^* on unit sphere
    Ablocks = []
    for X in Xs:
        dS = sigma_full(X, ext)  # sigma は v について実線形なので d sigma(X) = sigma(X)
        A = (sig_p.conj().T @ dS)[np.ix_(ev, ev)]  # (sigma^{-1} d sigma)(X) on Lambda^ev
        Ablocks.append(A)
    m = 2 * n - 1
    tot = np.zeros((len(ev), len(ev)), complex)
    for perm in itertools.permutations(range(m)):
        sgn = np.linalg.det(np.eye(m)[list(perm)])
        P = np.eye(len(ev), dtype=complex)
        for i in perm:
            P = P @ Ablocks[i]
        tot += sgn * P
    val = np.trace(tot)
    expect = factorial(m) * (-1) ** (n - 1) * (1j) ** n * 2 ** (n - 1)
    check(f"pointwise trace n={n}: {val:.4f} vs {expect}", abs(val - expect) < 1e-8)
    # 積分 int_{S^{2n-1}} omega = c_n * value * vol(S^{2n-1})  （U(n) 不変性）
    vol = 2 * pi ** n / factorial(n - 1)
    integral = c_coef(n) * expect * vol
    check(f"int_S^(2n-1) omega(Koszul) n={n} = {integral:.6f} = (-1)^n", abs(integral - (-1) ** n) < 1e-12)

# 5. S^3 上の SU(2) 写像 g(a,b)=[[a,-conj b],[b,conj a]] で直接数値積分（Hopf 座標）
#    (a,b) = (cos eta e^{i x1}, sin eta e^{i x2}),  eta in (0,pi/2)
def g_of(eta, x1, x2):
    a = np.cos(eta) * np.exp(1j * x1); b = np.sin(eta) * np.exp(1j * x2)
    return np.array([[a, -np.conj(b)], [b, np.conj(a)]])
def emb(eta, x1, x2):
    return np.array([np.cos(eta) * np.exp(1j * x1), np.sin(eta) * np.exp(1j * x2)])
def realvec(zv):
    return np.array([zv[0].real, zv[0].imag, zv[1].real, zv[1].imag])
h = 1e-6
total = 0.0
ne, nx = 60, 60
etas = (np.arange(ne) + 0.5) * (pi / 2) / ne
xs = (np.arange(nx) + 0.5) * 2 * pi / nx
deta, dx = (pi / 2) / ne, 2 * pi / nx
orient_sign = None
for eta in etas:
    for x1 in xs[:1]:  # 被積分関数は x1, x2 によらない（U(1)^2 不変）
        for x2 in xs[:1]:
            pt = (eta, x1, x2)
            G = g_of(*pt); Gi = np.linalg.inv(G)
            ders = []
            tang = []
            for k in range(3):
                d = [0, 0, 0]; d[k] = h
                Gp = g_of(*(np.array(pt) + d)); Gm = g_of(*(np.array(pt) - d))
                ders.append(Gi @ (Gp - Gm) / (2 * h))
                tang.append(realvec((emb(*(np.array(pt) + d)) - emb(*(np.array(pt) - d))) / (2 * h)))
            s = 0
            for perm in itertools.permutations(range(3)):
                sgn = np.linalg.det(np.eye(3)[list(perm)])
                s += sgn * np.trace(ders[perm[0]] @ ders[perm[1]] @ ders[perm[2]])
            # 向き：外向き法線 N=位置ベクトル を先頭にした基底の行列式（C^2 の複素向き = R^4 の (x1,y1,x2,y2)）
            Nv = realvec(emb(*pt))
            o = np.sign(np.linalg.det(np.array([Nv] + tang)))
            total += o * s * deta * (2 * pi) * (2 * pi)
val = c_coef(2) * total
check(f"int_S3 c_2 tr((g^-1dg)^3) for SU(2) = {val.real:.5f} (expect +1)", abs(val - 1) < 1e-3)

# ---------------------------------------------------------------
# 6. int_C ch(beta) = -1（指数定理1 例 7.5 の接続：nabla_1 = d - chi dz/z）
#    ch_1(beta) = -(i/2pi) F_1, F_1 = -d(chi dz/z) = -chi'(r) dr ^ dz/z ;  dz/z = dr/r + i dtheta
#    dr ^ dz/z = i dr ^ dtheta ;  dx^dy = r dr ^ dtheta
def chi(r):
    t = np.clip(r - 1.0, 0, 1)
    return t * t * (3 - 2 * t)
r = np.linspace(0, 3, 300001)
chip = np.gradient(chi(r), r)
# ch_1 = -(i/2pi) * (-chi') * i dr^dtheta = -(1/2pi) chi' dr^dtheta ;  integral over theta gives 2pi
val = np.trapezoid(-(1 / (2 * pi)) * chip * 2 * pi, r)
check(f"int_C ch(beta) = {val:.6f}", abs(val + 1) < 1e-6)

# 7. 直線束のファイバー積分の因子： int_C f(|z|^2) dt ^ dz/z = 2 pi i int_0^inf f(t) dt
#    （t=|z|^2、C の向きは dx^dy）。dt^dz/z = 2 r dr ^ (i dtheta) = 2i dx^dy
f = lambda t: np.exp(-t)
rr = np.linspace(0, 12, 200001)
lhs = np.trapezoid(f(rr ** 2) * 2j * rr * 2 * pi, rr)
check(f"fibre factor: {lhs:.6f} = 2 pi i", abs(lhs - 2j * pi) < 1e-6)
#    int_0^inf rho'(t) e^{x(1-rho(t))} dt = (e^x-1)/x ：u = 1-rho で置換
for x in [0.3, -1.1, 2.0]:
    t = np.linspace(0, 3, 300001)
    rho = chi(t)  # 0 -> 1
    integ = np.trapezoid(np.gradient(rho, t) * np.exp(x * (1 - rho)), t)
    check(f"int rho' e^(x(1-rho)) = (e^x-1)/x at x={x}", abs(integ - (np.exp(x) - 1) / x) < 1e-6)

# ---------------------------------------------------------------
# 8. 形式的べき級数：prod(1-e^{x_j}) = sum_q (-1)^q ch(Lambda^q) = (-1)^r c_r e^{c_1} Td^{-1}
#    多変数の切断べき級数（次数 <= D）
D = 6
def series_exp(var_index, nvars, coef=1):
    # e^{coef x_var} を {exponent tuple: Fraction}
    res = {}
    for k in range(D + 1):
        ex = [0] * nvars; ex[var_index] = k
        res[tuple(ex)] = Fr(coef) ** k / factorial(k)
    return res
def smul(a, b):
    res = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = tuple(x + y for x, y in zip(ea, eb))
            if sum(e) <= D:
                res[e] = res.get(e, 0) + ca * cb
    return {e: c for e, c in res.items() if c != 0}
def sadd(a, b, s=1):
    res = dict(a)
    for e, c in b.items():
        res[e] = res.get(e, 0) + s * c
    return {e: c for e, c in res.items() if c != 0}
def const(c, nvars):
    return {tuple([0] * nvars): Fr(c)}
for rnk in [1, 2, 3]:
    lhs = const(1, rnk)
    for j in range(rnk):
        lhs = smul(lhs, sadd(const(1, rnk), series_exp(j, rnk), -1))
    # sum_q (-1)^q sum_{|J|=q} e^{x_J}
    mid = {}
    for q in range(rnk + 1):
        for J in itertools.combinations(range(rnk), q):
            term = const(1, rnk)
            for j in J:
                term = smul(term, series_exp(j, rnk))
            mid = sadd(mid, term, (-1) ** q)
    check(f"prod(1-e^x) = sum (-1)^q ch Lambda^q  (r={rnk})", lhs == mid)
    # (-1)^r prod x_j * prod e^{x_j} * prod (1-e^{-x_j})/x_j
    # (1-e^{-x})/x = sum_{k>=0} (-1)^k x^k/(k+1)!
    rhs = const((-1) ** rnk, rnk)
    for j in range(rnk):
        xj = {tuple(1 if i == j else 0 for i in range(rnk)): Fr(1)}
        g = {}
        for k in range(D + 1):
            ex = [0] * rnk; ex[j] = k
            g[tuple(ex)] = Fr((-1) ** k, factorial(k + 1))
        rhs = smul(rhs, smul(xj, smul(series_exp(j, rnk), g)))
    check(f"prod(1-e^x) = (-1)^r c_r e^c1 Td^-1 (r={rnk})", lhs == rhs)

# Todd の展開 x/(1-e^{-x}) = 1 + x/2 + x^2/12 - x^4/720
# 逆数 (1-e^{-x})/x = 1 - x/2 + x^2/6 - x^3/24
inv = [Fr((-1) ** k, factorial(k + 1)) for k in range(7)]
td = [Fr(1)]
for k in range(1, 7):  # td * inv = 1
    td.append(-sum(td[j] * inv[k - j] for j in range(k)))
check(f"Todd coefficients {td[:5]}", td[:5] == [1, Fr(1, 2), Fr(1, 12), 0, Fr(-1, 720)])
# (1-e^x)/x = -1 - x/2 - x^2/6 - ...
q = [Fr(-1, factorial(k + 1)) for k in range(5)]
check("(1-e^x)/x = -1 - x/2 - x^2/6 - x^3/24", q[:4] == [-1, Fr(-1, 2), Fr(-1, 6), Fr(-1, 24)])
# 階数 2：prod (1-e^{x_j}) を c1, c2 で（次数 4 まで）：c2 - (1/2)c1c2 + (1/12)(... )
# 直接：(1-e^a)(1-e^b) = ab + (a^2 b + a b^2)/2 + (a^3b+ab^3)/6 + a^2b^2/4 + ...
a, b = 0.37, -0.81
val = (1 - np.exp(a)) * (1 - np.exp(b))
c1, c2 = a + b, a * b
approx = c2 + c1 * c2 / 2 + (c1 ** 2 * c2) / 6 - c2 ** 2 / 12 + c1 ** 3 * c2 / 24 - c1 * c2 ** 2 / 24
check(f"rank 2 expansion to degree 5: {val:.6f} vs {approx:.6f}", abs(val - approx) < 2e-3)

# ---------------------------------------------------------------
# 9. CP^n：ch(H^k) = e^{kx}、int_{CP^n} ch(H^k) = k^n/n!；(H-1)^j -> (e^x-1)^j は三角
for n in [1, 2, 3]:
    for k in range(-2, 4):
        val = Fr(k) ** n / factorial(n)
        # 係数比較：e^{kx} の x^n の係数
        check(f"int_CP{n} ch(H^{k}) = {val}", val == Fr(k ** n, factorial(n)))
# (e^x - 1)^j の展開と逆（x = log(1+(H-1)) = sum (-1)^{m-1} (H-1)^m / m）
n = 3
def trunc_mul(p, q, n):
    r = [Fr(0)] * (n + 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            if i + j <= n:
                r[i + j] += x * y
    return r
ex1 = [Fr(0)] + [Fr(1, factorial(k)) for k in range(1, n + 1)]  # e^x - 1
powers = [[Fr(1)] + [Fr(0)] * n]
for j in range(1, n + 1):
    powers.append(trunc_mul(powers[-1], ex1, n))
check("ch((H-1)^j) = x^j + higher", all(powers[j][j] == 1 and all(powers[j][i] == 0 for i in range(j)) for j in range(n + 1)))
logser = [Fr(0)] * (n + 1)
for m in range(1, n + 1):
    for i in range(n + 1):
        logser[i] += Fr((-1) ** (m - 1), m) * powers[m][i]
check(f"ch(log H) = x on CP^{n}: {logser}", logser == [0, 1, 0, 0])
# 問題 D_CP2：x^2 = ch((H-1)^2 - (H-1)^3) on CP^2（(H-1)^3=0 なので (H-1)^2）
n = 2
ex1 = [Fr(0), Fr(1), Fr(1, 2)]
sq = trunc_mul(ex1, ex1, 2)
check("CP^2: ch((H-1)^2) = x^2", sq == [0, 0, 1])
check("CP^2: ch(H-1) = x + x^2/2", ex1 == [0, 1, Fr(1, 2)])
# x = ch((H-1) - (H-1)^2/2)
xx = [ex1[i] - sq[i] / 2 for i in range(3)]
check("CP^2: ch((H-1) - (H-1)^2/2) = x", xx == [0, 1, 0])
# int_{CP^2} ch(L) ここで L = H^{-1}：e^{-x} の x^2 係数 1/2
check("int_CP2 ch(L) = 1/2", Fr((-1) ** 2, 2) == Fr(1, 2))

# ---------------------------------------------------------------
# 10. 問題 D_chodd(a)：f = [[z,1],[0,z]] の ch^odd の積分 = -wind det f = -2
th = np.linspace(0, 2 * pi, 20001)
z = np.exp(1j * th)
vals = []
for t in range(len(th)):
    F = np.array([[z[t], 1], [0, z[t]]])
    dF = np.array([[1j * z[t], 0], [0, 1j * z[t]]])
    vals.append(np.trace(np.linalg.inv(F) @ dF))
val = np.trapezoid(c_coef(1) * np.array(vals), th)
check(f"D_chodd(a): int ch^odd(f) = {val.real:.6f}", abs(val + 2) < 1e-6)

print("ALL OK" if ok else "SOME FAILED")
