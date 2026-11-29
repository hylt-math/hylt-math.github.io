# 基礎2 担当A（§1〜§4、問題と解答）の検算。numpy と fractions のみ使用。
import itertools, math
import numpy as np
from fractions import Fraction

rng = np.random.default_rng(1)
ok_all = True
def report(name, ok, extra=""):
    global ok_all
    ok_all &= bool(ok)
    print(("OK  " if ok else "NG  ") + name + ("  " + extra if extra else ""))

# ---------- 外積代数（行列式規約）: k 形式を「k 個のベクトルに対する値」で表す ----------
def wedge_eval(forms, vecs):
    """1形式のリスト forms(各々は長さ N の複素ベクトル) の外積を vecs に評価 = det(forms_i(vecs_j))"""
    M = np.array([[f @ v for v in vecs] for f in forms])
    return np.linalg.det(M)

def real_basis(n):
    # 実座標の順序 (x^1,y^1,...,x^n,y^n)
    return [np.eye(2*n)[i] for i in range(2*n)]

def dz(n, j):
    f = np.zeros(2*n, complex); f[2*j] = 1; f[2*j+1] = 1j; return f
def dzb(n, j):
    f = np.zeros(2*n, complex); f[2*j] = 1; f[2*j+1] = -1j; return f
def dx(n, j):
    f = np.zeros(2*n, complex); f[2*j] = 1; return f
def dy(n, j):
    f = np.zeros(2*n, complex); f[2*j+1] = 1; return f

# (1) dz∧dzbar = -2i dx∧dy（n=1）
e = real_basis(1)
v = wedge_eval([dz(1,0), dzb(1,0)], [e[0], e[1]])
report("dz∧dz̄(∂x,∂y) = -2i", abs(v - (-2j)) < 1e-12, str(v))

# (2) (i/2)^n Π dz^j∧dz̄^j = dx^1∧dy^1∧...（標準体積）、 i^{n^2} Ω∧Ω̄ = 2^n vol
for n in range(1, 5):
    e = real_basis(n)
    forms = []
    for j in range(n):
        forms += [dz(n,j), dzb(n,j)]
    val = (0.5j)**n * wedge_eval(forms, e)
    report(f"(i/2)^n Π dz∧dz̄ = vol  (n={n})", abs(val - 1) < 1e-9, str(np.round(val, 12)))
    forms2 = [dz(n,j) for j in range(n)] + [dzb(n,j) for j in range(n)]
    val2 = (1j)**(n*n) * wedge_eval(forms2, e)
    report(f"i^(n^2) Ω∧Ω̄ = 2^n vol  (n={n})", abs(val2 - 2**n) < 1e-9, str(np.round(val2, 12)))

# (3) 次元公式 Σ C(n,p)C(n,q) = C(2n,k)
okd = all(sum(math.comb(n,p)*math.comb(n,k-p) for p in range(0,k+1)) == math.comb(2*n,k)
          for n in range(1,7) for k in range(0,2*n+1))
report("Σ_{p+q=k} C(n,p)C(n,q) = C(2n,k)", okd)

# ---------- 標準複素構造 J の実行列 ----------
def J0(n):
    J = np.zeros((2*n,2*n))
    for j in range(n):
        J[2*j+1, 2*j] = 1   # J ∂x = ∂y
        J[2*j, 2*j+1] = -1  # J ∂y = -∂x
    return J

# 基底 ∂_j, ∂_{bar j} を実座標の複素ベクトルとして
def d_hol(n, j):
    v = np.zeros(2*n, complex); v[2*j] = 0.5; v[2*j+1] = -0.5j; return v
def d_ahol(n, j):
    v = np.zeros(2*n, complex); v[2*j] = 0.5; v[2*j+1] = 0.5j; return v

for n in (1,2,3):
    J = J0(n)
    ok = all(np.allclose(J @ d_hol(n,j), 1j*d_hol(n,j)) and np.allclose(J @ d_ahol(n,j), -1j*d_ahol(n,j)) for j in range(n))
    ok &= all(np.isclose(dz(n,j) @ d_hol(n,k), 1.0*(j==k)) and np.isclose(dz(n,j) @ d_ahol(n,k), 0) for j in range(n) for k in range(n))
    ok &= all(np.allclose(dz(n,j) @ J, 1j*dz(n,j)) for j in range(n))
    report(f"J∂_j = i∂_j, dz^j(∂_k)=δ, dz^j∘J = i dz^j (n={n})", ok)

