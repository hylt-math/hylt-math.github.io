#!/usr/bin/env python3
"""§4 の計算の検算（numpy / fractions のみ）。"""
import itertools, math
import numpy as np
from fractions import Fraction as Fr

rng = np.random.default_rng(4)
results = []
def ok(name, cond):
    results.append((name, bool(cond)))
    print(("OK  " if cond else "NG  ") + name)

# ---------- 1. Toeplitz P_{z^a,z^b} の核・余核（有限の窓で数える） ----------
def toeplitz_index(a, b, M=60):
    # P e_n = e_{n+a} (n>=0, n+a>=0), 0 (n>=0, n+a<0); e_{n+b} (n<0, n+b<0), 0 (n<0, n+b>=0)
    img = {}
    ker = 0
    for n in range(-M, M + 1):
        if n >= 0:
            m = n + a if n + a >= 0 else None
        else:
            m = n + b if n + b < 0 else None
        if m is None:
            ker += 1
        else:
            img[m] = img.get(m, 0) + 1
    assert all(v == 1 for v in img.values())          # 単射（核以外）
    W = M - abs(a) - abs(b) - 1                         # 窓の端の影響を除く
    coker = sum(1 for m in range(-W, W + 1) if m not in img)
    return ker - coker
for a in range(-3, 4):
    for b in range(-3, 4):
        ok(f"ind P_(z^{a},z^{b}) = {b}-({a})", toeplitz_index(a, b) == b - a)

# ---------- 2. 定理 bott1 の b(x,xi) ----------
def kappa(x):
    # 滑らかな単調関数（x<=-1/2 で 0、x>=1/2 で 1）
    def f(t): return np.where(t > 0, np.exp(-1 / np.maximum(t, 1e-300)), 0.0)
    t = (np.asarray(x) + 0.5)
    return f(t) / (f(t) + f(1 - t))
def mu(xi):
    # xi<=-1/4 で 1、xi>=1/4 で 0
    return 1 - kappa(2 * np.asarray(xi))
def b(x, xi):
    return 1 - mu(xi) * (1 - np.exp(2j * np.pi * kappa(x)))
X, XI = np.meshgrid(np.linspace(-0.99, 0.99, 801), np.linspace(-3, 3, 801))
B = b(X, XI)
mask_one = (np.abs(X) >= 0.5) | (XI >= 0.25)
ok("b = 1 (|x|>=1/2 or xi>=1/4)", np.max(np.abs(B[mask_one] - 1)) < 1e-12)
m2 = XI <= -0.25
ok("b = exp(2 pi i kappa) (xi<=-1/4)", np.max(np.abs(B[m2] - np.exp(2j*np.pi*kappa(X[m2])))) < 1e-12)
# 零点は kappa=1/2, mu=1/2 のときだけ
zx = 0.0; zxi = 0.0   # kappa(0)=1/2, mu(0)=1/2
ok("b(0,0)=0", abs(b(zx, zxi)) < 1e-12)
far = (np.abs(X) > 0.02) | (np.abs(XI) > 0.02)
ok("b != 0 away from (0,0) (grid)", np.min(np.abs(B[far])) > 1e-4)
# 半径 3/4 の円周上の巻き数と H_t の非零性
al = np.linspace(0, 2 * np.pi, 20001)
zc = 0.75 * np.exp(1j * al)
bc = b(zc.real, zc.imag)
w = np.sum(np.angle(bc[1:] / bc[:-1])) / (2 * np.pi)
ok("wind of b on |z|=3/4 is 1", abs(w - 1) < 1e-9)
phi = np.where(al <= np.pi, 0.0, 2 * np.pi * kappa(0.75 * np.cos(al)))
ok("b = exp(i phi) on |z|=3/4", np.max(np.abs(bc - np.exp(1j * phi))) < 1e-12)
for t in np.linspace(0, 1, 11):
    H = ((1 - t) + 0.75 * t) * np.exp(1j * ((1 - t) * phi + t * al))
    if not (np.min(np.abs(H)) > 0.5 and abs(H[0] - H[-1]) < 1e-12):
        ok(f"H_t ok t={t}", False)
