# 指数定理 第5巻 担当 D（§6〜§7）の検算。numpy のみ使用。
import itertools
import numpy as np
from math import pi, factorial

rng = np.random.default_rng(7)
ok = True
def chk(name, cond):
    global ok
    print(("OK   " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

def expm(M):
    """scaling and squaring + Taylor"""
    nrm = np.linalg.norm(M, 1)
    k = max(0, int(np.ceil(np.log2(nrm + 1e-300))) + 4)
    X = M / 2**k
    E = np.eye(M.shape[0], dtype=complex); T = np.eye(M.shape[0], dtype=complex)
    for j in range(1, 30):
        T = T @ X / j; E = E + T
    for _ in range(k):
        E = E @ E
    return E

# ---------- Λ(R^q) ⊗ End(C^{p|r}) を Λ⊗E 上の作用素で実現する ----------
class Super:
    def __init__(self, q, p, r):
        self.q, self.p, self.r = q, p, r
        self.monos = [m for k in range(q + 1) for m in itertools.combinations(range(q), k)]
        self.idx = {m: i for i, m in enumerate(self.monos)}
        self.N = len(self.monos) * (p + r)
        self.par = np.array([0] * p + [1] * r)
    def pos(self, m, e):
        return self.idx[m] * (self.p + self.r) + e
    def form(self, i):
        """dx_i ∧ （左から）"""
        M = np.zeros((self.N, self.N), dtype=complex)
        for m in self.monos:
            if i in m: continue
            s = sum(1 for j in m if j < i)
            new = tuple(sorted(m + (i,)))
            for e in range(self.p + self.r):
                M[self.pos(new, e), self.pos(m, e)] = (-1) ** s
        return M
    def endo(self, a, parity):
        """a ∈ End E（斉次、偶奇 parity）：ω⊗e ↦ (-1)^{|a||ω|} ω⊗ae"""
        M = np.zeros((self.N, self.N), dtype=complex)
        for m in self.monos:
            sg = (-1) ** (parity * len(m))
            i0 = self.pos(m, 0)
            M[i0:i0 + self.p + self.r, i0:i0 + self.p + self.r] = sg * a
        return M
    def str_component(self, X, m):
        """X を 1⊗e に施したものの ω_m⊗e 成分の超トレース（係数 of dx^m）"""
        s = 0
        for e in range(self.p + self.r):
            s += (-1) ** self.par[e] * X[self.pos(m, e), self.pos((), e)]
        return s

# ---------- 1. κ の因子 ----------
kappa = -1j / (2 * pi)
chk("(4π)^{-1}(-2i) = κ", abs((1 / (4 * pi)) * (-2j) - kappa) < 1e-15)
chk("(2πi)^{-1} = κ", abs(1 / (2j * pi) - kappa) < 1e-15)

# ---------- 2. 問 D_bott ----------
S = Super(2, 1, 1)
dx, dy = S.form(0), S.form(1)
Ep = np.array([[0, 1], [0, 0]], dtype=complex)   # e_- -> e_+
Em = np.array([[0, 0], [1, 0]], dtype=complex)   # e_+ -> e_-
def bott_ops(x, y, t):
    z, zb = x + 1j * y, x - 1j * y
    V = S.endo(zb * Ep + z * Em, 1)
    dz, dzb = dx + 1j * dy, dx - 1j * dy
    dV = dzb @ S.endo(Ep, 1) + dz @ S.endo(Em, 1)
    A2 = t * V @ V + np.sqrt(t) * dV          # [d, V] = dV
    return V, A2
maxerr_ch = maxerr_eta = 0
for _ in range(6):
    x, y, t = rng.normal(), rng.normal(), rng.uniform(0.2, 3)
    V, A2 = bott_ops(x, y, t)
    E = expm(-A2)
    ch = S.str_component(E, (0, 1)) / (2j * pi)
    maxerr_ch = max(maxerr_ch, abs(ch - (-t / pi) * np.exp(-t * (x * x + y * y))))
    X = (V / (2 * np.sqrt(t))) @ E
    eta_dy = S.str_component(X, (1,)) / (2j * pi)
    eta_dx = S.str_component(X, (0,)) / (2j * pi)
    g = np.exp(-t * (x * x + y * y)) / (2 * pi)
    maxerr_eta = max(maxerr_eta, abs(eta_dy - g * x), abs(eta_dx + g * y))
chk("D_bott(a) ch(A_t) = -(t/π)e^{-t|z|^2} dx∧dy", maxerr_ch < 1e-10)
chk("D_bott(c) η_t = (1/2π)e^{-t|z|^2}(x dy - y dx)", maxerr_eta < 1e-10)
# (b) 積分
for t in (0.3, 1.0, 5.0):
    r = np.linspace(0, 30 / np.sqrt(t), 200001)
    f = -(t / pi) * np.exp(-t * r * r) * 2 * pi * r
    I = np.sum((f[1:] + f[:-1]) / 2 * np.diff(r))
    chk(f"D_bott(b) ∫ch(A_t) = -1 (t={t})", abs(I + 1) < 1e-6)
# (c) 超越公式 d/dt ch = -dη を数値微分で
def ch_f(x, y, t): return -(t / pi) * np.exp(-t * (x * x + y * y))
def eta_f(x, y, t):
    g = np.exp(-t * (x * x + y * y)) / (2 * pi); return (-g * y, g * x)  # (dx 成分, dy 成分)
h = 1e-5; err = 0
for _ in range(5):
    x, y, t = rng.normal(), rng.normal(), rng.uniform(0.2, 3)
    dch = (ch_f(x, y, t + h) - ch_f(x, y, t - h)) / (2 * h)
    deta = (eta_f(x + h, y, t)[1] - eta_f(x - h, y, t)[1]) / (2 * h) - (eta_f(x, y + h, t)[0] - eta_f(x, y - h, t)[0]) / (2 * h)
    err = max(err, abs(dch + deta))
chk("D_bott(c) d/dt ch(A_t) = -dη_t", err < 1e-7)

# ---------- 3. Clifford：str(c_1…c_n) = (-2i)^{n/2}、超交換子 ----------
def gammas(l):
    s1 = np.array([[0, 1], [1, 0]], dtype=complex); s2 = np.array([[0, -1j], [1j, 0]]); s3 = np.diag([1, -1]).astype(complex)
    I2 = np.eye(2, dtype=complex); G = []
    for k in range(l):
        for s in (s1, s2):
            mats = [s3] * k + [s] + [I2] * (l - k - 1)
            M = mats[0]
            for A in mats[1:]: M = np.kron(M, A)
            G.append(1j * M)       # c_a^2 = -1
    return G
for l in (1, 2, 3):
    c = gammas(l); n = 2 * l
    rel = all(np.allclose(c[a] @ c[b] + c[b] @ c[a], -2 * (a == b) * np.eye(2 ** l)) for a in range(n) for b in range(n))
    prod = np.eye(2 ** l, dtype=complex)
    for a in range(n): prod = prod @ c[a]
    Gam = (1j) ** l * prod
    chk(f"Clifford 関係式と Γ^2=1（n={n}）", rel and np.allclose(Gam @ Gam, np.eye(2 ** l)))
    chk(f"str(c_1…c_n) = (-2i)^{l}（n={n}）", abs(np.trace(Gam @ prod) - (-2j) ** l) < 1e-10)
    # str c_I = 0（|I|<n）
    z = all(abs(np.trace(Gam @ np.linalg.multi_dot([np.eye(2**l)] + [c[a] for a in I] + [np.eye(2**l)]))) < 1e-10
            for k in range(n) for I in itertools.combinations(range(n), k))
    chk(f"str c_I = 0（|I|<n、n={n}）", z)
# [f^α c(X), f^β c(Y)] = -f^α f^β [c(X), c(Y)]（Λ(R^2)⊗Cl(R^2) で）
c = gammas(1); Sc = Super(2, 1, 1)
# スピノル C^{1|1} の次数は Γ = i c1 c2 の固有空間：基底を Γ の固有ベクトルにとる
Gam = 1j * c[0] @ c[1]; w, U = np.linalg.eigh(Gam); U = U[:, np.argsort(-w)]
cc = [U.conj().T @ ci @ U for ci in c]
Xv, Yv = rng.normal(size=2), rng.normal(size=2)
cX = Sc.endo(Xv[0] * cc[0] + Xv[1] * cc[1], 1); cY = Sc.endo(Yv[0] * cc[0] + Yv[1] * cc[1], 1)
f1, f2 = Sc.form(0), Sc.form(1)
lhs = f1 @ cX @ f2 @ cY + f2 @ cY @ f1 @ cX
cXY = (Xv[0] * cc[0] + Xv[1] * cc[1]) @ (Yv[0] * cc[0] + Yv[1] * cc[1]); cYX = (Yv[0] * cc[0] + Yv[1] * cc[1]) @ (Xv[0] * cc[0] + Xv[1] * cc[1])
rhs = -f1 @ f2 @ Sc.endo(cXY - cYX, 0)
chk("[f^1 c(X), f^2 c(Y)] = -f^1 f^2 [c(X),c(Y)]", np.allclose(lhs, rhs))

# ---------- 4. Riesz 射影の恒等式（命題 D:prop:kerbundle） ----------
n = 6
Q, _ = np.linalg.qr(rng.normal(size=(n, n)))
lam0 = 0.7
ev = np.array([0, 0, lam0, 1.1, 2.0, 3.5])
H = Q @ np.diag(ev) @ Q.T
A = Q @ np.diag(np.exp(-ev)) @ Q.T
zeta = 1 + 0.3 * np.exp(0.4j)
lhs = np.linalg.inv(zeta * np.eye(n) - A)
rhs = np.eye(n) / zeta + A / zeta ** 2 + A @ lhs @ A / zeta ** 2
chk("(ζ-A)^{-1} = ζ^{-1} + ζ^{-2}A + ζ^{-2}A(ζ-A)^{-1}A", np.allclose(lhs, rhs))
rho = (1 - np.exp(-lam0)) / 2
th = np.linspace(0, 2 * pi, 4001)[:-1]
Pint = np.zeros((n, n), dtype=complex)
for s in th:
    zz = 1 + rho * np.exp(1j * s); dz = 1j * rho * np.exp(1j * s) * (2 * pi / len(th))
    Pint += A @ np.linalg.inv(zz * np.eye(n) - A) @ A / zz ** 2 * dz
Pint /= 2j * pi
P = Q[:, :2] @ Q[:, :2].T
chk("Riesz 射影 (2πi)^{-1}∮ζ^{-2}A(ζ-A)^{-1}A dζ = P", np.allclose(Pint, P, atol=1e-10))
# HG = Q、DGD = Q（G = ∫R_τ dτ = H^{-1} on Ker^⊥）
G = Q[:, 2:] @ np.diag(1 / ev[2:]) @ Q[:, 2:].T
chk("H G = 1 - P", np.allclose(H @ G, np.eye(n) - P))
# 1-(1-x)^m ≤ min(1, m x)
xs = np.linspace(0, 1, 1001)
chk("0 ≤ 1-(1-x)^m ≤ min(1,mx)", all(np.all((1 - (1 - xs) ** m >= -1e-15) & (1 - (1 - xs) ** m <= np.minimum(1, m * xs) + 1e-15)) for m in range(1, 8)))
# 単体の体積：{ρ ≥ 0, Σ_{i=0}^m ρ_i = a} の m 次元体積 = a^m/m!（モンテカルロ）
m, a = 3, 0.6
pts = rng.uniform(0, a, size=(400000, m))
vol = a ** m * np.mean(pts.sum(axis=1) <= a)
chk("単体の体積 a^m/m!（m=3）", abs(vol - a ** m / factorial(m)) < 3e-3)

# ---------- 5. 有限次元版の t→∞：ch(∇+√tV) → ch(Ker V, P∇P)（例 D:ex:fd、定理 D:thm:tinf の型） ----------
# B = R^4 の原点、E = C^{2|2}、V(x) = U(x)V0U(x)^{-1}（核の階数一定）、∇ = d + Σ G_i dx_i（G_i 定数）
q, p, r = 4, 2, 2
S4 = Super(q, p, r)
M0 = np.array([[1.3, 0], [0, 0]], dtype=complex)        # 階数 1：Ker V0 = <e1^+, e2^->
V0 = np.block([[np.zeros((2, 2)), M0.conj().T], [M0, np.zeros((2, 2))]])
def herm(k):
    Z = rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k)); return Z + Z.conj().T