# (4) det_R A = |det_C A|^2
for n in (1,2,3):
    M = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
    # 実行列: 複素数 a+ib を [[a,-b],[b,a]] で（順序 x^1,y^1,...）
    AR = np.zeros((2*n,2*n))
    for j in range(n):
        for k in range(n):
            a, b = M[j,k].real, M[j,k].imag
            AR[2*j:2*j+2, 2*k:2*k+2] = [[a,-b],[b,a]]
    report(f"det_R = |det_C|^2 (n={n})", np.isclose(np.linalg.det(AR), abs(np.linalg.det(M))**2))
    report(f"  実行列は J と可換 (n={n})", np.allclose(AR @ J0(n), J0(n) @ AR))

# ---------- (g, J, ω) の三つ組 ----------
def random_herm_pos(n):
    A = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
    return A @ A.conj().T + n*np.eye(n)

def real_metric_from_gjk(G):
    """g_{j k̄} = G[j,k] (エルミート正定値) から実計量 g を作る: g = g_{jk̄}(dz^j⊗dz̄^k + dz̄^k⊗dz^j)"""
    n = G.shape[0]
    g = np.zeros((2*n,2*n), complex)
    for j in range(n):
        for k in range(n):
            g += G[j,k]*(np.outer(dz(n,j), dzb(n,k)) + np.outer(dzb(n,k), dz(n,j)))
    return g

for n in (1,2,3):
    G = random_herm_pos(n)
    g = real_metric_from_gjk(G)
    ok = np.allclose(g.imag, 0) and np.allclose(g, g.T) and np.all(np.linalg.eigvalsh(g.real) > 0)
    J = J0(n)
    ok &= np.allclose(J.T @ g @ J, g)     # J と両立
    report(f"g_(jk̄) から作った g は実・対称・正定値・J 両立 (n={n})", ok)
    # g_C(∂_j, ∂_kbar) = G[j,k], g_C(∂_j,∂_k)=0
    ok = all(np.isclose(d_hol(n,j) @ g @ d_ahol(n,k), G[j,k]) and np.isclose(d_hol(n,j) @ g @ d_hol(n,k), 0)
             for j in range(n) for k in range(n))
    report(f"g_C(∂_j,∂_k̄) = g_(jk̄), g_C(∂_j,∂_k)=0 (n={n})", ok)
    # ω(u,v) = g(Ju,v) を 2 形式の行列 Ω_ab = ω(e_a,e_b) で
    g = g.real
    Om = (J.T @ g)     # ω(u,v) = (Ju)^T g v = u^T J^T g v
    ok = np.allclose(Om, -Om.T)
    # i g_{jk̄} dz^j∧dz̄^k の行列
    Om2 = np.zeros((2*n,2*n), complex)
    for j in range(n):
        for k in range(n):
            Om2 += 1j*G[j,k]*(np.outer(dz(n,j), dzb(n,k)) - np.outer(dzb(n,k), dz(n,j)))
    ok &= np.allclose(Om2, Om)
    report(f"ω = g(J·,·) = i g_(jk̄) dz^j∧dz̄^k (n={n})", ok)
    # g(u,v) = ω(u,Jv)
    report(f"g(u,v) = ω(u,Jv) (n={n})", np.allclose(Om @ J, g))
    # h = g - iω, H(v^{1,0}, w^{1,0}) = g_C(ξ, η̄) = (1/2) h(v,w)
    u = rng.normal(size=2*n); w = rng.normal(size=2*n)
    h = u @ g @ w - 1j*(u @ Om @ w)
    xi = 0.5*(u - 1j*(J@u)); eta = 0.5*(w - 1j*(J@w))
    H = xi @ g @ eta.conj()
    report(f"H(v^(1,0),w^(1,0)) = h(v,w)/2 (n={n})", np.isclose(H, h/2))
    # h(v,w) = 2 g_{jk̄} v^j \bar w^k, v^j = dz^j(v)
    vj = np.array([dz(n,j) @ u for j in range(n)]); wj = np.array([dz(n,j) @ w for j in range(n)])
    report(f"h(v,w) = 2 g_(jk̄) v^j w^k̄ (n={n})", np.isclose(h, 2*vj @ G @ wj.conj()))
    # h は第1成分で C 線形: h(Jv,w) = i h(v,w)
    hJ = (J@u) @ g @ w - 1j*((J@u) @ Om @ w)
    report(f"h(Jv,w) = i h(v,w) (n={n})", np.isclose(hJ, 1j*h))
    # ω(v,Jv) = 2 g_{jk̄} v^j v^k̄ > 0
    val = u @ Om @ (J@u)
    report(f"ω(v,Jv) = 2 g_(jk̄) v^j v̄^k (n={n})", np.isclose(val, 2*(vj @ G @ vj.conj()).real))
    # ω^n = n! 2^n det(g_{jk̄}) vol, ω^n/n! = vol_g = sqrt(det g_real) vol
    # 2 形式の n 乗を評価: ω^n(e_1..e_2n) = Pf 的。行列 Om の Pfaffian * n!
    def pfaff(A):
        A = np.array(A, dtype=complex); m = A.shape[0]
        if m == 0: return 1
        s = 0
        for j in range(1, m):
            idx = [k for k in range(1, m) if k != j]
            s += (-1)**(j-1) * A[0,j] * pfaff(A[np.ix_(idx, idx)])
        return s
    omn = math.factorial(n) * pfaff(Om)   # ω^n(e_1,...,e_2n) = n! Pf(Ω)（行列式規約）
    report(f"ω^n = n! 2^n det(g_(jk̄)) vol (n={n})", np.isclose(omn, math.factorial(n)*2**n*np.linalg.det(G)), str(np.round(omn,6)))
    report(f"ω^n/n! = sqrt(det g_R) vol (n={n})", np.isclose(omn/math.factorial(n), math.sqrt(np.linalg.det(g))))

