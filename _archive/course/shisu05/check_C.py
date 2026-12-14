# 指数定理 第5巻 担当 C（§5）の検算。numpy と fractions のみ使用。
import itertools
import numpy as np
from fractions import Fraction as Fr
from math import factorial, pi

rng = np.random.default_rng(5)
ok = True
def chk(name, cond):
    global ok
    print(("OK   " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# ---------- 多変数の打ち切りべき級数（係数は Fraction） ----------
D = 9  # 全次数の打ち切り
class P:
    def __init__(self, n, d=None):
        self.n = n; self.d = {} if d is None else {k: v for k, v in d.items() if v != 0 and sum(k) <= D}
    @staticmethod
    def const(n, c): return P(n, {(0,)*n: Fr(c)})
    @staticmethod
    def var(n, i):
        e = [0]*n; e[i] = 1; return P(n, {tuple(e): Fr(1)})
    def __add__(s, o):
        o = o if isinstance(o, P) else P.const(s.n, o); d = dict(s.d)
        for k, v in o.d.items(): d[k] = d.get(k, 0) + v
        return P(s.n, d)
    __radd__ = __add__
    def __neg__(s): return P(s.n, {k: -v for k, v in s.d.items()})
    def __sub__(s, o): return s + (-(o if isinstance(o, P) else P.const(s.n, o)))
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, P): return P(s.n, {k: v*Fr(o) for k, v in s.d.items()})
        d = {}
        for k1, v1 in s.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a+b for a, b in zip(k1, k2))
                if sum(k) <= D: d[k] = d.get(k, 0) + v1*v2
        return P(s.n, d)
    __rmul__ = __mul__
    def __eq__(s, o): return (s - o).d == {}
    def compose(s, f_coeffs):
        # f(s) = sum c_j s^j （s の定数項は 0）
        assert s.d.get((0,)*s.n, 0) == 0
        r = P.const(s.n, 0); pw = P.const(s.n, 1)
        for c in f_coeffs:
            r = r + pw*c; pw = pw*s
        return r

def series_exp():  return [Fr(1, factorial(j)) for j in range(D+1)]
def series_inv(c):
    # 1/f のべき級数（c[0] != 0）
    r = [Fr(0)]*(D+1); r[0] = 1/Fr(c[0])
    for j in range(1, D+1):
        r[j] = -sum(c[i]*r[j-i] for i in range(1, j+1))/c[0]
    return r
def mul_s(a, b): return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(D+1)]
def neg_arg(a): return [c*(-1)**j for j, c in enumerate(a)]
EXP = series_exp()
E1X = [Fr(1, factorial(j+1)) for j in range(D+1)]          # (e^x-1)/x
TD = series_inv(neg_arg(E1X))                               # x/(1-e^{-x}) = 1/((1-e^{-x})/x)
SINHX = [Fr(1, factorial(j+1)*2**j) if j % 2 == 0 else Fr(0) for j in range(D+1)]  # sinh(x/2)/(x/2)
AHAT = series_inv(SINHX)                                    # (x/2)/sinh(x/2)

# 1. 一変数の恒等式
chk("Td(y)Td(-y) = Ahat(y)^2", mul_s(TD, neg_arg(TD)) == mul_s(AHAT, AHAT))
chk("e^{x/2} sinh(x/2)/(x/2) = (e^x-1)/x", mul_s([Fr(1, factorial(j)*2**j) for j in range(D+1)], SINHX) == E1X)
# 第4巻の GRR の計算：e^{x} (1-e^{-x})/x Td(x) Td(-x) = Td(x)  （e^{c1(E)} Td(E)^{-1} Td(T_C) = Td(T^{1,0})）
lhs = mul_s(mul_s(mul_s(EXP, neg_arg(E1X)), TD), neg_arg(TD))
chk("e^x Td(x)^{-1} Td(x)Td(-x) = Td(x)", lhs == TD)
# 命題 C:prop:core：(-1)^l prod (1-e^x)/x = prod Ahat^{-1} e^{x/2}（l=1,2,3 の多変数で）
for l in (1, 2, 3):
    xs = [P.var(l, i) for i in range(l)]
    L = P.const(l, (-1)**l); R = P.const(l, 1)
    for x in xs:
        L = L * (-(x.compose(E1X)) * (-1) * (-1))   # (1-e^x)/x = -(e^x-1)/x
        R = R * x.compose(SINHX) * (x*Fr(1, 2)).compose(EXP)
    chk(f"core identity l={l}", L == R)

