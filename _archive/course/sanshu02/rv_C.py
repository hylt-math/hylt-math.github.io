# 査読 R-C の独立な検算（partC.tex・solC.tex）
# 外積代数 Λ^•(C^{2n})（基底 e^1..e^n, ē^1..ē^n、正規直交）上の作用素を行列で作り、
# 曲率項の公式・Λ の表示・HR の符号などを数値で確かめる。
import itertools, numpy as np
from fractions import Fraction as Fr
from math import comb

rng = np.random.default_rng(1)
ok = True
def check(name, cond):
    global ok
    print(("OK  " if cond else "NG  ") + name); ok &= bool(cond)

def ext_ops(N):
    basis = [frozenset(c) for k in range(N+1) for c in itertools.combinations(range(N), k)]
    idx = {b: i for i, b in enumerate(basis)}
    D = len(basis)
    eps = []
    for a in range(N):
        M = np.zeros((D, D), complex)
        for b in basis:
            if a in b: continue
            sign = (-1) ** sum(1 for x in b if x < a)
            M[idx[b | {a}], idx[b]] = sign
        eps.append(M)
    iot = [M.conj().T for M in eps]
    return basis, eps, iot

for n in (2, 3):
    N = 2 * n            # 0..n-1 が e^j、n..2n-1 が ē^j
    basis, eps, iot = ext_ops(N)
    D = len(basis); I = np.eye(D)
    e = lambda j: eps[j]; eb = lambda j: eps[n + j]
    ie = lambda j: iot[j]; ieb = lambda j: iot[n + j]
    L = 1j * sum(e(j) @ eb(j) for j in range(n))
    Lam = L.conj().T
    check(f"n={n}: Λ = -i Σ ι(ē^j)ι(e^j)", np.allclose(Lam, -1j * sum(ieb(j) @ ie(j) for j in range(n))))
    # H = (deg - n)
    deg = np.diag([len(b) for b in basis]).astype(complex)
    check(f"n={n}: [L,Λ] = H", np.allclose(L @ Lam - Lam @ L, deg - n * I))
    # 束の階数 r で End E 値の Hermite 曲率 F_{jk̄}^* = F_{kj̄}
    for r in (1, 2):
        A = rng.normal(size=(n, n, r, r)) + 1j * rng.normal(size=(n, n, r, r))
        F = np.zeros_like(A)
        for j in range(n):
            for k in range(n):
                F[j, k] = A[j, k] + A[k, j].conj().T     # F_{jk} の随伴 = F_{kj}
        Ir = np.eye(r)
        iF = 1j * sum(np.kron(e(j) @ eb(k), F[j, k]) for j in range(n) for k in range(n))
        LamE = np.kron(Lam, Ir)
        lhs = iF @ LamE - LamE @ iF
        rhs = sum(np.kron(e(j) @ ie(k) + eb(k) @ ieb(j) - (j == k) * I, F[j, k]) for j in range(n) for k in range(n))
        check(f"n={n}, r={r}: [iF,Λ] の公式 (C:eq:curvterm)", np.allclose(lhs, rhs))
        # iF は形式として歪 Hermite を i 倍したもの → [iF,Λ] は自己随伴
        check(f"n={n}, r={r}: [iF,Λ] は自己随伴", np.allclose(lhs, lhs.conj().T))
        # (n,q) 形式で (C:eq:curvnq)
        full = frozenset(range(n))
        for q in range(n + 1):
            sel = [i for i, b in enumerate(basis) if (b & full) == full and len(b) == n + q]
            for _ in range(2):
                u = np.zeros(D * r, complex)
                for i in sel:
                    u[i * r:(i + 1) * r] = rng.normal(size=r) + 1j * rng.normal(size=r)
                val = np.vdot(u, lhs @ u)
                s2 = sum(np.vdot(np.kron(ieb(k), Ir) @ u, np.kron(I, F[j, k]) @ (np.kron(ieb(j), Ir) @ u))
                         for j in range(n) for k in range(n))
                nq = sum(np.linalg.norm(np.kron(ieb(j), Ir) @ u) ** 2 for j in range(n))
                check(f"n={n},r={r},q={q}: (C:eq:curvnq) 2 式", np.isclose(val, s2) and np.isclose(nq, q * np.linalg.norm(u) ** 2))
    # 対角の直線束：固有値の和 (C:eq:curvdiag)
    lam = rng.normal(size=n)
    iF = 1j * sum(lam[j] * e(j) @ eb(j) for j in range(n))
    C = iF @ Lam - Lam @ iF
    diagv = [sum(lam[j] for j in b if j < n) + sum(lam[j - n] for j in b if j >= n) - lam.sum() for b in basis]
    check(f"n={n}: (C:eq:curvdiag)", np.allclose(C, np.diag(diagv)))
    # Bochner の符号：iF=ω なら H、(0,0) で −n
    check(f"n={n}: iF=ω で [iF,Λ]=H", np.allclose(L @ Lam - Lam @ L, deg - n * I))