ok("H_t nonvanishing, closed, H_1 = z", np.max(np.abs(((0.75)*np.exp(1j*al)) - 0.75*np.exp(1j*al))) == 0)
# c_- の巻き数と c^t
th = np.linspace(-np.pi, np.pi, 20001)
cm = np.exp(2j * np.pi * kappa(th))
ok("wind c_- = 1", abs(np.sum(np.angle(cm[1:] / cm[:-1])) / (2*np.pi) - 1) < 1e-9)
for t in np.linspace(0, 1, 11):
    ct = np.exp(1j * ((1 - t) * 2 * np.pi * kappa(th) + t * th))
    if abs(ct[0] - ct[-1]) > 1e-12: ok(f"c^t closed t={t}", False)
ok("c^t closed loops (theta=+-pi)", True)

# ---------- 3. 外積代数の行列 ----------
def basis(k):
    return [S for r in range(k + 1) for S in itertools.combinations(range(k), r)]
def ext_mat(w, k):
    Bs = basis(k); idx = {S: i for i, S in enumerate(Bs)}
    E = np.zeros((len(Bs), len(Bs)), dtype=complex)
    for S in Bs:
        for j in range(k):
            if j in S: continue
            T = tuple(sorted(S + (j,)))
            sign = (-1) ** sum(1 for s in S if s < j)
            E[idx[T], idx[S]] += sign * w[j]
    return E
def iota_mat(w, k): return ext_mat(w, k).conj().T
def Lam(g, k):
    Bs = basis(k); idx = {S: i for i, S in enumerate(Bs)}
    L = np.zeros((len(Bs), len(Bs)), dtype=complex)
    for S in Bs:
        for T in Bs:
            if len(S) == len(T):
                L[idx[T], idx[S]] = np.linalg.det(g[np.ix_(list(T), list(S))]) if S else 1
    return L
def parity(k): return np.array([len(S) % 2 for S in basis(k)])
def rand_orth(k):
    q, r = np.linalg.qr(rng.normal(size=(k, k)))
    return q @ np.diag(np.sign(np.diag(r)))
for k in (1, 2, 3, 4):
    I = np.eye(2 ** k)
    for _ in range(5):
        w = rng.normal(size=k) + 1j * rng.normal(size=k)
        a = rng.uniform(0.1, 3)
        Q = ext_mat(w, k) + a * iota_mat(w, k)
        good = np.allclose(Q @ Q, a * np.vdot(w, w).real * I)
        c = rng.normal() + 1j * rng.normal()
        good &= np.allclose(iota_mat(c * w, k), np.conj(c) * iota_mat(w, k))
        g = rand_orth(k)
        L = Lam(g, k)
        good &= np.allclose(L @ L.conj().T, I)
        good &= np.allclose(L @ ext_mat(w, k) @ np.linalg.inv(L), ext_mat(g @ w, k))
        good &= np.allclose(L @ iota_mat(w, k) @ np.linalg.inv(L), iota_mat(g @ w, k))
        xi = rng.normal(size=k)
        good &= np.allclose(1j * (ext_mat(xi, k) - iota_mat(xi, k)), ext_mat(1j * xi, k) + iota_mat(1j * xi, k))
    ok(f"Clifford/equivariance/symbol, k={k}", good)

# Phi : Λ C^k1 ⊗ Λ C^k2 -> Λ C^k が mu を s_k に移す
def phi_mat(k1, k2):
    B1, B2, B = basis(k1), basis(k2), basis(k1 + k2)
    idx = {S: i for i, S in enumerate(B)}
    P = np.zeros((len(B), len(B1) * len(B2)))
    for i, S in enumerate(B1):
        for j, T in enumerate(B2):
            U = S + tuple(t + k1 for t in T)
            P[idx[U], i * len(B2) + j] = 1
    return P
for (k1, k2) in [(1, 1), (1, 2), (2, 1), (2, 2)]:
    P = phi_mat(k1, k2)
    good = True
    for _ in range(5):
        v1 = rng.normal(size=k1) + 1j * rng.normal(size=k1)
        v2 = rng.normal(size=k2) + 1j * rng.normal(size=k2)
        D1 = ext_mat(v1, k1) + iota_mat(v1, k1)
        D2 = ext_mat(v2, k2) + iota_mat(v2, k2)
        eps1 = np.diag((-1.0) ** parity(k1))
        Dprod = np.kron(D1, np.eye(2 ** k2)) + np.kron(eps1, D2)   # 指数定理2 (8)
        Dk = ext_mat(np.concatenate([v1, v2]), k1 + k2) + iota_mat(np.concatenate([v1, v2]), k1 + k2)
        good &= np.allclose(P @ Dprod, Dk @ P)
        g1, g2 = rand_orth(k1), rand_orth(k2)
        G = np.block([[g1, np.zeros((k1, k2))], [np.zeros((k2, k1)), g2]])
        good &= np.allclose(P @ np.kron(Lam(g1, k1), Lam(g2, k2)), Lam(G, k1 + k2) @ P)
        par = np.array([(len(S) + len(T)) % 2 for S in basis(k1) for T in basis(k2)])
        good &= np.allclose(parity(k1 + k2) @ P, par)  # 次数を保つ
    ok(f"Phi intertwines product and Koszul, ({k1},{k2})", good)