# pfaffian と ω^n の関係の検査（標準形 ω = Σ dx∧dy で ω^n = n! vol）
for n in (1,2,3):
    G = 0.5*np.eye(n)
    g = real_metric_from_gjk(G).real
    report(f"標準計量: g_R = I (n={n})", np.allclose(g, np.eye(2*n)))

# ---------- U(n) = O(2n)∩GL(n,C)∩Sp(2n)（2つで3つ目） ----------
for n in (1,2,3):
    A = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
    Q, _ = np.linalg.qr(A)
    QR = np.zeros((2*n,2*n))
    for j in range(n):
        for k in range(n):
            a, b = Q[j,k].real, Q[j,k].imag
            QR[2*j:2*j+2, 2*k:2*k+2] = [[a,-b],[b,a]]
    J = J0(n); Om0 = J.T  # 標準 ω = g(J.,.) with g = I
    ok = np.allclose(QR.T @ QR, np.eye(2*n)) and np.allclose(QR @ J, J @ QR) and np.allclose(QR.T @ Om0 @ QR, Om0)
    report(f"U(n) の元は直交・J可換・シンプレクティック (n={n})", ok)
# 補題：直交かつシンプレクティックなら J 可換（A^T A = I, A^T Ω A = Ω, Ω = J^T = -J）
#   A^T J A = J かつ A^T = A^{-1} ⇒ A^{-1} J A = J ⇒ JA = AJ。代数的に明らか。

# ---------- 正定値 (1,1) 形式の判定（問 A_positive） ----------
# i(a dz1∧dz̄1 + b dz1∧dz̄2 + b̄ dz2∧dz̄1 + c dz2∧dz̄2)、ω^2 = 2·i^2·det·dz1∧dz̄1∧dz2∧dz̄2 = 8 det · vol
a, b, c = 2.0, 1+1j, 3.0
G = np.array([[a, b],[np.conj(b), c]])
n = 2
Om2 = np.zeros((4,4), complex)
for j in range(n):
    for k in range(n):
        Om2 += 1j*G[j,k]*(np.outer(dz(n,j), dzb(n,k)) - np.outer(dzb(n,k), dz(n,j)))