def evenblk(s):
    return np.block([[herm(2), np.zeros((2, 2))], [np.zeros((2, 2)), herm(2)]]) * s
Ks = [evenblk(0.5) for _ in range(q)]
Gs = [1j * evenblk(0.3) for _ in range(q)]                 # 接続形式（歪 Hermite、偶、定数）
def Uf(x):
    W = sum(x[i] * Ks[i] for i in range(q)) + 0.7 * sum(x[i] * x[j] * (Ks[i] @ Ks[j] + Ks[j] @ Ks[i]) for i in range(q) for j in range(i + 1, q))
    w, R = np.linalg.eigh(W); return R @ np.diag(np.exp(1j * w)) @ R.conj().T
def Vf(x):
    U = Uf(x); return U @ V0 @ U.conj().T
def Pf(x):
    w, R = np.linalg.eigh(Vf(x)); k = np.abs(w) < 1e-8; return R[:, k] @ R[:, k].conj().T
h = 1e-5
def der(F, i):
    e = np.zeros(q); e[i] = h; return (F(e) - F(-e)) / (2 * h)
V = Vf(np.zeros(q)); P = Pf(np.zeros(q)); Qp = np.eye(4) - P
dV = [der(Vf, i) for i in range(q)]; dP = [der(Pf, i) for i in range(q)]
fs = [S4.form(i) for i in range(q)]
pairs = [(i, j) for i in range(q) for j in range(i + 1, q)]
commV = sum(fs[i] @ S4.endo(dV[i] + Gs[i] @ V - V @ Gs[i], 1) for i in range(q))     # [∇,V]
nabla2 = sum(fs[i] @ fs[j] @ S4.endo(Gs[i] @ Gs[j] - Gs[j] @ Gs[i], 0) for i, j in pairs)
VV = S4.endo(V @ V, 0)
top = tuple(range(q))
def chA(t, m):
    E = expm(-(t * VV + np.sqrt(t) * commV + nabla2))
    return S4.str_component(E, m) / (2j * pi) ** (len(m) // 2)
# 極限：∇_iP := ∂_iP + [G_i, P]、曲率 F_ij = P(∇_iP ∇_jP - ∇_jP ∇_iP)P + P[G_i,G_j]P
nP = [dP[i] + Gs[i] @ P - P @ Gs[i] for i in range(q)]
F = {(i, j): P @ (nP[i] @ nP[j] - nP[j] @ nP[i]) @ P + P @ (Gs[i] @ Gs[j] - Gs[j] @ Gs[i]) @ P for i, j in pairs}
Fop = sum(fs[i] @ fs[j] @ S4.endo(F[(i, j)], 0) for i, j in pairs)
Eker = expm(-Fop)
def chK(m): return S4.str_component(Eker, m) / (2j * pi) ** (len(m) // 2)
chk("有限次元：ch(A_t) の 0 次成分 = rank Ker^+ - rank Ker^-", abs(chA(200.0, ()) - np.trace(np.diag([1, 1, -1, -1]) @ P)) < 1e-6)
e2 = max(abs(chA(50.0, (i, j)) - chK((i, j))) for i, j in pairs)
chk("有限次元：2 次の成分は一致（巡回性により 1/t の項がない）", e2 < 1e-6)
vals = [abs(chA(t, top) - chK(top)) for t in (25.0, 50.0, 100.0, 200.0, 400.0)]
print("  4 次の成分の誤差:", ["%.2e" % v for v in vals])
chk("有限次元：4 次の成分の誤差は O(1/t)", vals[-1] < 1e-2 * max(1, abs(chK(top))) and all(abs(vals[k] / vals[k + 1] - 2) < 0.25 for k in range(2, 4)))
# P∇^2P - P∇Q∇P = (P∇P)^2（D:thm:tinf 第 5 段の有限次元版。∇_iQ∇_jP の P…P 成分を ∇_iP で書く）
ok5 = True
for i, j in pairs:
    PnQ_i = P @ (Gs[i] @ Qp - dP[i] @ Qp); QnP_j = Qp @ nP[j] @ P
    PnQ_j = P @ (Gs[j] @ Qp - dP[j] @ Qp); QnP_i = Qp @ nP[i] @ P
    lhsY = P @ (Gs[i] @ Gs[j] - Gs[j] @ Gs[i]) @ P - (PnQ_i @ QnP_j - PnQ_j @ QnP_i)
    ok5 = ok5 and np.allclose(lhsY, F[(i, j)], atol=1e-7)
chk("P∇^2P - P∇Q∇P = (P∇P)^2（各 dx_i dx_j 成分）", ok5)
# V G V = 1 - P（DGD = Q の有限次元版）
w, R = np.linalg.eigh(V); nz = np.abs(w) > 1e-8
Gi = R[:, nz] @ np.diag(1 / w[nz] ** 2) @ R[:, nz].conj().T
chk("V G V = 1 - P", np.allclose(V @ Gi @ V, Qp, atol=1e-8))

print("ALL OK" if ok else "SOME FAILED")