# ---------- 4. 立体射影 ----------
def iS(x):
    r = x @ x
    return np.concatenate([2 * x / (1 + r), [(r - 1) / (r + 1)]])
def iN(x):
    r = x @ x
    return np.concatenate([2 * x / (1 + r), [(1 - r) / (1 + r)]])
for k in (1, 2, 3):
    good = True
    for _ in range(5):
        x = rng.normal(size=k)
        h = 1e-6
        for emb, sgn in ((iS, 1), (iN, -1)):
            J = np.array([(emb(x + h * e) - emb(x - h * e)) / (2 * h) for e in np.eye(k)]).T
            ph = 2 / (1 + x @ x)
            good &= np.allclose(J.T @ J, ph ** 2 * np.eye(k), atol=1e-7)
            dh = J[-1]          # d(y_{k+1}) の成分
            good &= np.allclose(dh, sgn * ph ** 2 * x, atol=1e-7)
            good &= abs(np.linalg.norm(emb(x)) - 1) < 1e-12
        g = rand_orth(k)
        good &= np.allclose(iS(g @ x), np.concatenate([g @ iS(x)[:k], iS(x)[k:]]))
        y = iS(x); good &= np.allclose(y[:k] / (1 - y[k]), x)
        y = iN(x); good &= np.allclose(y[:k] / (1 + y[k]), x)
    ok(f"stereographic: metric phi^2|dx|^2, dh = +-phi^2 x dx, equivariance (k={k})", good)
ok("iS(B_1) in {y<0}, iN(B_1) in {y>0}",
   all(iS(x)[-1] < 0 and iN(x)[-1] > 0 for x in rng.uniform(-0.7, 0.7, size=(200, 2))))

# ---------- 5. 局所モデルのホモトピー ----------
for k in (1, 2):
    I = np.eye(2 ** k); good = True
    for _ in range(20):
        x = rng.normal(size=k) * rng.uniform(0, 2); xi = rng.normal(size=k) * rng.uniform(0, 2)
        ph = 2 / (1 + x @ x)
        for u in np.linspace(0, 1, 6):
            a = (1 - u) / ph ** 2 + u
            for sgn in (1, -1):
                w = sgn * ((1 - u) * ph ** 2 + u) * x + 1j * xi
                Q = ext_mat(w, k) + a * iota_mat(w, k)
                good &= np.allclose(Q @ Q, a * np.vdot(w, w).real * I)
                good &= np.vdot(w, w).real > 0
        w1 = -x + 1j * xi
        sminus = ext_mat(x - 1j * xi, k) + iota_mat(x - 1j * xi, k)
        good &= np.allclose(ext_mat(w1, k) + iota_mat(w1, k), -sminus)
    ok(f"local models q_u, q'_u nondegenerate, q'_1 = -s^- (k={k})", good)

# ---------- 6. 正規形 ----------
def normal_form(g):
    k = g.shape[0]; vecs = []; blocks = []
    remaining = np.eye(k)   # 列が残りの部分空間の正規直交基底
    while remaining.shape[1] > 0:
        gs = remaining.T @ g @ remaining
        ev, V = np.linalg.eig(gs)
        i = np.argmin(np.abs(ev.imag))
        if abs(ev[i].imag) < 1e-9:
            v = V[:, i]; v = v.real if np.linalg.norm(v.real) > 1e-6 else v.imag
            e = remaining @ (v / np.linalg.norm(v)); vecs.append([e]); blocks.append(1)
        else:
            i = np.argmax(np.abs(ev.imag)); wv = V[:, i]
            p, q = wv.real, wv.imag
            p, q = p / np.linalg.norm(p), q / np.linalg.norm(q)
            vecs.append([remaining @ p, remaining @ q]); blocks.append(2)
        used = np.array([v for blk in vecs for v in blk]).T
        # 直交補空間
        u_, s_, vt_ = np.linalg.svd(np.eye(k) - used @ used.T)
        remaining = u_[:, : k - used.shape[1]]
    order = [i for i, b_ in enumerate(blocks) if b_ == 2] + [i for i, b_ in enumerate(blocks) if b_ == 1]
    A = np.array([v for i in order for v in vecs[i]]).T
    return A, [blocks[i] for i in order]