def pf4(A): return A[0,1]*A[2,3] - A[0,2]*A[1,3] + A[0,3]*A[1,2]
report("ω^2 = 8(ac-|b|^2) vol （n=2）", np.isclose(2*pf4(Om2), 8*(a*c-abs(b)**2)), str(2*pf4(Om2)))

# ---------- Cauchy-Riemann（問 A_CR） ----------
def dbar_num(f, z, k, h=1e-6):
    # ∂/∂z̄^k = (∂_x + i ∂_y)/2
    e = np.zeros(len(z), complex); e[k] = 1
    fx = (f(z + h*e) - f(z - h*e))/(2*h)
    fy = (f(z + 1j*h*e) - f(z - 1j*h*e))/(2*h)
    return 0.5*(fx + 1j*fy)
def d_num(f, z, k, h=1e-6):
    e = np.zeros(len(z), complex); e[k] = 1
    fx = (f(z + h*e) - f(z - h*e))/(2*h)
    fy = (f(z + 1j*h*e) - f(z - 1j*h*e))/(2*h)
    return 0.5*(fx - 1j*fy)
z = np.array([0.3+0.2j, -0.7+0.4j])
f1 = lambda z: np.exp(z[0]*z[1])
f2 = lambda z: z[0]*np.conj(z[1])
f3 = lambda z: abs(z[0])**2
report("e^{z1 z2} は正則", abs(dbar_num(f1,z,0))<1e-8 and abs(dbar_num(f1,z,1))<1e-8)
report("z1 z̄2: ∂_{2̄} = z1", np.isclose(dbar_num(f2,z,1), z[0]))
report("|z1|^2: ∂_{1̄} = z1", np.isclose(dbar_num(f3,z,0), z[0]))

# ---------- 1 変数 ∂̄ 方程式（問 A_dbarsol）： u(z) = -(1/π)∫ e^{-|ζ|^2}/(ζ-z) dA = (1-e^{-|z|^2})/z ----------
def u_integral(z, R=7.0, Nr=1400, Nt=1400):
    r = (np.arange(Nr)+0.5)*R/Nr
    t = (np.arange(Nt)+0.5)*2*np.pi/Nt
    rr, tt = np.meshgrid(r, t, indexing='ij')
    zeta = rr*np.exp(1j*tt)
    integrand = np.exp(-rr**2)/(zeta - z) * rr
    return -(1/np.pi)*integrand.sum()*(R/Nr)*(2*np.pi/Nt)
for zz in (0.37+0.21j, 1.3-0.4j):
    ui = u_integral(zz)
    ue = (1-np.exp(-abs(zz)**2))/zz
    report(f"∂̄ の解の積分公式 z={zz}", abs(ui-ue) < 2e-3, f"{ui:.5f} vs {ue:.5f}")
uf = lambda z: (1-np.exp(-abs(z[0])**2))/z[0]
zz = np.array([0.5-0.3j])
report("∂̄[(1-e^{-|z|^2})/z] = e^{-|z|^2}", np.isclose(dbar_num(uf, zz, 0), np.exp(-abs(zz[0])**2)))

# Cauchy–Pompeiu の符号: f = z̄、単位円板、z=0.3
z0 = 0.3+0.1j
th = (np.arange(4000)+0.5)*2*np.pi/4000
zeta = np.exp(1j*th); dzeta = 1j*zeta*(2*np.pi/4000)
bd = (np.conj(zeta)/(zeta - z0)*dzeta).sum()/(2j*np.pi)
# 面積分: (1/2πi) ∫ (∂f/∂ζ̄)/(ζ-z) dζ∧dζ̄,  dζ∧dζ̄ = -2i dA
r = (np.arange(1500)+0.5)/1500; t = (np.arange(1500)+0.5)*2*np.pi/1500
rr, tt = np.meshgrid(r, t, indexing='ij'); Z = rr*np.exp(1j*tt)
ar = (1/(Z - z0)*rr).sum()*(1/1500)*(2*np.pi/1500)*(-2j)/(2j*np.pi)
report("Cauchy–Pompeiu（f = z̄）", abs(bd + ar - np.conj(z0)) < 3e-3, f"{bd+ar:.5f} vs {np.conj(z0):.5f}")

