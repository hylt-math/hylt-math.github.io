#!/usr/bin/env python3
# 指数定理 第3巻 §6・§7 の検算（numpy と fractions だけを使う）
import itertools, math
from fractions import Fraction
import numpy as np

rng = np.random.default_rng(0)
results = []
def check(name, ok):
    results.append((name, bool(ok)))
    print(("OK  " if ok else "NG  ") + name)

pos = lambda x: max(0, x)

# 1. 単項式の組の指数 ind P_{z^a,z^b} = b - a（組合せと、切り取った行列で核を確認）
ok = True
for a, b in itertools.product(range(-4, 5), repeat=2):
    K = 30
    S = [k for k in range(-K, K + 1) if (k >= 0 and k + a >= 0) or (k <= -1 and k + b <= -1)]
    tau = {k: (k + a if k >= 0 else k + b) for k in S}
    inj = len(set(tau.values())) == len(S)
    inner = range(-K + 6, K - 5)
    ker = [k for k in inner if k not in tau]
    img = set(tau.values())
    coker = [j for j in inner if j not in img]
    ok &= inj and len(ker) == pos(-a) + pos(b) and len(coker) == pos(a) + pos(-b)
    ok &= len(ker) - len(coker) == b - a
    # 行列でも：P e_k を列にもつ行列の零空間（内側の添字）
    idx = list(range(-K, K + 1)); n = len(idx)
    M = np.zeros((n, n))
    for c, k in enumerate(idx):
        if k in tau and -K <= tau[k] <= K:
            M[idx.index(tau[k]), c] = 1
    cols = [idx.index(k) for k in inner]
    sub = M[:, cols]
    null = len(cols) - np.linalg.matrix_rank(sub)
    ok &= null == pos(-a) + pos(b)
    # a=b なら P - z^a の階数は |a|
    if a == b:
        Z = np.zeros((n, n))
        for c, k in enumerate(idx):
            if -K <= k + a <= K:
                Z[idx.index(k + a), c] = 1
        ok &= np.linalg.matrix_rank((M - Z)[:, cols]) == abs(a)
check("単項式の組 P_{z^a,z^b} の核・余核の次元と指数 b-a、a=b で P-z^a の階数 |a|", ok)
check("x_+ - (-x)_+ = x", all(pos(x) - pos(-x) == x for x in range(-20, 21)))

# 2. 周期化の公式 (D:eq:period)：2π の因子を数値で確認
h = lambda xi: (1 + xi**2) ** (-1.0) * (1 + 0.3 * np.tanh(xi))
Fu = lambda xi: math.sqrt(math.pi) * np.exp(-xi**2 / 4)   # u~(x)=e^{-x^2} の Fourier 変換 ∫e^{-ixξ}u dx
xi = np.linspace(-60, 60, 240001); dxi = xi[1] - xi[0]
def w(x):  # Op(h)u~ = (2π)^{-1}∫ e^{ixξ} h(ξ) Fu(ξ) dξ
    return np.sum(np.exp(1j * x * xi) * h(xi) * Fu(xi)) * dxi / (2 * math.pi)
ok = True
for x in [0.0, 0.7, 2.3, -1.9]:
    W = sum(w(x + 2 * math.pi * j) for j in range(-6, 7))
    ks = np.arange(-60, 61)
    T = np.sum(h(ks) * Fu(ks) / (2 * math.pi) * np.exp(1j * ks * x))
    ok &= abs(W - T) < 1e-8
check("周期化の公式 T_h u(π(x)) = Σ_j (Op(h)u~)(x+2πj)（û(k)=(2π)^{-1}Fu~(k)）", ok)

# 3. <ξ>^s の展開の剰余 ~ binom(s/2,N)|ξ|^{s-2N}
def binom(r, j):
    out = 1.0
    for i in range(j):
        out *= (r - i) / (i + 1)
    return out
ok = True
for s in [-1.5, 0.5, 1.0, 3.0]:
    for N in [1, 2, 3]:
        for X in [50.0, 200.0, 1000.0]:
            t = X ** -2
            # 剰余 |ξ|^{s-2N} ρ_N(t)、ρ_N(t) = Σ_{j≥N} binom t^{j-N}
            rho = sum(binom(s / 2, j) * t ** (j - N) for j in range(N, N + 40))
            direct = (1 + X**2) ** (s / 2) - sum(binom(s / 2, j) * X ** (s - 2 * j) for j in range(N))
            rem = X ** (s - 2 * N) * rho
            ok &= abs(direct - rem) <= 1e-6 * max(1.0, abs(X ** s)) and abs(rho - binom(s / 2, N)) < 1e-2
check("<ξ>^s - Σ_{j<N} binom(s/2,j)|ξ|^{s-2j} = |ξ|^{s-2N}ρ_N(|ξ|^{-2})、ρ_N(0)=binom(s/2,N)", ok)

