#!/usr/bin/env python3
# 基礎3 担当B（§5〜§7）の検算。fractions と numpy のみ使用。
#  [1] Čech 余境界 δ^2=0（乱数のコチェイン、4 枚の被覆）
#  [2] 全複体の微分 D = d + (-1)^{q+1} δ で D^2=0（テンソル積のおもちゃ模型）、Bott–Tu の規約との符号のずれ (-1)^k
#  [3] 階段（zig-zag）と全複体の同一視の符号 (-1)^{k(k-1)/2}（両方の規約で漸化式から）
#  [4] CP^1 の 2 枚被覆での超コホモロジー（重みで有限次元に分解して厳密計算）
#        O(k) の H^0,H^1 / 正則 de Rham O->Ω^1 / O(m) --V--> T⊗O(m)（V=z∂_z）/ 微分 0 の複体
#  [5] CP^1 で (1/2πi) dlog z^k の階段 → 大域 2 形式の積分 = k（数値積分）、Fubini–Study の積分 = 1
#  [6] H^1(CP^1,Ω^1) の Čech 類 dz/z の Dolbeault 代表元の積分 = -2πi
#  [7] 楕円曲線 E_τ の H^1(Z) の H^{0,1} での像が (i/2v)(Z+Zτ) になること
#  [8] Euler 標数：Σ_b (-1)^b χ(CP^1, Λ^b T ⊗ O(m)) = -2、χ(O)-χ(Ω^1)=2
#  [9] S^1 の 2 枚被覆で dθ/2π の階段 → Čech コサイクル（下の弧で 1）
#  [10] S^2 の 4 つの開半球（§3）：生成元 c_123=1 の de Rham 像の積分（外向き）= -1
from fractions import Fraction as Fr
import itertools, random, math
import numpy as np

ok_all = True
def check(name, cond):
    global ok_all
    print(("OK   " if cond else "FAIL ") + name)
    ok_all = ok_all and cond

# ---------- exact rank over Q ----------
def rank(M):
    M = [list(map(Fr, r)) for r in M]
    if not M: return 0
    rows, cols = len(M), len(M[0])
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i][c] != 0: piv = i; break
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        r += 1
        if r == rows: break
    return r

# ---------- [1] δ^2 = 0 ----------
N = 4
def simplices(p): return list(itertools.combinations(range(N), p+1))
def delta(c, p):
    out = {}
    for s in simplices(p+1):
        out[s] = sum((-1)**k * c[s[:k]+s[k+1:]] for k in range(p+2))
    return out
random.seed(1)
good = True
for p in range(0, 3):
    c = {s: Fr(random.randint(-9, 9)) for s in simplices(p)}
    dd = delta(delta(c, p), p+1)
    good = good and all(v == 0 for v in dd.values())
check("[1] Čech δ^2=0 on random cochains (p=0,1,2, 4 opens)", good)

# ---------- [2] D^2=0 for D = d + (-1)^{q+1} δ ----------
rng = np.random.default_rng(0)
def rand_complex(dims):
    # d_i: R^{dims[i]} -> R^{dims[i+1]} with d^2=0: build via random projections
    ds = []
    prev = None
    for i in range(len(dims)-1):
        A = rng.integers(-3, 4, size=(dims[i+1], dims[i])).astype(float)
        if prev is not None:
            # force A @ prev = 0: project A onto left-kernel complement of image(prev)
            Q, _ = np.linalg.qr(prev)
            r = np.linalg.matrix_rank(prev)
            Q = Q[:, :r]
            A = A - A @ Q @ Q.T
        ds.append(A); prev = A
    return ds