# ---------- 2次曲線のパラメータ表示（問 A_conic） ----------
def conic(s, t): return np.array([s*s - t*t, 1j*(s*s + t*t), 2*s*t])
okc = True
for _ in range(5):
    s, t = rng.normal()+1j*rng.normal(), rng.normal()+1j*rng.normal()
    Z = conic(s, t)
    okc &= abs((Z**2).sum()) < 1e-10 and np.linalg.norm(Z) > 0
report("[s^2-t^2 : i(s^2+t^2) : 2st] は z0^2+z1^2+z2^2=0 上", okc)
# 逆写像: Z0 - i Z1 = 2 s^2... 検証: Z0 + (-i)Z1 = s^2 - t^2 + s^2 + t^2 = 2s^2, Z0 + i Z1 = -2t^2
s, t = 0.7+0.2j, -0.3+1.1j
Z = conic(s, t)
report("Z0 - iZ1 = 2s^2, Z0 + iZ1 = -2t^2, Z2 = 2st", np.isclose(Z[0]-1j*Z[1], 2*s*s) and np.isclose(Z[0]+1j*Z[1], -2*t*t) and np.isclose(Z[2], 2*s*t))

# ---------- R^4 の可積分でない概複素構造（問 A_nonint） ----------
# T^{0,1} = span{ ∂_{1̄}, ∂_{2̄} + z̄^1 ∂_1 }。J を実 4x4 行列場として作り、Nijenhuis テンソルを差分で計算
def frames(p):
    # p = (x1,y1,x2,y2)
    z1 = p[0] + 1j*p[1]
    W1 = d_ahol(2,0)
    W2 = d_ahol(2,1) + np.conj(z1)*d_hol(2,0)
    return W1, W2
def Jfield(p):
    W1, W2 = frames(p)
    B = np.column_stack([W1, W2, W1.conj(), W2.conj()])
    D = np.diag([-1j, -1j, 1j, 1j])
    J = B @ D @ np.linalg.inv(B)
    return J.real, np.abs(J.imag).max()
p0 = np.array([0.3, -0.2, 0.5, 0.1])
Jp, im = Jfield(p0)
report("J は実で J^2 = -1", im < 1e-12 and np.allclose(Jp@Jp, -np.eye(4)))
def bracket(X, Y, p, h=1e-5):
    # [X,Y]^a = X^b ∂_b Y^a - Y^b ∂_b X^a （X, Y は p -> R^4/C^4 の関数）
    def deriv(F, v):
        return (F(p + h*v) - F(p - h*v))/(2*h)
    return deriv(Y, X(p)) - deriv(X, Y(p))
# 一般の（滑らかな）方向でベクトル場を一定ベクトルとして取ると、[X,Y] = 0 なので
# N(X,Y) = [JX,JY] - J[JX,Y] - J[X,JY] - [X,Y] は J の微分だけで決まる。
def Nij(Xc, Yc, p):
    X = lambda q: Xc.astype(complex); Y = lambda q: Yc.astype(complex)
    JX = lambda q: Jfield(q)[0] @ Xc; JY = lambda q: Jfield(q)[0] @ Yc
    Jm = Jfield(p)[0]
    return bracket(JX, JY, p) - Jm @ bracket(JX, Y, p) - Jm @ bracket(X, JY, p) - bracket(X, Y, p)
# 複素ベクトルで N(W1,W2) を計算（N は実双線形なので複素化で双線形に拡張）
def NijC(A, B, p):
    return (Nij(A.real, B.real, p) - Nij(A.imag, B.imag, p)) + 1j*(Nij(A.real, B.imag, p) + Nij(A.imag, B.real, p))
W1, W2 = frames(p0)
# ここで W1, W2 を「ベクトル場」として扱うには、W2 は p に依存する。テンソル性により点ごとの値で十分。
N12 = NijC(W1, W2, p0)
# 期待値: N(Z̄,W̄) = -4 [Z̄,W̄]^{1,0}, [W1, W2] = ∂_1 （場として） → N = -4 ∂_1
report("Nijenhuis: N(W1,W2) = -4 ∂_1 （R^4 の例）", np.allclose(N12, -4*d_hol(2,0), atol=1e-6), str(np.round(N12,6)))