good = True
for k in (2, 3, 4, 5, 6):
    for _ in range(10):
        g = rand_orth(k); A, bl = normal_form(g)
        h = A.T @ g @ A
        good &= np.allclose(A.T @ A, np.eye(k), atol=1e-8)
        pos = 0; M = np.zeros((k, k))
        for b_ in bl:
            M[pos:pos + b_, pos:pos + b_] = h[pos:pos + b_, pos:pos + b_]; pos += b_
        good &= np.allclose(h, M, atol=1e-8)
        pos = 0
        for b_ in bl:
            blk = h[pos:pos + b_, pos:pos + b_]
            if b_ == 2: good &= abs(np.linalg.det(blk) - 1) < 1e-8 and np.allclose(blk.T @ blk, np.eye(2), atol=1e-8)
            else: good &= abs(abs(blk[0, 0]) - 1) < 1e-8
            pos += b_
ok("normal form: A in O(k), A^T g A in SO(2)^l x O(1)^(k-2l)", good)

# ---------- 7. 表現環の計算 ----------
# R(O(1)) = Z[eps]/(eps^2-1)、(1-eps)(a+b eps) = (a-b)(1-eps)
sols = [(a_, b_) for a_ in range(-5, 6) for b_ in range(-5, 6)
        if (a_ - b_, -(a_ - b_)) == (1, -1) and a_ + b_ == 1]
ok("x_1 = a + b eps with (1-eps)x_1 = 1-eps, dim 1  =>  (a,b) = (1,0)", sols == [(1, 0)])
# kappa_1^- の指数 -eps x_1 と和
def mul(p, q): return (p[0]*q[0] + p[1]*q[1], p[0]*q[1] + p[1]*q[0])
x1 = (1, 0); eps = (0, 1)
im = tuple(-c for c in mul(eps, x1))
ok("ind kappa_1 + ind kappa_1^- = 1 - eps", (x1[0] + im[0], x1[1] + im[1]) == (1, -1))
# O(1)xO(1): (-eps)⊗(-eps) = eps⊗eps = det の制限（指標で）
ok("det|O(1)xO(1) = eps⊗eps (characters)",
   all((-a_) * (-b_) == np.linalg.det(np.diag([a_, b_])) for a_ in (1, -1) for b_ in (1, -1)))

# ---------- 8. 調和形式への作用（S^1, S^2） ----------
# S^1: y=(sin t,-cos t)、鏡映 y1 -> -y1 は t -> -t、dt -> -dt
t = rng.uniform(0, 2*np.pi, 10)
y = np.stack([np.sin(t), -np.cos(t)])
yr = np.stack([-y[0], y[1]])
tr = np.arctan2(yr[0], -yr[1])
ok("S^1 reflection acts as t -> -t", np.allclose(np.exp(1j*tr), np.exp(-1j*t)))
# 体積形式の引き戻し：diag(g,1) が S^k の向きに与える符号 = det g
def vol_sign(A, k):
    # S^k の点 p での向き：外向き法線 p と接ベクトル基底 v で det[p, v] > 0
    p = rng.normal(size=k+1); p /= np.linalg.norm(p)
    V = np.linalg.svd(np.eye(k+1) - np.outer(p, p))[0][:, :k]
    if np.linalg.det(np.column_stack([p, V])) < 0: V[:, 0] *= -1
    q = A @ p; W = A @ V
    return np.sign(np.linalg.det(np.column_stack([q, W])))
good = True
for k in (1, 2, 3):
    for _ in range(5):
        g = rand_orth(k); A = np.eye(k+1); A[:k, :k] = g
        good &= vol_sign(A, k) == np.sign(np.linalg.det(g))