dimsC = [2, 3, 3, 2]   # Čech 方向 p
dimsA = [2, 3, 3, 1]   # 形式の次数 q
dC = rand_complex(dimsC); dA = rand_complex(dimsA)
ok2 = all(np.allclose(dC[i+1] @ dC[i], 0) for i in range(len(dC)-1)) and all(np.allclose(dA[i+1] @ dA[i], 0) for i in range(len(dA)-1))
def Dmap(conv):
    # total degree n -> n+1 on K^{p,q} = C^p ⊗ A^q
    P, Qn = len(dimsC), len(dimsA)
    idx = {}
    for n in range(P+Qn-1):
        off = 0
        for p in range(P):
            q = n - p
            if 0 <= q < Qn:
                idx[(p, q)] = (n, off); off += dimsC[p]*dimsA[q]
    size = {}
    for (p, q), (n, off) in idx.items():
        size[n] = max(size.get(n, 0), off + dimsC[p]*dimsA[q])
    mats = {}
    for n in range(P+Qn-2):
        M = np.zeros((size.get(n+1, 0), size.get(n, 0)))
        for p in range(P):
            q = n - p
            if not (0 <= q < Qn): continue
            _, off = idx[(p, q)]
            sl = slice(off, off + dimsC[p]*dimsA[q])
            if p+1 < P:  # δ part
                _, o2 = idx[(p+1, q)]
                blk = np.kron(dC[p], np.eye(dimsA[q]))
                sgn = (-1)**(q+1) if conv == 'ours' else 1
                M[o2:o2+blk.shape[0], sl] += sgn*blk
            if q+1 < Qn:  # d part
                _, o2 = idx[(p, q+1)]
                blk = np.kron(np.eye(dimsC[p]), dA[q])
                sgn = 1 if conv == 'ours' else (-1)**p
                M[o2:o2+blk.shape[0], sl] += sgn*blk
        mats[n] = M
    return mats, idx
for conv in ['ours', 'BottTu']:
    mats, idx = Dmap(conv)
    ok2 = ok2 and all(np.allclose(mats[n+1] @ mats[n], 0) for n in range(len(mats)-1))
check("[2] D^2=0 for D=d+(-1)^{q+1}δ and for Bott–Tu D=δ+(-1)^p d (toy double complex)", ok2)
# sign twist ε_{p,q}=(-1)^{pq+p} intertwines: D_ours ∘ ε = ε ∘ D_BT
matsO, idx = Dmap('ours'); matsB, _ = Dmap('BottTu')
def eps_mat(n):
    sz = matsO[n].shape[1] if n in matsO else matsO[n-1].shape[0]
    E = np.zeros((sz, sz))
    for (p, q), (m, off) in idx.items():
        if m == n:
            s = (-1)**(p*q + p)
            for j in range(dimsC[p]*dimsA[q]): E[off+j, off+j] = s
    return E
ok2b = all(np.allclose(matsO[n] @ eps_mat(n), eps_mat(n+1) @ matsB[n]) for n in matsO)
check("[2] ε_{p,q}=(-1)^{pq+p} gives D_ours ε = ε D_BT (so on K^{k,0} the identifications differ by (-1)^k)", ok2b)

# ---------- [3] zig-zag sign ----------
def zigzag_sign(k, conv):
    # y_j ∈ K^{j,k-1-j}; d y_0 = ω, d y_{j+1} = δ y_j, c = δ y_{k-1}
    # find ε_j with Σ ε_j D y_j = ε_0*s0*ω + (coef)*c, return ratio so that ω ~ ratio * c
    # D y = sd(p,q) d y + sδ(p,q) δ y
    if conv == 'ours':
        sd = lambda p, q: 1; sdel = lambda p, q: (-1)**(q+1)
    else:
        sd = lambda p, q: (-1)**p; sdel = lambda p, q: 1
    eps = [1]
    for j in range(k-1):
        # coefficient of δ y_j: eps_j*sdel(j,k-1-j) + eps_{j+1}*sd(j+1,k-2-j) = 0
        eps.append(-eps[j]*sdel(j, k-1-j)/sd(j+1, k-2-j))
    coef_omega = eps[0]*sd(0, k-1)
    coef_c = eps[k-1]*sdel(k-1, 0)
    # coef_omega ω + coef_c c = D(...) ~ 0  =>  ω ~ -(coef_c/coef_omega) c
    return -coef_c/coef_omega
