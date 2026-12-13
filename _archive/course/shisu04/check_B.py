# 担当 B（§3）の検算。numpy と fractions のみ使用。
import numpy as np
from fractions import Fraction
rng = np.random.default_rng(0)
ok = True
def chk(name, cond):
    global ok
    print(("OK  " if cond else "NG  ") + name)
    ok = ok and bool(cond)

def rank(M, tol=1e-9):
    return 0 if M.size == 0 else int(np.linalg.matrix_rank(M, tol))

def rand_rank(m, n, r):
    return (rng.standard_normal((m, r)) + 1j*rng.standard_normal((m, r))) @ \
           (rng.standard_normal((r, n)) + 1j*rng.standard_normal((r, n)))

def Dtilde(A, Q, sign=-1):
    q, p = A.shape; s, r = Q.shape
    Ip, Iq, Ir, Is = (np.eye(k) for k in (p, q, r, s))
    top = np.hstack([np.kron(A, Ir), sign*np.kron(Iq, Q.conj().T)])      # -> C^q(x)C^r
    bot = np.hstack([np.kron(Ip, Q), np.kron(A.conj().T, Is)])          # -> C^p(x)C^s
    return np.vstack([top, bot])

# 問 B_cross (a)(b)：交差項の消去、核の次元、指数
for (p, q, r, s, ra, rq) in [(3, 2, 2, 4, 1, 2), (4, 4, 3, 3, 2, 1), (2, 5, 3, 1, 2, 1), (5, 3, 4, 4, 3, 4)]:
    A = rand_rank(q, p, ra); Q = rand_rank(s, r, rq)
    D = Dtilde(A, Q)
    DD = D.conj().T @ D
    n0 = p*r
    blk1 = np.kron(A.conj().T @ A, np.eye(r)) + np.kron(np.eye(p), Q.conj().T @ Q)
    blk2 = np.kron(A @ A.conj().T, np.eye(s)) + np.kron(np.eye(q), Q @ Q.conj().T)
    chk(f"B_cross(a) block identity p,q,r,s={p,q,r,s}",
        np.allclose(DD[:n0, :n0], blk1) and np.allclose(DD[n0:, n0:], blk2)
        and np.allclose(DD[:n0, n0:], 0) and np.allclose(DD[n0:, :n0], 0))
    kA, kAs = p - ra, q - ra; kQ, kQs = r - rq, s - rq
    dimker = D.shape[1] - rank(D)
    dimcok = D.shape[0] - rank(D)
    chk(f"B_cross(b) dim Ker = kA kQ + kA* kQ*", dimker == kA*kQ + kAs*kQs)
    chk(f"B_cross(b) dim Coker = kA* kQ + kA kQ*", dimcok == kAs*kQ + kA*kQs)
    chk(f"B_cross(b) ind = (p-q)(r-s) = {(p-q)*(r-s)}", dimker - dimcok == (p-q)*(r-s))
# 問 B_cross (c)
Dp = Dtilde(np.eye(1), np.eye(1), sign=+1)
chk("B_cross(c) Ker D_+ is 1-dim", Dp.shape[1] - rank(Dp) == 1)
chk("B_cross(c) D_+^* D_+ = [[2,2],[2,2]]", np.allclose(Dp.T @ Dp, 2*np.ones((2, 2))))

# 補題 B:lem:susy の有限次元版：J_lambda はユニタリ、Q^* J v = sqrt(lambda) v
Q = rand_rank(5, 4, 3)
w, V = np.linalg.eigh(Q.conj().T @ Q)
for lam, v in zip(w, V.T):
    if lam > 1e-8:
        Jv = Q @ v / np.sqrt(lam)
        chk(f"susy: |J v|=1, Q^*Jv = sqrt(lam) v (lam={lam:.3f})",
            abs(np.linalg.norm(Jv) - 1) < 1e-9 and np.allclose(Q.conj().T @ Jv, np.sqrt(lam)*v))

# 指数定理2 補題 5.7(a) の使い方：s が同型なら mu(s,t) は同型（t は任意）、mu(cs,ct)=c mu(s,t)
for _ in range(5):
    k, l = 3, 2
    s_ = rng.standard_normal((k, k)) + 1j*rng.standard_normal((k, k))
    t_ = rand_rank(l, l, 1)
    M = Dtilde(s_, t_)
    chk("mu(s,t) invertible when s invertible", abs(np.linalg.det(M)) > 1e-8)
    chk("mu(cs,ct) = c mu(s,t)", np.allclose(Dtilde(2.5*s_, 2.5*t_), 2.5*M))