# 2. 向きの符号
def perm_sign(p):
    s = 1; p = list(p)
    for i in range(len(p)):
        for j in range(i+1, len(p)):
            if p[i] > p[j]: s = -s
    return s
for n in range(1, 7):
    # dx1 dxi1 ... dxn dxin を dx1..dxn dxi1..dxin に並べ替える符号
    order = []
    for j in range(n): order += [j, n+j]
    chk(f"cotangent orientation sign n={n}", perm_sign(order) == (-1)**(n*(n-1)//2))
# 余接の向きと Theta(xi)=J xi^#（l=1..3）：双対の向き -> 複素向きを保つ
for l in (1, 2, 3):
    J = np.zeros((2*l, 2*l))
    for k in range(l): J[2*k+1, 2*k] = 1; J[2*k, 2*k+1] = -1   # J e_{2k-1} = e_{2k}
    chk(f"det J = 1 (l={l})", abs(np.linalg.det(J) - 1) < 1e-12)
# 第4巻 命題 6.13 第 3 段：kappa の向き (-1)^m（実座標 x_j,a_j,y_j,b_j -> u_j=(-b_j+i a_j)/2）
for m in range(1, 5):
    # 標準の向き：(x1,a1,y1,b1,...)。像の向き：(x1,y1,...,xm,ym, Re u1, Im u1, ...)
    N = 4*m; M = np.zeros((N, N))
    idx = lambda name, j: {'x': 4*j, 'a': 4*j+1, 'y': 4*j+2, 'b': 4*j+3}[name]
    for j in range(m):
        M[2*j, idx('x', j)] = 1; M[2*j+1, idx('y', j)] = 1
        M[2*m+2*j, idx('b', j)] = -0.5; M[2*m+2*j+1, idx('a', j)] = 0.5
    chk(f"kappa orientation (-1)^m, m={m}", np.sign(np.linalg.det(M)) == (-1)**m)

# 3. トーラスの族：∫_{Z/B} exp(-(ds dx + dt dy)) = -ds dt（底空間が先の規約）
# 外積代数：基底 s,t,x,y = 0,1,2,3。形式は {tuple(sorted idx): coeff}
def wedge(a, b):
    r = {}
    for I, u in a.items():
        for K, v in b.items():
            if set(I) & set(K): continue
            seq = list(I) + list(K); sgn = perm_sign(seq)
            key = tuple(sorted(seq)); r[key] = r.get(key, 0) + sgn*u*v
    return {k: v for k, v in r.items() if v != 0}
Om = {(0, 2): 1, (1, 3): 1}
ch = {(): 1}; term = {(): 1}
for j in range(1, 3):
    term = wedge(term, {k: -v for k, v in Om.items()}); 
    for k, v in term.items(): ch[k] = ch.get(k, 0) + Fr(v, factorial(j))
def fibint(form):
    # 局所表示：omega = sum a du^I ^ dw^J（u=(s,t)、w=(x,y)）、∫ = sum (∫ a_{I,full}) du^I
    r = {}
    for k, v in form.items():
        base = tuple(i for i in k if i < 2); fib = tuple(i for i in k if i >= 2)
        if fib != (2, 3): continue
        sgn = perm_sign(list(k)[:0] + list(k)) * perm_sign(list(base) + list(fib))  # k は昇順なので並べ替えの符号は 1
        r[base] = r.get(base, 0) + v*sgn
    return r
chk("torus: ch(P) = 1 - Om + ds dx dt dy", ch == {(): 1, (0, 2): -1, (1, 3): -1, (0, 1, 2, 3): -1} )
chk("torus: ∫_{Z/B} ch(P) = -ds^dt", fibint(ch) == {(0, 1): -1})

# 3'. トーラスの族の指数束 K の第 1 Chern 数（Fukui--Hatsugai の格子計算）
def kernel_vec(s, t, Nf=2):
    # 持ち上げ (-1/2,1/2)^2 のゲージで、Fourier 係数 |m|,|n|<=Nf と c の上の作用素 [dbar_b | iota_b]
    w = s + 1j*t; r = abs(w)
    chi = max(0.0, 1 - r/0.22)  # 0 で 1、|w|>=0.22 で 0
    modes = [(m, n) for m in range(-Nf, Nf+1) for n in range(-Nf, Nf+1)]
    A = np.zeros((len(modes), len(modes)+1), complex)
    for i, (m, n) in enumerate(modes):
        A[i, i] = np.pi*1j*((m+s) + 1j*(n+t))
    A[modes.index((0, 0)), -1] = chi
    u, sv, vh = np.linalg.svd(A)
    v = vh[-1].conj()
    return v / np.linalg.norm(v)
G = 60
grid = [(-0.5 + (i+0.5)/G) for i in range(G)]
V = [[kernel_vec(s, t) for t in grid] for s in grid]
tot = 0.0
for i in range(G):
    for j in range(G):
        a = V[i][j]; b = V[(i+1) % G][j]; c = V[(i+1) % G][(j+1) % G]; d = V[i][(j+1) % G]
        U = np.vdot(a, b)*np.vdot(b, c)*np.vdot(c, d)*np.vdot(d, a)   # 反時計回り（s, t の順）
        tot += np.angle(U)
c1 = -tot/(2*pi)   # ∫c1 = (i/2π)∫F、F ≈ i arg(holonomy)
chk(f"torus: lattice ∫_B c1(K) = {c1:.6f} ≈ -1", abs(c1 + 1) < 1e-6)
ang = np.unwrap(np.angle([np.pi*1j*0.1*np.exp(2j*pi*k/400) for k in range(401)]))
chk("torus: winding of g = πi w is +1", round((ang[-1]-ang[0])/(2*pi)) == 1)

# 4. CP^1 束：f(x) を (x+a)(x+b) で割った余り β x + α の β が ch(Sym^k E^*) に等しい
def reduce_mod(fx_coeffs, a, b):
    # fx = sum_j F_j x^j（F_j は a,b の級数）を x^2 = -(a+b)x - ab で α + β x に
    alpha = P.const(2, 0); beta = P.const(2, 0)
    # x^j = p_j + q_j x を漸化式で
    pj, qj = P.const(2, 1), P.const(2, 0)
    for Fj in fx_coeffs:
        alpha = alpha + Fj*pj; beta = beta + Fj*qj
        pj, qj = qj*(-(a*b)), pj + qj*(-(a+b))
    return alpha, beta
a, b = P.var(2, 0), P.var(2, 1)
for k in range(0, 4):
    # f(x) = e^{kx} Td(2x + a + b) を x のべき級数に展開（係数は a,b の級数）
    # 素直に (x, a, b) の 3 変数で計算する
    X3 = [P.var(3, 0), P.var(3, 1), P.var(3, 2)]
    f3 = (X3[0]*k).compose(EXP) * (X3[0]*2 + X3[1] + X3[2]).compose(TD)
    fx = [P(2, {}) for _ in range(D+1)]
    for (ex, ea, eb), v in f3.d.items():
        fx[ex] = fx[ex] + P(2, {(ea, eb): v})
    alpha, beta = reduce_mod(fx, a, b)
    sym = P.const(2, 0)
    for i in range(k+1):
        sym = sym + ((a*(-(k-i))) + (b*(-i))).compose(EXP)
    # 打ち切り誤差を避けて全次数 D-1 までで比較
    diff = beta - sym
    chk(f"CP^1 bundle: ∫_{{Z/B}} ch(H^{k}) Td(T_v) = ch(Sym^{k} E^*)", all(sum(m) >= D-1 for m in diff.d))

# 5. 両立する複素構造の束 Γ_l
def std_J(l):
    J = np.zeros((2*l, 2*l))
    for k in range(l): J[2*k+1, 2*k] = 1; J[2*k, 2*k+1] = -1
    return J
def rand_SO(n):
    q, r = np.linalg.qr(rng.normal(size=(n, n))); q = q @ np.diag(np.sign(np.diag(r)))
    if np.linalg.det(q) < 0: q[:, 0] *= -1
    return q
def expm(A):
    w, v = np.linalg.eig(A); return (v @ np.diag(np.exp(w)) @ np.linalg.inv(v)).real
def theta(J, A, B): return -np.trace(J @ A @ B)/(8*pi)
for l in (2, 3, 4):
    g = rand_SO(2*l); J = g @ std_J(l) @ g.T
    X = rng.normal(size=(2*l, 2*l)); X = X - X.T
    A = 0.5*(X + J @ X @ J); Y = rng.normal(size=(2*l, 2*l)); Y = Y - Y.T; Bm = 0.5*(Y + J @ Y @ J)
    chk(f"l={l}: A in m_J", np.allclose(A @ J, -J @ A))
    # dim m_J = l(l-1)
    basis = []
    for i in range(2*l):
        for j in range(i+1, 2*l):
            E = np.zeros((2*l, 2*l)); E[i, j] = 1; E[j, i] = -1; basis.append((0.5*(E + J @ E @ J)).ravel())
    chk(f"l={l}: dim m_J = l(l-1)", np.linalg.matrix_rank(np.array(basis), tol=1e-9) == l*(l-1))
    Jp = J @ expm(0.3*A)
    chk(f"l={l}: J e^A in Γ (J'^2=-1, skew)", np.allclose(Jp @ Jp, -np.eye(2*l)) and np.allclose(Jp.T, -Jp))
    U = -J @ Jp
    chk(f"l={l}: J U J^-1 = U^-1", np.allclose(J @ U @ np.linalg.inv(J), np.linalg.inv(U)))
    chk(f"l={l}: θ(A,JA) = |A|^2/8π > 0", np.isclose(theta(J, A, J @ A), np.sum(A*A)/(8*pi)) and theta(J, A, J @ A) > 0)
    chk(f"l={l}: θ(JA,JB) = θ(A,B)", np.isclose(theta(J, J @ A, J @ Bm), theta(J, A, Bm)))
    # 曲率 F = dω + ω∧ω、ω = -1/2 J dJ を座標 (s,t) -> J e^{sA+tB} で数値微分し、-1/4[A,B] と比べる
    def Jst(s, t): return J @ expm(s*A + t*Bm)
    h = 1e-4
    def omega(s, t, dirn):
        Jc = Jst(s, t)
        dJ = (Jst(s+h, t) - Jst(s-h, t))/(2*h) if dirn == 0 else (Jst(s, t+h) - Jst(s, t-h))/(2*h)
        return -0.5*Jc @ dJ
    dw_s_t = (omega(h, 0, 1) - omega(-h, 0, 1))/(2*h)   # ∂_s ω(∂_t)
    dw_t_s = (omega(0, h, 0) - omega(0, -h, 0))/(2*h)   # ∂_t ω(∂_s)
    w0s, w0t = omega(0, 0, 0), omega(0, 0, 1)
    F = dw_s_t - dw_t_s + w0s @ w0t - w0t @ w0s
    chk(f"l={l}: curvature F(A,B) = -1/4[A,B]", np.allclose(F, -0.25*(A @ Bm - Bm @ A), atol=1e-5))
    # tr_C T = (tr T - i tr(JT))/2（J と可換な T）：複素基底での行列から確かめる
    T = (A @ Bm - Bm @ A)
    # (R^{2l},J) の複素基底 e_k = g e_{2k-1}
    cols = [g[:, 2*k] for k in range(l)]
    M = np.zeros((l, l), complex)
    for k in range(l):
        v = T @ cols[k]
        for j in range(l):
            M[j, k] = np.dot(cols[j], v) + 1j*np.dot(J @ cols[j], v)  # h_J(v, e_j) の共役 = 係数
    chk(f"l={l}: tr_C T = (tr T - i tr JT)/2", np.isclose(np.trace(M), 0.5*(np.trace(T) - 1j*np.trace(J @ T))))

# 6. l=2：Γ_2 = {L_q} と c = ∫θ = 2
def qmul(p, q):
    a1, b1, c1_, d1 = p; a2, b2, c2, d2 = q
    return np.array([a1*a2 - b1*b2 - c1_*c2 - d1*d2, a1*b2 + b1*a2 + c1_*d2 - d1*c2,
                     a1*c2 - b1*d2 + c1_*a2 + d1*b2, a1*d2 + b1*c2 - c1_*b2 + d1*a2])
def Lmat(q): return np.array([qmul(q, e) for e in np.eye(4)]).T
def Rmat(q): return np.array([qmul(e, q) for e in np.eye(4)]).T
i_ = np.array([0, 1, 0, 0.]); j_ = np.array([0, 0, 1, 0.])
def compatible(J):
    e1, e2 = np.eye(4)[0], None
    # h_J 正規直交基底 (1, w)：w は span(1, J1) に直交する単位ベクトル
    v = rng.normal(size=4); P2 = np.array([e1, J @ e1]); v = v - P2.T @ (P2 @ v); v /= np.linalg.norm(v)
    return np.linalg.det(np.array([e1, J @ e1, v, J @ v]).T) > 0
chk("L_i compatible, R_i not", compatible(Lmat(i_)) and not compatible(Rmat(i_)))
# c = ∫_{S^2} θ：q(φ,ψ) の球座標で数値積分（向きは (u, qu) の複素向き）
Nq = 200; tot = 0.0
for a_ in range(Nq):
    ph = pi*(a_+0.5)/Nq
    for b_ in range(2*Nq):
        ps = 2*pi*(b_+0.5)/(2*Nq)
        q = np.array([0, np.cos(ph), np.sin(ph)*np.cos(ps), np.sin(ph)*np.sin(ps)])
        dq1 = np.array([0, -np.sin(ph), np.cos(ph)*np.cos(ps), np.cos(ph)*np.sin(ps)])
        dq2 = np.array([0, 0, -np.sin(ph)*np.sin(ps), np.sin(ph)*np.cos(ps)])
        J = Lmat(q); A = Lmat(dq1); Bm = Lmat(dq2)
        val = theta(J, A, Bm)
        # 座標の向き (dq1, dq2) が複素向き (u, qu) と同じかを判定
        sgn = np.sign(np.dot(qmul(q, dq1)[1:], dq2[1:]))
        tot += sgn*val*(pi/Nq)*(2*pi/(2*Nq))
chk(f"Γ_2: c = ∫θ = {tot:.5f} ≈ 2", abs(tot - 2) < 1e-3)

# 7. Fock 模型（l=2）：i c(v) = ext_{Jv} + ext_{Jv}^*、Γ=(-1)^deg、補題 3.26
def fock(l):
    # 基底：部分集合 S ⊂ {0..l-1}（複素基底 f_k = e_{2k-1}）
    subsets = [tuple(c) for r in range(l+1) for c in itertools.combinations(range(l), r)]
    idx = {s: i for i, s in enumerate(subsets)}
    def ext(k):
        M = np.zeros((len(subsets), len(subsets)), complex)
        for s in subsets:
            if k in s: continue
            t = tuple(sorted(s + (k,))); sign = (-1)**sum(1 for x in s if x < k)
            M[idx[t], idx[s]] = sign
        return M
    return subsets, [ext(k) for k in range(l)]
l = 2; subs, EX = fock(l)
def ext_v(v):  # v ∈ R^{2l}、複素座標 z_k = v_{2k} + i v_{2k+1}（e_{2k} = J e_{2k-1}）
    return sum((v[2*k] + 1j*v[2*k+1])*EX[k] for k in range(l))
def cliff(v): E = ext_v(v); return E - E.conj().T
Jl = std_J(l)
ok_c = True
for _ in range(5):
    v = rng.normal(size=2*l); w = rng.normal(size=2*l)
    E = ext_v(Jl @ v)
    ok_c &= np.allclose(1j*cliff(v), E + E.conj().T)
    ok_c &= np.allclose(cliff(v) @ cliff(w) + cliff(w) @ cliff(v), -2*np.dot(v, w)*np.eye(2**l))
chk("Fock: i c(v) = s(Jv), Clifford relation", ok_c)
Gam = (1j**l)*np.linalg.multi_dot([cliff(e) for e in np.eye(2*l)])
chk("Fock: Γ = (-1)^deg", np.allclose(Gam, np.diag([(-1)**len(s) for s in subs])))
# 補題 3.26：A が J と可換な歪対称なら ρ(A) = d_A - 1/2 tr_C A
X = rng.normal(size=(2*l, 2*l)); X = X - X.T; A = 0.5*(X - Jl @ X @ Jl)
rhoA = 0.25*sum(np.dot(A @ ei, ej)*cliff(ei) @ cliff(ej) for ei in np.eye(2*l) for ej in np.eye(2*l))
# 複素行列 a_{jk}：A f_k = sum_j a_{jk} f_j
a = np.array([[np.dot(A[:, 2*k], np.eye(2*l)[2*j]) + 1j*np.dot(A[:, 2*k], np.eye(2*l)[2*j+1]) for k in range(l)] for j in range(l)])
dA = np.zeros((2**l, 2**l), complex)
idx = {s: i for i, s in enumerate(subs)}
for s in subs:
    # 微分として：f_S の各因子 f_k を A f_k に置き換える
    for pos, k in enumerate(s):
        for j in range(l):
            rest = list(s[:pos]) + [j] + list(s[pos+1:])
            if len(set(rest)) < len(rest): continue
            sign = perm_sign(rest); t = tuple(sorted(rest))
            dA[idx[t], idx[s]] += a[j, k]*sign
chk("Fock: ρ(A) = d_A - (1/2) tr_C A", np.allclose(rhoA, dA - 0.5*np.trace(a)*np.eye(2**l)))

print("ALL OK" if ok else "SOME FAILED")