ok3 = all(zigzag_sign(k, 'ours') == (-1)**(k*(k-1)//2) for k in range(1, 9))
ok3b = all(zigzag_sign(k, 'BottTu') == (-1)**(k*(k+1)//2) for k in range(1, 9))
check("[3] ours: ω ~ (-1)^{k(k-1)/2} c (zig-zag), k=1..8", ok3)
check("[3] Bott–Tu: ω ~ (-1)^{k(k+1)/2} c, k=1..8", ok3b)

# ---------- [4] CP^1 hypercohomology via weights ----------
# line bundle: frame f1 = s * z^k * f0, weight offset o of f0.
class LB:
    def __init__(self, k, s, o, name): self.k, self.s, self.o, self.name = k, Fr(s), o, name
def pieces(L, W):
    """weight-W pieces of C^0 = L(U0)+L(U1) and C^1 = L(U01), in z-coefficients of f0.
    returns list of basis vectors for U0, U1 (as z-exponent n with coefficient factor), U01 exponent."""
    n = W - L.o
    U0 = [n] if n >= 0 else []
    m = L.k + L.o - W          # w^m f1 = s z^{k-m} f0, k-m = n
    U1 = [m] if m >= 0 else []
    return U0, U1, n
def cech_matrices(L, W):
    U0, U1, n = pieces(L, W)
    # C^0 basis: [U0 coeff a (of z^n f0), U1 coeff b (of w^m f1)]; δ(a,b) = (s*b) - a  (coefficient of z^n f0 on U01)
    row = []
    if U0: row.append(Fr(-1))
    if U1: row.append(L.s)
    return [row] if row else [[]], len(U0)+len(U1), 1
class Mor:
    """weight-preserving morphism L->L' acting on z^n f0 |-> lam(n) z^{n+shift} f0'"""
    def __init__(self, L, Lp, shift, lam): self.L, self.Lp, self.shift, self.lam = L, Lp, shift, lam
def mor_C0(M, W):
    L, Lp = M.L, M.Lp
    U0, U1, n = pieces(L, W); V0, V1, n2 = pieces(Lp, W)
    assert n2 == n + M.shift
    # matrix from C^0(L)_W -> C^0(L')_W
    cols = len(U0)+len(U1); rows = len(V0)+len(V1)
    A = [[Fr(0)]*cols for _ in range(rows)]
    lam = Fr(M.lam(n))
    c = 0
    if U0:
        if V0: A[0][c] = lam
        else: assert lam == 0, "U0 section not mapped to U0 section"
        c += 1
    if U1:
        # b w^m f1 = b s z^n f0 -> b s lam z^{n2} f0' = b s lam / s' * (w^{m'} f1')
        val = L.s*lam/Lp.s
        if V1: A[len(V0)][c] = val
        else: assert val == 0, "U1 section not mapped to U1 section"
    return A, rows, cols
def mor_C1(M, W):
    U0, U1, n = pieces(M.L, W)
    return [[Fr(M.lam(n))]]
def hyper(complex_terms, morphs, W):
    """complex K^0 -> K^1 -> ... (list of LB), morphs[q]: K^q -> K^{q+1}. total complex with
    K^{p,q} = C^p(K^q), D = d + (-1)^{q+1} δ.  returns dims of H^n for n = 0..len+1 at weight W, and D^2 check."""
    Q = len(complex_terms)
    # block sizes
    blocks = {}
    for q, L in enumerate(complex_terms):
        U0, U1, n = pieces(L, W)
        blocks[(0, q)] = len(U0)+len(U1)
        blocks[(1, q)] = 1
    tot = {}
    for nn in range(Q+1):
        tot[nn] = [(p, nn-p) for p in (0, 1) if 0 <= nn-p < Q]
    def offs(nn):
        o = {}; s = 0
        for b in tot[nn]: o[b] = s; s += blocks[b]
        return o, s
    mats = {}
    for nn in range(Q):
        o1, s1 = offs(nn); o2, s2 = offs(nn+1)
        M = [[Fr(0)]*s1 for _ in range(s2)]
        for (p, q) in tot[nn]:
            # δ part
            if p == 0:
                dm, _, _ = cech_matrices(complex_terms[q], W)
                sg = (-1)**(q+1)
                for j, v in enumerate(dm[0]):
                    M[o2[(1, q)]][o1[(0, q)]+j] += sg*v
            # d part
            if q+1 < Q:
                if p == 0:
                    A, r, c = mor_C0(morphs[q], W)
                else:
                    A = mor_C1(morphs[q], W); r, c = 1, 1
                for i in range(r):
                    for j in range(c):
                        M[o2[(p, q+1)]+i][o1[(p, q)]+j] += A[i][j]
        mats[nn] = (M, s1, s2)
    dims = []
    for nn in range(Q+1):
        _, s = offs(nn)
        rin = rank(mats[nn-1][0]) if nn-1 in mats and mats[nn-1][1] > 0 and s > 0 else 0
        rout = rank(mats[nn][0]) if nn in mats and mats[nn][2] > 0 and s > 0 else 0
        dims.append(s - rin - rout)
    # D^2
    d2ok = True
    for nn in range(Q-1):
        A, _, _ = mats[nn]; B, _, _ = mats[nn+1]
        if A and A[0] and B and B[0]:
            prod = [[sum(B[i][k]*A[k][j] for k in range(len(A))) for j in range(len(A[0]))] for i in range(len(B))]
            d2ok = d2ok and all(v == 0 for r in prod for v in r)
    return dims, d2ok
def total_dims(terms, morphs, Wrange=range(-40, 41)):
    tot = None; d2 = True
    for W in Wrange:
        d, ok = hyper(terms, morphs, W); d2 = d2 and ok
        tot = d if tot is None else [a+b for a, b in zip(tot, d)]
    return tot, d2
# O(k): f1 = e_1 = z^k e_0
ok4 = True
for k in range(-6, 7):
    d, _ = total_dims([LB(k, 1, 0, 'O(k)')], [])
    exp = [max(k+1, 0), max(-k-1, 0)]
    ok4 = ok4 and d == exp
check("[4] CP^1: dim H^0(O(k))=max(k+1,0), dim H^1(O(k))=max(-k-1,0), k=-6..6", ok4)
# holomorphic de Rham: O -> Ω^1. Ω^1: f0 = dz (weight 1), f1 = dw = -z^{-2} dz
O = LB(0, 1, 0, 'O'); Om1 = LB(-2, -1, 1, 'Omega1')
dmor = Mor(O, Om1, -1, lambda n: n)
d, d2 = total_dims([O, Om1], [dmor])
check("[4] CP^1 holomorphic de Rham: H^k(Ω^•) = (1,0,1), D^2=0  got %s" % d, d == [1, 0, 1] and d2)
# O(m) --V--> T⊗O(m), V = z∂_z : T⊗O(m) frame f0' = ∂_z⊗e0 (weight -1), f1' = ∂_w⊗e1 = -z^{m+2} f0'
ok4b = True
for m in range(-5, 6):
    L = LB(m, 1, 0, 'O(m)'); TL = LB(m+2, -1, -1, 'T(m)')
    V = Mor(L, TL, 1, lambda n: 1)
    d, d2 = total_dims([L, TL], [V])
    ok4b = ok4b and d == [0, 2, 0] and d2
    Z = Mor(L, TL, 1, lambda n: 0)
    d0, _ = total_dims([L, TL], [Z])
    h = lambda kk: (max(kk+1, 0), max(-kk-1, 0))
    exp0 = [h(m)[0], h(m)[1] + h(m+2)[0], h(m+2)[1]]
    ok4b = ok4b and d0 == exp0
    ok4b = ok4b and (d0[0]-d0[1]+d0[2]) == -2 and (d[0]-d[1]+d[2]) == -2
check("[4] CP^1, σ=0: V=z∂_z gives HH=(0,2,0); V=0 gives direct sum; both χ=-2, m=-5..5", ok4b)

# ---------- [5] CP^1 integrals ----------
def chi(r):  # smooth step: 0 for r<=1/2, 1 for r>=2
    def f(t): return np.where(t > 0, np.exp(-1/np.maximum(t, 1e-300)), 0.0)
    a = f(r-0.5); b = f(2-r)
    return a/(a+b)
# ω|_{U0} = dρ1 ∧ (1/2πi) dlog z^k ; compute dx∧dy coefficient numerically on a grid
def omega_integral(k, n=1601, R=2.5):
    xs = np.linspace(-R, R, n); h = xs[1]-xs[0]
    X, Y = np.meshgrid(xs, xs, indexing='ij')
    Z = X + 1j*Y
    Rr = np.abs(Z)
    rho = chi(Rr)
    drx = np.gradient(rho, h, axis=0); dry = np.gradient(rho, h, axis=1)
    # a = (k/2πi) dz/z = (k/2πi)(dx + i dy)/z ; dρ∧a = (ρ_x dx + ρ_y dy)∧(a_x dx + a_y dy) = (ρ_x a_y - ρ_y a_x) dx∧dy
    with np.errstate(divide='ignore', invalid='ignore'):
        ax = k/(2j*np.pi)/Z; ay = k/(2j*np.pi)*1j/Z
    with np.errstate(invalid='ignore'):
        coef = np.where(Rr > 0.3, drx*ay - dry*ax, 0)
    return np.sum(coef)*h*h
ok5 = True
for k in [1, 2, -1, 3]:
    I = omega_integral(k)
    ok5 = ok5 and abs(I - k) < 2e-3
    print("      k=%d: ∫ dρ1∧(1/2πi)dlog z^k = %.6f%+.6fi" % (k, I.real, I.imag))
check("[5] CP^1: zig-zag 2-form of (1/2πi)dlog z^k integrates to k", ok5)
# Fubini–Study: (1/π) ∫ dxdy/(1+r^2)^2 = 1  (radial)
rr = np.linspace(0, 2000, 2000001)
fs = 2*np.trapezoid(rr/(1+rr**2)**2, rr)
check("[5] ∫_{CP^1} ω_FS = 1 (numerical %.6f)" % fs, abs(fs-1) < 1e-5)

# ---------- [6] Dolbeault representative of dz/z ∈ H^1(Ω^1) ----------
# α = -∂̄ρ1 ∧ dz/z ; ∂̄ρ1 = (ρ_x + i ρ_y)/2 dz̄ ; dz̄∧dz = 2i dx∧dy
def dol_integral(n=1601, R=2.5):
    xs = np.linspace(-R, R, n); h = xs[1]-xs[0]
    X, Y = np.meshgrid(xs, xs, indexing='ij'); Z = X+1j*Y; Rr = np.abs(Z)
    rho = chi(Rr)
    drx = np.gradient(rho, h, axis=0); dry = np.gradient(rho, h, axis=1)
    with np.errstate(divide='ignore', invalid='ignore'):
        coef = np.where(Rr > 0.3, -(drx + 1j*dry)/2/Z*(2j), 0)   # -∂̄ρ∧dz/z = -(∂_z̄ ρ)/z dz̄∧dz
    return np.sum(coef)*h*h
I6 = dol_integral()
print("      ∫ α = %.6f%+.6fi  (expect -2πi = %.6fi)" % (I6.real, I6.imag, -2*np.pi))
check("[6] Dolbeault representative of Čech class dz/z has ∫ = -2πi", abs(I6 - (-2j*np.pi)) < 1e-2)

# ---------- [7] Pic^0 of E_τ ----------
ok7 = True
for _ in range(5):
    u = rng.uniform(-1, 1); v = rng.uniform(0.3, 2); tau = u+1j*v
    # integral basis α1 = dx - (u/v) dy (periods 1,0), α2 = dy/v (periods 0,1)
    def periods(a, b): return (a*1 + b*0, a*u + b*v)   # ∫ over γ1 = [0,1], γ2 = [0,τ]
    p1 = periods(1, -u/v); p2 = periods(0, 1/v)
    ok7 = ok7 and np.allclose(p1, (1, 0)) and np.allclose(p2, (0, 1))
    # (0,1)-parts: dx -> dz̄/2, dy -> (i/2) dz̄
    c1 = 0.5 + (-u/v)*0.5j; c2 = (1/v)*0.5j
    base = 1j/(2*v)
    ok7 = ok7 and np.isclose(c2, base) and np.isclose(c1, -tau*base)
check("[7] E_τ: image of H^1(Z) in H^{0,1}=C dz̄ is (i/2v)(Z+Zτ)·dz̄ (5 random τ)", ok7)

# ---------- [8] Euler characteristics ----------
chiO = lambda k: k+1
ok8 = all(chiO(m) - chiO(m+2) == -2 for m in range(-20, 21)) and (chiO(0) - chiO(-2) == 2)
check("[8] Σ_b(-1)^b χ(Λ^bT⊗O(m)) = -2 on CP^1; χ(O)-χ(Ω^1)=2=χ(S^2)", ok8)

# ---------- [9] S^1 ----------
# U0 = S^1 \ {θ=π}, θ∈(-π,π); U1 = S^1 \ {θ=0}, θ'∈(0,2π). f0 = θ/2π, f1 = θ'/2π.
up = 0.7; low = -0.7     # points of U01: upper arc θ=0.7, lower arc θ=-0.7 (θ'=2π-0.7)
c_up = (up)/(2*np.pi) - up/(2*np.pi)
c_low = (low+2*np.pi)/(2*np.pi) - low/(2*np.pi)
check("[9] S^1: c01 = f1 - f0 = 0 (upper arc), 1 (lower arc)", np.isclose(c_up, 0) and np.isclose(c_low, 1))

# ---------- [10] S^2 の 4 つの開半球（§3）での生成元の符号 ----------
# Ψ^{-1}[c] = Σ_{l,m} c_{lmi} dρ_l∧dρ_m（\eqref{B:eq:inv2}）を外向きの向きで積分
v = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
def fb(t): return np.where(t > 0.1, np.exp(-1/np.maximum(t-0.1, 1e-12)), 0.)
def rho4(Xp):
    p = np.stack([fb(Xp @ vi) for vi in v]); return p/p.sum(0)
def psign(t):
    t = list(t); s = 1
    for i in range(len(t)):
        for j in range(i+1, len(t)):
            if t[i] > t[j]: s = -s
    return s
Nn = 600
th = np.linspace(1e-4, np.pi-1e-4, Nn); ph = np.linspace(0, 2*np.pi, 2*Nn, endpoint=False)
T, P = np.meshgrid(th, ph, indexing='ij'); hh = 1e-5
def Xs(T, P): return np.stack([np.sin(T)*np.cos(P), np.sin(T)*np.sin(P), np.cos(T)], -1)
Rt = (rho4(Xs(T+hh, P))-rho4(Xs(T-hh, P)))/(2*hh); Rp = (rho4(Xs(T, P+hh))-rho4(Xs(T, P-hh)))/(2*hh)
idx = np.argmax(np.stack([Xs(T, P) @ vi for vi in v]), 0)
res = {}
for gen in [(1,2,3), (0,1,2)]:
    coef = np.zeros_like(T)
    for i in range(4):
        for l in range(4):
            for m in range(4):
                if len({l, m, i}) == 3 and tuple(sorted((l, m, i))) == gen:
                    coef += (idx == i)*psign((l, m, i))*(Rt[l]*Rp[m]-Rp[l]*Rt[m])
    res[gen] = coef.sum()*(th[1]-th[0])*(ph[1]-ph[0])
print("      ∫Ψ^{-1}[e_123] = %.6f, ∫Ψ^{-1}[e_012] = %.6f (outward orientation)" % (res[(1,2,3)], res[(0,1,2)]))
check("[10] S^2 tetrahedral cover: generator c_123=1 ↦ ∫ = -1, c_012=1 ↦ +1", abs(res[(1,2,3)]+1) < 1e-3 and abs(res[(0,1,2)]-1) < 1e-3)

print("\nALL OK" if ok_all else "\nSOME CHECKS FAILED")