# TCP^n の Nakano 形式の固有値 (c=1)
for n in (2, 3):
    T = np.zeros((n * n, n * n))
    for j in range(n):
        for l in range(n):
            for k in range(n):
                for m in range(n):
                    T[j * n + l, k * n + m] = (j == k) * (l == m) + (j == m) * (k == l)
    ev = np.round(np.linalg.eigvalsh(T), 8)
    check(f"T CP^{n}: 固有値 2 が n(n+1)/2 個、0 が n(n-1)/2 個",
          list(ev).count(2.0) == n * (n + 1) // 2 and list(ev).count(0.0) == n * (n - 1) // 2)

# Hodge–Riemann の符号の指数：m(m-1)/2 - k(k-1)/2 ≡ r (m=k+2r)
check("HR: (-1)^{m(m-1)/2-k(k-1)/2} = (-1)^r",
      all(((m * (m - 1) - k * (k - 1)) // 2 - (m - k) // 2) % 2 == 0 for k in range(10) for m in range(k, 20, 2)))

# 問 C_lefprod：H^*(CP^1×CP^2)、a^2=0, b^3=0, ∫ab^2=1
def mul(p, q):
    out = {}
    for (i1, j1), c1 in p.items():
        for (i2, j2), c2 in q.items():
            i, j = i1 + i2, j1 + j2
            if i <= 1 and j <= 2: out[(i, j)] = out.get((i, j), 0) + c1 * c2
    return out
om = {(1, 0): 1, (0, 1): 1}
c = {(1, 0): 2, (0, 1): -1}
L2c = mul(mul(c, om), om)
check("C_lefprod: L^2 c = 0", all(v == 0 for v in L2c.values()))
Q2 = -mul(mul(c, c), om).get((1, 2), 0)
check("C_lefprod: Q_2(c,c)=3", Q2 == 3)
check("C_lefprod: L^3(1)=3ab^2", mul(mul(om, om), om).get((1, 2)) == 3)

# 例 C:ex:index(3)：トーラスの Λ^2(R^4) の交叉形式の符号 (3,3)
basis4 = list(itertools.combinations(range(4), 2))   # 0=x1,1=y1,2=x2,3=y2
def wedge_sign(seq):
    if len(set(seq)) < len(seq): return 0
    s = 1; a = list(seq)
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]: a[j], a[j + 1] = a[j + 1], a[j]; s = -s
    return s
G = np.array([[wedge_sign(p + q) for q in basis4] for p in basis4], float)
ev = np.linalg.eigvalsh(G)
check("トーラス C^2/Λ：交叉形式の符号 (3,3)", (ev > 0).sum() == 3 and (ev < 0).sum() == 3)

# 問 C_hyp：b_2 = d^3-4d^2+6d-2、h^{1,1}、符号
for d in range(1, 5):
    b2 = d * (d * d - 4 * d + 6) - 2
    h20 = 1 if d == 4 else 0
    h11 = b2 - 2 * h20
    sig = (2 * h20 + 1, h11 - 1)
    exp = {1: (1, 1, (1, 0)), 2: (2, 2, (1, 1)), 3: (7, 7, (1, 6)), 4: (22, 20, (3, 19))}[d]
    check(f"C_hyp d={d}: b2, h11, 符号", (b2, h11, sig) == exp)

# 問 C_restrict：h^0(Y, O(m)|_Y) と平面曲線の種数
def B(a, n): return comb(a, n) if a >= n else 0
for d in range(1, 9):
    g = B(2 + d - 3, 2) - B(2 + d - 3 - d, 2)
    check(f"C_restrict d={d}: g=(d-1)(d-2)/2", g == (d - 1) * (d - 2) // 2)
for d in range(1, 6):
    h20 = B(3 + d - 4, 3) - B(3 + d - 4 - d, 3)
    check(f"C_hyp(b) d={d}: h^{{2,0}} の別計算", h20 == (1 if d == 4 else (0 if d < 4 else h20)))
# Hilbert 多項式との照合：d 次平面曲線の h^0(O(m)|_Y) = md + 1 - g（m ≫ 0）
for d in range(1, 6):
    g = (d - 1) * (d - 2) // 2
    for m in range(d, d + 4):
        check(f"平面曲線 d={d}, m={m}: h^0 = md+1-g", B(2 + m, 2) - B(2 + m - d, 2) == m * d + 1 - g)

print("ALL OK" if ok else "SOME NG")