# ---------- i∂∂̄ log(1+|z|^2) の行列（問 A_ddbar） ----------
def phi(z): return np.log(1 + (abs(z)**2).sum())
def ddbar_num(f, z, j, k, h=1e-4):
    g = lambda w: dbar_num(f, w, k, h)
    return d_num(g, z, j, h)
for n in (1, 2, 3):
    z = rng.normal(size=n) + 1j*rng.normal(size=n)
    s = 1 + (abs(z)**2).sum()
    M = np.array([[ddbar_num(phi, z, j, k) for k in range(n)] for j in range(n)])
    Mex = (s*np.eye(n) - np.outer(z.conj(), z))/s**2   # 成分 (j,k) = (δ_jk s - z̄^j z^k)/s^2
    ev = np.sort(np.linalg.eigvalsh(Mex))
    exp_ev = np.sort([1/s**2] + [1/s]*(n-1))
    report(f"∂_j∂_k̄ log(1+|z|^2) の公式と固有値 (n={n})", np.allclose(M, Mex, atol=1e-5) and np.allclose(ev, exp_ev))

# n=1: i∂∂̄ log(1+|z|^2) = i dz∧dz̄/(1+|z|^2)^2 = 2 dx∧dy/(1+r^2)^2, 面積 2π
r = (np.arange(200000)+0.5)*0.001
area = (2/(1+r**2)**2 * 2*np.pi*r).sum()*0.001
report("∫_C i∂∂̄log(1+|z|^2) = 2π（数値）", abs(area - 2*np.pi) < 1e-3, f"{area:.5f}")
# i∂∂̄ f = (Δf/2) dx∧dy の確認（f = |z|^2 → 2 dx∧dy）
report("i∂∂̄|z|^2 = 2dx∧dy: f_{z z̄}=1", np.isclose(ddbar_num(lambda w: abs(w[0])**2, np.array([0.2+0.1j]), 0, 0), 1))

# ---------- トーラス：dz̄ が ∂̄ 完全でないことの最後の一歩 ----------
tau = 0.3 + 1.2j
report("c=-λ̄/λ が λ=1,τ で一致しない（τ∉R）", not np.isclose(-1, -np.conj(tau)/tau))

# ---------- 1 変数の H^{0,1}(C)=0 の証明で使う事実：Taylor 多項式の一様近似（例） ----------
# h(z) = 1/(z-3) は |z|<3 で正則、|z|<=2 で Taylor 多項式が一様に近づく
zz = 2*np.exp(1j*np.linspace(0, 2*np.pi, 400))
h = 1/(zz-3)
errs = []
for N in (5, 10, 20, 40):
    p = sum(-(zz**m)/3**(m+1) for m in range(N+1))
    errs.append(np.abs(h - p).max())
report("Taylor 近似の誤差が減少（|z|≤2, 1/(z-3)）", all(errs[i+1] < errs[i] for i in range(3)), str(np.round(errs, 6)))

# ---------- Cauchy の評価（問 A_cauchyest）：多重円板の係数公式 ----------
# f = e^{z1+2 z2}, a=0, r=(1,1), c_(1,1) = 2 （∂1∂2 f(0) = 2）
N = 256
t = (np.arange(N)+0.5)*2*np.pi/N
T1, T2 = np.meshgrid(t, t, indexing='ij')
Z1, Z2 = np.exp(1j*T1), np.exp(1j*T2)
F = np.exp(Z1 + 2*Z2)
# c_α = (2πi)^{-2} ∫ f/(ζ^{α+1}) dζ1 dζ2,  dζ = iζ dt
c11 = (F/(Z1**2*Z2**2) * (1j*Z1)*(1j*Z2)).sum()*(2*np.pi/N)**2/(2j*np.pi)**2
report("多重円板の係数 c_(1,1) = 2 （e^{z1+2z2}）", np.isclose(c11, 2), str(np.round(c11, 10)))