# 4. 補題 D:lem:homsemi の定数：|η|≥1/2 で <η>^2 ≤ 5|η|^2、|η|≤1 で <η> ≤ √2
r = np.linspace(0.5, 50, 100000)
ok = np.all(1 + r**2 <= 5 * r**2 + 1e-12) and abs((1 + 0.25) - 5 * 0.25) < 1e-15
r2 = np.linspace(0, 1, 1001)
ok &= np.all(np.sqrt(1 + r2**2) <= math.sqrt(2) + 1e-15)
check("|η|≥1/2 ⇒ |η|^{-1} ≤ √5<η>^{-1}（等号 |η|=1/2）、|η|≤1 ⇒ <η> ≤ √2", ok)

# 5. ν(T) の補題（D:lem:nu）
ok = True
for _ in range(300):
    n = rng.integers(1, 6)
    T = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    E = 0.3 * (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    nu = lambda A: np.linalg.svd(A, compute_uv=False).min()
    ok &= abs(nu(T) - 1 / np.linalg.norm(np.linalg.inv(T), 2)) < 1e-8 * (1 + 1 / nu(T))
    ok &= abs(nu(T) - nu(T + E)) <= np.linalg.norm(E, 2) + 1e-12
    if np.linalg.norm(E, 2) < nu(T):
        ok &= all(nu(T + tau * E) > 0 for tau in np.linspace(0, 1, 11))
check("ν(T)=|T^{-1}|^{-1}、|ν(T)-ν(T')| ≤ |T-T'|、線分の可逆性", ok)

# 6. 外積代数の Clifford 積 c(ξ)=ξ∧ - ι_ξ と Dolbeault の √2(ξ^{0,1}∧ - ι)
def ext_matrices(n, v):
    basis = [S for k in range(n + 1) for S in itertools.combinations(range(n), k)]
    pos_ = {S: i for i, S in enumerate(basis)}
    N = len(basis); A = np.zeros((N, N), dtype=complex)
    for S in basis:
        for j in range(n):
            if j in S: continue
            T = tuple(sorted(S + (j,)))
            sign = (-1) ** sum(1 for s_ in S if s_ < j)
            A[pos_[T], pos_[S]] += sign * v[j]
    deg = np.array([len(S) for S in basis])
    return A, deg
ok = True
for n in [2, 3, 4]:
    for _ in range(20):
        xi_ = rng.normal(size=n)
        W, deg = ext_matrices(n, xi_)
        c = W - W.conj().T
        I = np.eye(len(deg))
        ok &= np.allclose(c @ c, -np.dot(xi_, xi_) * I)
        sig = 1j * c
        ok &= np.allclose(sig.conj().T @ sig, np.dot(xi_, xi_) * I)
        # 次数の偶奇を入れ替える
        par = (-1) ** deg
        ok &= np.allclose(np.diag(par) @ c, -c @ np.diag(par))
        # |ξ|=1 で偶 → 奇の部分はユニタリ
        u = xi_ / np.linalg.norm(xi_)
        Wu, _ = ext_matrices(n, u); su = 1j * (Wu - Wu.conj().T)
        ev = np.where(deg % 2 == 0)[0]; od = np.where(deg % 2 == 1)[0]
        blk = su[np.ix_(od, ev)]
        ok &= blk.shape[0] == blk.shape[1] and np.allclose(blk.conj().T @ blk, np.eye(len(ev)))
check("d+d* のシンボル i(ξ∧-ι_ξ)：c^2=-|ξ|^2、(ic)^*(ic)=|ξ|^2、偶→奇はユニタリ（n=2,3,4）", ok)
ok = True
for m in [1, 2, 3]:
    for _ in range(20):
        a = rng.normal(size=m); b = rng.normal(size=m)
        # ξ = Σ a_j dx_j + b_j dy_j、ξ^{0,1} = Σ (a_j+ib_j)/2 dz̄_j、正規直交基底 dz̄_j/√2 での係数 (a_j+ib_j)/√2
        v = (a + 1j * b) / math.sqrt(2)
        W, deg = ext_matrices(m, v)
        c = math.sqrt(2) * (W - W.conj().T)
        nrm2 = np.dot(a, a) + np.dot(b, b)
        ok &= abs(np.vdot(v, v).real - nrm2 / 2) < 1e-12
        ok &= np.allclose((1j * c).conj().T @ (1j * c), nrm2 * np.eye(len(deg)))
check("√2(∂̄+∂̄*) のシンボル：|ξ^{0,1}|^2=|ξ|^2/2、(ic)^*(ic)=|ξ|^2（m=1,2,3）", ok)

# 7. T^2 上の P+c：核と余核の次元（窓 |m_i|≤20 で数える）
ok = True
cs = [0, 1, -2 + 3j, 0.5, 0.3 + 0.7j, -(1 + 2j), 4j]
for c in cs:
    ms = [(m1, m2) for m1 in range(-20, 21) for m2 in range(-20, 21)]
    ker = sum(1 for m1, m2 in ms if abs(m1 + 1j * m2 + c) < 1e-12)
    cok = sum(1 for m1, m2 in ms if abs(m1 - 1j * m2 + np.conj(c)) < 1e-12)
    cz = complex(c)
    expect = 1 if (abs(cz.real - round(cz.real)) < 1e-12 and abs(cz.imag - round(cz.imag)) < 1e-12) else 0
    ok &= ker == cok == expect
# 0 階化のシンボル e^{iφ} のファイバーの回転数 1
phi = np.linspace(0, 2 * math.pi, 2001)
z = (np.cos(phi) + 1j * np.sin(phi)) / 1.0
wnum = np.sum(np.diff(np.unwrap(np.angle(z)))) / (2 * math.pi)
ok &= abs(wnum - 1) < 1e-9
check("T^2：dim Ker(P+c)=dim Ker(P+c)^* ∈{0,1}（-c∈Z+iZ で 1）、ファイバーの回転数 1", ok)

# 8. 問 D_reg：<k>^{2s}k^{-4} の評価と √2
ok = True
for s in [-1, 0, 0.5, 1.2, 1.49, 2]:
    k = np.arange(1, 10000, dtype=float)
    q = (1 + k**2) ** s * k ** -4 / k ** (2 * s - 4)
    ok &= np.all(q >= min(1, 2**s) - 1e-12) and np.all(q <= max(1, 2**s) + 1e-12)
k = np.arange(1, 1000)
ok &= np.all(1 + k**2 <= 2 * k**2) and 1 + 1 == 2 * 1
check("D_reg：min(1,2^s)k^{2s-4} ≤ <k>^{2s}k^{-4} ≤ max(1,2^s)k^{2s-4}、1+k^2≤2k^2（等号 |k|=1）", ok)

# 9. 問 D_toep(b)：f=z-1/2、g=2+cosθ
N = 200
S = np.zeros((N + 1, N)); S[np.arange(1, N + 1), np.arange(N)] = 1      # H^2 の切り取り：u ↦ zu
Tf = S - 0.5 * np.eye(N + 1, N)
ok = np.linalg.svd(Tf, compute_uv=False).min() >= 0.5 - 1e-9            # ‖T_f u‖ ≥ ‖u‖/2：単射
wv = 2.0 ** -np.arange(N + 1)
Tfs = Tf.T                                                                # T_f^* の切り取り（N×(N+1)）
ok &= np.linalg.norm(Tfs @ wv) < 1e-12
G = 2 * np.eye(N) + 0.5 * (np.eye(N, k=1) + np.eye(N, k=-1))            # 負の周波数への圧縮
ok &= np.linalg.eigvalsh(G).min() >= 1 - 1e-12
th = np.linspace(0, 2 * math.pi, 4001)
wf = np.sum(np.diff(np.unwrap(np.angle(np.exp(1j * th) - 0.5)))) / (2 * math.pi)
wg = np.sum(np.diff(np.unwrap(np.angle(2 + np.cos(th) + 0j)))) / (2 * math.pi)
ok &= abs(wf - 1) < 1e-9 and abs(wg) < 1e-9 and round(wg - wf) == -1
# w(θ)=Σ 2^{-k}e^{ikθ} = 2/(2-e^{iθ})
tt = 0.83
ok &= abs(sum(2.0 ** -k * np.exp(1j * k * tt) for k in range(80)) - 2 / (2 - np.exp(1j * tt))) < 1e-12
check("D_toep(b)：T_f 単射、Ker T_f^*=C·Σ2^{-k}e_k、G ≥ 1、wind g - wind f = -1", ok)

# 10. 問 D_toep(c)：主シンボルの積（記号的に）と wind の加法性（数値）
ok = True
for a1, a2 in [(1, 2), (-3, 1), (2, -2)]:
    f1 = lambda t: np.exp(1j * a1 * t) * (2 + np.cos(t))
    f2 = lambda t: np.exp(1j * a2 * t) * (3 + np.sin(2 * t))
    wn = lambda F: round(np.sum(np.diff(np.unwrap(np.angle(F(th))))) / (2 * math.pi))
    ok &= wn(lambda t: f1(t) * f2(t)) == wn(f1) + wn(f2) == a1 + a2
check("wind(ff') = wind f + wind f'", ok)

# 11. 問 D_jp(a) の係数：(1+t)^{s/2} の 2 項係数（有理数の s で厳密）
ok = True
for s in [Fraction(1, 3), Fraction(-5, 2), Fraction(4)]:
    r = s / 2
    def binomF(j):
        out = Fraction(1)
        for i in range(j):
            out *= (r - i) / (i + 1)
        return out
    # (1+t)^{r} の Taylor 係数を 1 階の ODE (1+t)y' = r y から再帰：c_{j+1}(j+1) + c_j j = r c_j
    cc = [Fraction(1)]
    for j in range(8):
        cc.append((r - j) * cc[j] / (j + 1))
    ok &= all(cc[j] == binomF(j) for j in range(9))
check("2 項係数 binom(s/2,j) が (1+t)y'=(s/2)y の Taylor 係数と一致（厳密）", ok)

print()
bad = [n for n, o in results if not o]
print("ALL OK" if not bad else "NG: " + "; ".join(bad))
