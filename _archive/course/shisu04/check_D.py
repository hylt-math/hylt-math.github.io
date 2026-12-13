#!/usr/bin/env python3
"""Checks for the computations in partD.tex / solD.tex (fractions and numpy only)."""
from fractions import Fraction as F
from math import factorial, comb
import itertools
import numpy as np

ok_count = 0
def check(name, cond):
    global ok_count
    if not cond:
        raise SystemExit("FAIL: " + name)
    ok_count += 1
    print("ok  ", name)

# ---------- power series with Fraction coefficients (truncated at degree K) ----------
K = 8
def mul(a, b):
    c = [F(0)] * (K + 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j <= K:
                c[i + j] += x * y
    return c
def inv(a):
    assert a[0] != 0
    b = [F(0)] * (K + 1)
    b[0] = 1 / a[0]
    for n in range(1, K + 1):
        b[n] = -sum(a[k] * b[n - k] for k in range(1, n + 1)) / a[0]
    return b
def exp_s(s):   # e^{s x}
    return [F(s) ** n / factorial(n) for n in range(K + 1)]
def subst_neg(a):  # a(-x)
    return [c * (-1) ** n for n, c in enumerate(a)]

# (1 - e^{-x})/x and Todd series x/(1-e^{-x})
one_minus_emx_over_x = [F((-1) ** n, factorial(n + 1)) for n in range(K + 1)]  # (1-e^{-x})/x
Td = inv(one_minus_emx_over_x)
check("Todd coefficients 1, 1/2, 1/12, 0, -1/720",
      Td[:5] == [F(1), F(1, 2), F(1, 12), F(0), F(-1, 720)])

# (1 - e^{x})/x  (Thom class of a line bundle, Prop 7.20(c))
one_minus_ex_over_x = [F(-1, factorial(n + 1)) for n in range(K + 1)]
check("(1-e^x)/x = -e^x / Td(x)", one_minus_ex_over_x == [-c for c in mul(exp_s(1), inv(Td))])
check("degree-0 term of (1-e^x)/x is -1 (int_C ch(beta) = -1)", one_minus_ex_over_x[0] == -1)

# Riemann-Roch per Chern root: Td(x) * Td(-x) * e^x * (1-e^{-x})/x == Td(x)
lhs = mul(mul(mul(Td, subst_neg(Td)), exp_s(1)), one_minus_emx_over_x)
check("Td(x)Td(-x) e^x Td(x)^{-1} = Td(x)", lhs == Td)
# the middle step: Td(-x) * e^x == -x e^x/(1-e^x) ... equivalently Td(-x) e^x = Td(x)
check("Td(-x) e^x = Td(x)", mul(subst_neg(Td), exp_s(1)) == Td)
# (-1)^m e^{c1} Td^{-1} with the sign: prod (1-e^{x_j})/x_j = (-1)^r e^{c1} Td^{-1}, r=1
check("(1-e^x)/x = (-1) e^x Td(x)^{-1}", one_minus_ex_over_x == [-c for c in mul(exp_s(1), inv(Td))])

# ---------- parity (-1)^{N+q} = (-1)^n with q = N - n ----------
check("N+q = 2N-n has parity of n",
      all((N + (N - n)) % 2 == n % 2 for N in range(1, 12) for n in range(0, N + 1)))

# ---------- orientation signs ----------
def perm_sign(p):
    s = 1
    p = list(p)
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                s = -s
    return s
for m in range(1, 8):
    # positions: x^1, xi_1, x^2, xi_2, ...  ->  x^1..x^m, xi_1..xi_m
    order = []
    for i in range(m):
        order += [i, m + i]       # index of x^i is i, xi_i is m+i in the target basis
    check(f"sign dx1 dxi1 ... = (-1)^(m(m-1)/2) dx dxi, m={m}",
          perm_sign(order) == (-1) ** (m * (m - 1) // 2))

# antipodal map alpha(x, xi) = (x, -xi) has degree (-1)^n on T^*X
for n in range(1, 7):
    D = np.diag([1.0] * n + [-1.0] * n)
    check(f"det of alpha on T^*X = (-1)^n, n={n}", round(np.linalg.det(D)) == (-1) ** n)

# RR orientation: coordinates (x_j, a_j, y_j, b_j) canonical; E orientation uses
# (x_1, y_1, ..., x_m, y_m, Re u_1, Im u_1, ...), u_j = (-b_j + i a_j)/2.
for m in range(1, 5):
    dim = 4 * m
    # canonical coordinate order: for j: x_j, a_j, y_j, b_j  -> indices 4j, 4j+1, 4j+2, 4j+3
    def idx(name, j):
        return 4 * j + {"x": 0, "a": 1, "y": 2, "b": 3}[name]
    rows = []
    for j in range(m):
        for nm in ("x", "y"):
            r = np.zeros(dim); r[idx(nm, j)] = 1; rows.append(r)
    for j in range(m):
        r = np.zeros(dim); r[idx("b", j)] = -0.5; rows.append(r)   # Re u_j
        r = np.zeros(dim); r[idx("a", j)] = 0.5; rows.append(r)    # Im u_j
    Jac = np.array(rows)
    check(f"RR orientation sign (-1)^m, m={m}", np.sign(np.linalg.det(Jac)) == (-1) ** m)

# shear in Lemma D:lem:TV: (xi, eta) -> (xi + L eta, eta) has det 1
rng = np.random.default_rng(0)
for n, k in [(2, 3), (3, 1), (4, 4)]:
    L = rng.normal(size=(n, k))
    S = np.block([[np.eye(n), L], [np.zeros((k, n)), np.eye(k)]])
    check(f"shear determinant 1 (n={n},k={k})", abs(np.linalg.det(S) - 1) < 1e-12)

# ---------- block matrices of Lemma D:lem:thomch ----------
def rand_c(p, q):
    return rng.normal(size=(p, q)) + 1j * rng.normal(size=(p, q))
def rand_unitary(p):
    Q, R = np.linalg.qr(rand_c(p, p))
    return Q
def blocks(sig, tau):
    e1, e0 = sig.shape
    f1, f0 = tau.shape
    I = np.eye
    # G0 = E0⊗F0 ⊕ E1⊗F1 ,  G1 = E1⊗F0 ⊕ E0⊗F1
    A = np.block([[np.kron(sig, I(f0)), np.zeros((e1 * f0, e1 * f1))],
                  [np.zeros((e0 * f1, e0 * f0)), np.kron(sig.conj().T, I(f1))]])
    B = np.block([[np.zeros((e1 * f0, e0 * f0)), -np.kron(I(e1), tau.conj().T)],
                  [np.kron(I(e0), tau), np.zeros((e0 * f1, e1 * f1))]])
    return A, B
H = lambda M: M.conj().T
for (e, f) in [(2, 3), (3, 2), (1, 4)]:
    sig = rand_c(e, e); tau = rand_c(f, f)
    A, B = blocks(sig, tau)
    check(f"A*B + B*A = 0  (e={e},f={f})", np.allclose(H(A) @ B + H(B) @ A, 0))
    check(f"AB* + BA* = 0  (e={e},f={f})", np.allclose(A @ H(B) + B @ H(A), 0))
    J = B @ H(A)
    n1 = e * f
    check(f"J = BA* is block off-diagonal (e={e},f={f})",
          np.allclose(J[:n1, :n1], 0) and np.allclose(J[n1:, n1:], 0))
    check(f"J upper-right = -sigma⊗tau*  (e={e},f={f})",
          np.allclose(J[:n1, n1:], -np.kron(sig, H(tau))))
    check(f"J lower-left = sigma*⊗tau  (e={e},f={f})",
          np.allclose(J[n1:, :n1], np.kron(H(sig), tau)))
    check(f"J* = -J (connection stays unitary) (e={e},f={f})", np.allclose(H(J), -J))
    check(f"A*A block diag (e={e},f={f})",
          np.allclose(H(A) @ A, np.block([[np.kron(H(sig) @ sig, np.eye(f)), np.zeros((n1, n1))],
                                           [np.zeros((n1, n1)), np.kron(sig @ H(sig), np.eye(f))]])))
    # unitary case: J mu' = cos c B - sin c A, mu' unitary
    sigU = rand_unitary(e); tauU = rand_unitary(f)
    A, B = blocks(sigU, tauU)
    J = B @ H(A)
    for c in [0.0, 0.3, 1.1, np.pi / 2]:
        mu = np.cos(c) * A + np.sin(c) * B
        check(f"J mu' = cos c B - sin c A (c={c:.2f})", np.allclose(J @ mu, np.cos(c) * B - np.sin(c) * A))
        check(f"mu' unitary (c={c:.2f})", np.allclose(H(mu) @ mu, np.eye(mu.shape[1])))
    # mu(sigma,tau) invertible when sigma invertible (Lemma 5.7(a)), tau arbitrary singular
    tau0 = np.zeros((f, f)); A, B = blocks(sigU, tau0)
    check(f"mu(sigma,0) invertible (e={e},f={f})", abs(np.linalg.det(A + B)) > 1e-8)

# ---------- Toeplitz: int ch_c = wind f - wind g ----------
def chi(x):   # smooth step 0 for x<=-1, 1 for x>=1
    def g(t):
        return np.where(t > 0, np.exp(-1 / np.maximum(t, 1e-300)), 0.0)
    t = (x + 1) / 2
    return g(t) / (g(t) + g(1 - t))
def toeplitz_integral(f, df, g, dg, M=4000, Nxi=4001):
    th = np.linspace(0, 2 * np.pi, M, endpoint=False)
    xi = np.linspace(-1.5, 1.5, Nxi)
    dxi = xi[1] - xi[0]
    chip = np.gradient(chi(xi), dxi)
    w = (df(th) / f(th) - dg(th) / g(th))
    inner_th = w.sum() * (2 * np.pi / M)
    inner_xi = np.trapz(chip, xi) if hasattr(np, "trapz") else np.trapezoid(chip, xi)
    return (-1j / (2 * np.pi)) * inner_th * inner_xi
cases = [
    (lambda t: np.exp(1j * t), lambda t: 1j * np.exp(1j * t), lambda t: np.ones_like(t), lambda t: np.zeros_like(t), 1),
    (lambda t: np.exp(3j * t) * (3 + np.exp(1j * t)), lambda t: 3j * np.exp(3j * t) * (3 + np.exp(1j * t)) + np.exp(3j * t) * 1j * np.exp(1j * t),
     lambda t: np.exp(-2j * t), lambda t: -2j * np.exp(-2j * t), 5),
    (lambda t: 2 + np.cos(t), lambda t: -np.sin(t), lambda t: np.exp(1j * t), lambda t: 1j * np.exp(1j * t), -1),
]
for i, (f, df, g, dg, expected) in enumerate(cases):
    val = toeplitz_integral(f, df, g, dg)
    check(f"Toeplitz int ch_c = wind f - wind g = {expected} (case {i})", abs(val - expected) < 1e-6)
    check(f"ind P_(f,g) = -int = {-expected} (case {i})", round((-val).real) == -expected)

# finite-window count: P_{z^a, z^b} index = b - a (independent check of sign)
def toeplitz_index(a, b, Nw=40):
    # basis e_k, k in [-Nw, Nw]; P maps e_k (k>=0) -> e_{k+a} projected to k>=0 ; e_k (k<0) -> e_{k+b} projected to k<0
    ks = range(-Nw, Nw + 1)
    kernel = 0
    image = set()
    for k in ks:
        if k >= 0:
            tgt = k + a
            if tgt >= 0: image.add(tgt)
            else: kernel += 1
        else:
            tgt = k + b
            if tgt < 0: image.add(tgt)
            else: kernel += 1
    # cokernel counted in the middle range only
    coker = sum(1 for k in range(-Nw // 2, Nw // 2) if k not in image)
    return kernel - coker
for a, b in itertools.product(range(-3, 4), repeat=2):
    check(f"ind P_(z^{a},z^{b}) = {b - a}", toeplitz_index(a, b) == b - a)

# ---------- Riemann-Roch checks ----------
# curve of genus g, line bundle degree d: int (c1(L) + c1(T)/2) = d + 1 - g
for g in range(0, 5):
    for d in range(-3, 6):
        val = F(d) + F(2 - 2 * g, 2)
        check(f"curve RR g={g}, d={d}", val == d + 1 - g)
# CP^1: O(d), dim H^0 = d+1 for d >= 0
for d in range(0, 6):
    check(f"CP^1 chi(O({d})) = {d+1} = dim of degree-{d} polys in 2 vars", comb(d + 1, 1) == d + 1)
# CP^2: Td(CP^2) = (x/(1-e^{-x}))^3, chi(O(d)) = coefficient of x^2 in e^{dx} Td^3 = (d+1)(d+2)/2
Td3 = mul(mul(Td, Td), Td)
for d in range(-4, 6):
    val = mul(exp_s(d), Td3)[2]
    check(f"CP^2 chi(O({d})) = (d+1)(d+2)/2", val == F((d + 1) * (d + 2), 2))

# ---------- D_RR (b): dim H^1(O) = g ----------
for g in range(0, 6):
    chi_O = 1 - g
    check(f"dim H^1(O) = {g}", 1 - chi_O == g)

print(f"all {ok_count} checks passed")