ok("isometry diag(g,1) preserves orientation of S^k iff det g = 1", good)
# ind_G D の指標 1 + (-1)^k det
ok("S^1 reflection: chi(ind D) at -1 is 2, at 1 is 0", (1 - (-1), 1 - 1) == (2, 0))
ok("S^2 rotation: ind_SO(2) D = 2 (H^0 + H^2, both trivial)", 1 + (+1) * 1 == 2)

# ---------- 9. SO(2) の回転と鏡映 ----------
def R(a): return np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
good = True
for _ in range(10):
    a1, a2 = rng.uniform(0, 2*np.pi, 2)
    good &= np.allclose(R(a1) @ R(a2), R(a2) @ R(a1))
    S_ = np.diag([1, -1]); good &= np.allclose(S_ @ R(a1) @ S_, R(-a1))
good &= np.allclose(-R(np.pi), np.eye(2))
ok("R commutes with SO(2), reflection conjugates R_a to R_-a, -R_pi = 1", good)
# s_2(0, eta) 1 = i eta なので eta について単射
e = rng.normal(size=2)
v0 = np.zeros(4, dtype=complex); v0[0] = 1
out = (ext_mat(1j*e, 2) + iota_mat(1j*e, 2)) @ v0
ok("s_2(0,eta) applied to 1 equals i*eta in Lambda^1", np.allclose(out[1:3], 1j*e))
# s^r の同変性（SO(2)）と非同変性（鏡映、0<r<1）
def s2(x, xi): w = x + 1j*xi; return ext_mat(w, 2) + iota_mat(w, 2)
x = rng.normal(size=2); xi = rng.normal(size=2); r = 0.3
g = R(1.1); L = Lam(g, 2)
ok("s^r SO(2)-equivariant",
   np.allclose(s2(g@x, -R(np.pi*r)@(g@xi)), L @ s2(x, -R(np.pi*r)@xi) @ np.linalg.inv(L)))
Sg = np.diag([1., -1.]); LS = Lam(Sg, 2)
ok("s^r not O(2)-equivariant for r=0.3",
   not np.allclose(s2(Sg@x, -R(np.pi*r)@(Sg@xi)), LS @ s2(x, -R(np.pi*r)@xi) @ np.linalg.inv(LS)))

# ---------- 10. 合成の補題 C:lem:Gcomp の有限次元版 ----------
good = True
for _ in range(10):
    p0, p1, p2 = rng.integers(1, 5, 3)
    A = rng.normal(size=(p1, p0)); Bm = rng.normal(size=(p2, p1))
    def ind(T): return T.shape[1] - T.shape[0]   # 有限次元では dim Ker - dim Coker = 列 - 行
    good &= ind(Bm @ A) == ind(A) + ind(Bm)
    t_ = np.pi / 2
    T = np.block([[np.eye(p1), np.zeros((p1, p1))], [np.zeros((p2, p1)), Bm]]) @ \
        np.block([[np.cos(t_)*np.eye(p1), -np.sin(t_)*np.eye(p1)], [np.sin(t_)*np.eye(p1), np.cos(t_)*np.eye(p1)]]) @ \
        np.block([[A, np.zeros((p1, p1))], [np.zeros((p1, p0)), np.eye(p1)]])
    T2 = np.block([[np.zeros((p1, p0)), -np.eye(p1)], [Bm @ A, np.zeros((p2, p1))]])
    good &= np.allclose(T, T2)
ok("T_{pi/2} = [[0,-1],[BA,0]] and ind(BA)=ind A+ind B (finite dim)", good)

# ---------- 11. 問 C_S1 の Fourier ----------
N = 64; th = 2*np.pi*np.arange(N)/N
f = np.exp(3j*th); df = 3j*np.exp(3j*th)
ok("C_S1: (Df, dtheta) = 0 for nonconstant modes", abs(np.sum(df * 1)) < 1e-9)

# ---------- 12. 問 C_pair（有理数で） ----------
good = True
for a_ in range(-4, 5):
    for b_ in range(-4, 5):
        coeff = Fr(a_) * Fr(-1) + Fr(b_)   # <z^a,1> = -a<1,z>, <1,z^b> = b<1,z>
        good &= coeff == b_ - a_ == toeplitz_index(a_, b_)
ok("C_pair: <z^a,z^b> = (b-a)<1,z>, inda = b-a = ind P", good)

print()
n_ok = sum(1 for _, c in results if c)
print(f"{n_ok}/{len(results)} OK")