# ---------- Hartogs 図形の議論：Cauchy 積分で延長（数値例） ----------
# f(z1,z2) = 1/(z1^2 + z2^2 - 4)?? これは原点付近で正則なので延長は自明。代わりに
# f = z1/z2 のような関数は z2=0 に沿って特異（余次元1）で延長できない、という確認のみ。
report("特異点集合が余次元1なら延長は起こらない例（1/z1）: 記述のみ", True)

print()
print("ALL OK" if ok_all else "SOME CHECK FAILED")

# ---------- 追加：トレースの公式 n β∧ω^{n-1} = (tr_ω β) ω^n ----------
def form_matrix(G, n):
    Om = np.zeros((2*n,2*n), complex)
    for j in range(n):
        for k in range(n):
            Om += 1j*G[j,k]*(np.outer(dz(n,j), dzb(n,k)) - np.outer(dzb(n,k), dz(n,j)))
    return Om
def wedge2(forms_mats, vecs_basis):
    """2 形式の列（行列表示）の外積を e_1..e_2m に評価（行列式規約）。全置換の和を 2^m m! で割る形。"""
    m = len(forms_mats); N = 2*m
    tot = 0
    for perm in itertools.permutations(range(N)):
        sgn = np.linalg.det(np.eye(N)[list(perm)])
        prod = 1
        for a in range(m):
            prod *= forms_mats[a][perm[2*a], perm[2*a+1]]
        tot += sgn*prod
    return tot/(2**m)
for n in (2, 3):
    G = random_herm_pos(n)
    B = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n)); B = B + B.conj().T
    Om = form_matrix(G, n); Bm = form_matrix(B, n)
    lhs = n*wedge2([Bm] + [Om]*(n-1), None)
    on = wedge2([Om]*n, None)
    tr = np.trace(np.linalg.inv(G.T) @ B.T) if False else np.trace(np.linalg.solve(G, B))  # g^{k̄ j} β_{j k̄}
    report(f"n β∧ω^(n-1) = (g^(k̄j) β_(jk̄)) ω^n  (n={n})", np.isclose(lhs, tr*on), f"{lhs:.4f} vs {tr*on:.4f}")
    # ω^n の 2 通りの計算が一致（pfaff 版と置換版）
    report(f"  ω^n: 置換版 = n! 2^n det G (n={n})", np.isclose(on, math.factorial(n)*2**n*np.linalg.det(G)))
# (iξ∧ξ̄)(v,Jv) = 2|ξ(v)|^2
n = 2
xi = rng.normal(size=n) + 1j*rng.normal(size=n)   # ξ = xi_j dz^j
X = sum(xi[j]*dz(n,j) for j in range(n))
M = 1j*(np.outer(X, X.conj()) - np.outer(X.conj(), X))
v = rng.normal(size=2*n)
report("(iξ∧ξ̄)(v,Jv) = 2|ξ(v)|^2", np.isclose(v @ M @ (J0(n) @ v), 2*abs(X @ v)**2))
# ∂̄ 閉条件の例: α = z̄2 dz̄1 + z̄1 dz̄2 = ∂̄(z̄1 z̄2)
report("∂̄(z̄1 z̄2) の係数 = (z̄2, z̄1)", np.isclose(dbar_num(lambda w: np.conj(w[0]*w[1]), np.array([0.3+0.1j,0.2-0.5j]), 0), np.conj(0.2-0.5j)))
# H^{0,1}(CP^1)=0 の証明の Laurent 分解の例: 1/(z(z-1)) on 0<|z|<1 は U0∩U1 上では正則でない（z=1）ので例は z^{-1}+z
# Grassmannian 座標変換：G(2,4) で [I|A] -> M_J^{-1} M
A = rng.normal(size=(2,2)) + 1j*rng.normal(size=(2,2))
Mm = np.hstack([np.eye(2), A])
cols = [1, 2]
MJ = Mm[:, cols]
Mp = np.linalg.solve(MJ, Mm)
report("Grassmann: 新しい座標行列の J 列は単位行列", np.allclose(Mp[:, cols], np.eye(2)))
print("ALL OK (追加分含む)" if ok_all else "SOME CHECK FAILED")