# 問 B_T2：モード |n|<=N に制限した A（e_n -> <n> e_{n+1} (n>=0), <n> e_n (n<0)）
N = 6
modes = list(range(-N, N+1)); out = list(range(-N, N+2))
A = np.zeros((len(out), len(modes)))
for j, n in enumerate(modes):
    tgt = n+1 if n >= 0 else n
    A[out.index(tgt), j] = np.sqrt(1+n*n)
e0 = np.zeros(len(out)); e0[out.index(0)] = 1
chk("B_T2 A^* e_0 = 0", np.allclose(A.T @ e0, 0))
chk("B_T2 Ker A = 0 (truncated)", rank(A) == len(modes))
# Dtilde(0, e0 (x) e0): 第 1 成分 -(1 (x) A^*)(e0 (x) e0), 第 2 成分 (A^* (x) 1)(e0 (x) e0)
v00 = np.kron(e0, e0)
c1 = -np.kron(np.eye(len(out)), A.T) @ v00
c2 = np.kron(A.T, np.eye(len(out))) @ v00
chk("B_T2 Dtilde(0, e0 x e0) = 0", np.allclose(c1, 0) and np.allclose(c2, 0))

# 問 B_Z2：A e_n = e_{n+2} (n>=0), e_n (n<0)、g e_n = (-1)^n e_n
N = 8
modes = list(range(-N, N+1)); out = list(range(-N, N+3))
A = np.zeros((len(out), len(modes)))
for j, n in enumerate(modes):
    A[out.index(n+2 if n >= 0 else n), j] = 1
g_in = np.diag([(-1)**n for n in modes]); g_out = np.diag([(-1)**n for n in out])
chk("B_Z2 A g = g A", np.allclose(A @ g_in, g_out @ A))
# 余核のうち「内部」の部分：e_0, e_1 が像に入らない（e_{N+1}, e_{N+2} は切断による見かけ）
img = A @ np.eye(len(modes))
coker_int = [m for m in out if m in (0, 1)]
chk("B_Z2 e_0, e_1 not in image", all(np.allclose(img[out.index(m), :], 0) for m in coker_int))
chi1 = -len(coker_int); chig = -sum((-1)**m for m in coker_int)
chk("B_Z2 character of ind_G A: (chi(1), chi(g)) = (-2, 0)", (chi1, chig) == (-2, 0))

# 問 B_notpsi：|m|/sqrt(1+m^2+n^2) は (m,n)=k(cos a, sin a), k->oo で |cos a| に近づく
for a in [0.3, 1.2, np.pi/2 + 0.1, 2.9]:
    k = 1e6
    m, n = k*np.cos(a), k*np.sin(a)
    chk(f"B_notpsi symbol limit at a={a:.2f}", abs(abs(m)/np.sqrt(1+m*m+n*n) - abs(np.cos(a))) < 1e-6)
h = 1e-6
dl = (abs(np.cos(np.pi/2)) - abs(np.cos(np.pi/2 - h)))/h
dr = (abs(np.cos(np.pi/2 + h)) - abs(np.cos(np.pi/2)))/h
chk("B_notpsi one-sided derivatives -1, +1 at pi/2", abs(dl + 1) < 1e-4 and abs(dr - 1) < 1e-4)

# 問 B_klein：s(t+2pi) = [t+2pi, -e^{it/2}] = [t, e^{it/2}]
for t in [0.0, 0.7, 3.0]:
    chk("B_klein e^{i(t+2pi)/2} = -e^{it/2}", np.isclose(np.exp(1j*(t+2*np.pi)/2), -np.exp(1j*t/2)))

# 定理 B:thm:mult(c) の族：alpha_r, beta_r と |zeta|=1 上で m = |xi|
for _ in range(5):
    xi, eta = rng.standard_normal(2), rng.standard_normal(3)
    z = np.sqrt(xi@xi + eta@eta); xi, eta = xi/z, eta/z
    chk("on |zeta|=1: min(|xi|,1)=|xi|, min(|eta|,1)=|eta|",
        np.isclose(min(np.linalg.norm(xi), 1), np.linalg.norm(xi)) and np.isclose(min(np.linalg.norm(eta), 1), np.linalg.norm(eta)))

# 指数の掛け算（有理数で）：(kA-kA*)(kQ-kQ*) の展開
for kA, kAs, kQ, kQs in [(2, 0, 1, 3), (0, 1, 0, 1), (4, 2, 3, 3)]:
    lhs = Fraction(kA*kQ + kAs*kQs - kAs*kQ - kA*kQs)
    chk("ind expansion", lhs == Fraction((kA-kAs)*(kQ-kQs)))

print("ALL OK" if ok else "SOME NG")
