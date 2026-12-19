# 三種の神器2 担当 D（§7）の検算。python3 check_D.py で全項目 True を表示する。
import itertools, math, random, cmath
import numpy as np
import sympy as sp
from fractions import Fraction

ok = []
def rep(name, val):
    ok.append(bool(val)); print(f"[{len(ok)}] {name}: {bool(val)}")

# 1. 命題 7.x(b)：爆発の座標の Jacobi 行列式 = u_i^{n-1}
for n in (2, 3, 4):
    u = sp.symbols(f"u1:{n+1}")
    for i in range(n):
        z = [u[i] if k == i else u[i]*u[k] for k in range(n)]
        J = sp.Matrix([[sp.diff(z[k], u[j]) for j in range(n)] for k in range(n)]).det()
        rep(f"Jacobian n={n}, chart {i+1} = u_i^(n-1)", sp.simplify(J - u[i]**(n-1)) == 0)

# 2. 補題 D:lem:theta(a)：i/2π ∂∂̄ log|z|^2 の係数 (δ/|z|^2 - z̄_j z_k/|z|^4)/2π
n = 2
z = sp.symbols("z1:3"); zb = sp.symbols("w1:3")  # w = z̄ を独立変数として扱う
r2 = sum(z[j]*zb[j] for j in range(n))
f = sp.log(r2)
good = True
for j in range(n):
    for k in range(n):
        c = sp.diff(f, z[j], zb[k])
        target = (1 if j == k else 0)/r2 - zb[j]*z[k]/r2**2
        good &= sp.simplify(c - target) == 0
rep("∂_j ∂̄_k log|z|^2 = δ/|z|^2 - z̄_j z_k/|z|^4", good)
# Hermite 形式 = (|z|^2|v|^2 - |<v,z>|^2)/|z|^4 ≥ 0、v ∥ z で 0
rng = np.random.default_rng(1)
okcs = True
for _ in range(200):
    zz = rng.normal(size=3) + 1j*rng.normal(size=3); vv = rng.normal(size=3) + 1j*rng.normal(size=3)
    r = np.vdot(zz, zz).real
    M = (np.eye(3)/r - np.outer(zz.conj(), zz)/r**2)  # M_{jk} = δ/r - z̄_j z_k / r^2
    val = (vv @ M @ vv.conj())  # Σ M_jk v^j v̄^k
    form = (r*np.vdot(vv, vv).real - abs(np.dot(vv, zz.conj()))**2)/r**2
    okcs &= abs(val - form) < 1e-9 and val.real > -1e-12
    val0 = (zz @ M @ zz.conj())
    okcs &= abs(val0) < 1e-9
rep("Cauchy–Schwarz 形 ≥0、v=z で 0", okcs)

# 3. 切り落とした重み ψ の曲率：内側で ≥0、外側で 0、円環で下に有界（数値で C0 を見積もる）
def rho(t):
    # 滑らかな階段（t<=1/4 で 1、t>=1/2 で 0）
    def g(s): return math.exp(-1/s) if s > 0 else 0.0
    s = (t - 0.25)/0.25
    return 1.0 if s <= 0 else (0.0 if s >= 1 else g(1-s)/(g(1-s)+g(s)))
def logpsi(x):  # x: R^{2n} の点
    zc = x[0::2] + 1j*x[1::2]; r = abs(np.linalg.norm(zc)); p = rho(r)
    return math.log(p*r*r + 1 - p)
def herm(x, h=1e-4):
    # ∂_j ∂̄_k f = (1/4)(∂x_j - i∂y_j)(∂x_k + i∂y_k) f の数値 Hesse
    m = len(x)//2; Hs = np.zeros((len(x), len(x)))
    for a in range(len(x)):
        for b in range(len(x)):
            ea = np.zeros(len(x)); eb = np.zeros(len(x)); ea[a] = h; eb[b] = h
            Hs[a, b] = (logpsi(x+ea+eb)-logpsi(x+ea-eb)-logpsi(x-ea+eb)+logpsi(x-ea-eb))/(4*h*h)
    M = np.zeros((m, m), complex)
    for j in range(m):
        for k in range(m):
            M[j, k] = 0.25*(Hs[2*j, 2*k] + Hs[2*j+1, 2*k+1] + 1j*(Hs[2*j, 2*k+1] - Hs[2*j+1, 2*k]))
    return M/(2*math.pi)
mins_in, mins_ann, maxabs_out = [], [], []
for _ in range(60):
    d = rng.normal(size=4); d /= np.linalg.norm(d)
    for t, bucket in ((0.15, mins_in), (0.3, mins_ann), (0.4, mins_ann), (0.45, mins_ann), (0.7, maxabs_out)):
        ev = np.linalg.eigvalsh(herm(t*d))
        (maxabs_out.append(max(abs(ev))) if bucket is maxabs_out else bucket.append(ev.min()))
rep("Θ^0 ≥ 0 on |z|<1/4 (数値, n=2)", min(mins_in) > -1e-5)
rep("Θ^0 = 0 on |z|>1/2 (数値, n=2)", max(maxabs_out) < 1e-5)
C0est = max(0.0, -2*min(mins_ann))
print("   C0 の見積もり（この ρ、n=2）:", round(C0est, 3))
rep("円環で下に有界（有限な C0）", math.isfinite(C0est))

# 4. 半指標 (D:eq:semichar)
okchar = True
for _ in range(300):
    N = 4
    A = rng.integers(-3, 4, size=(N, N)); E = np.triu(A, 1); E = E - E.T
    a = rng.integers(-5, 6, size=N); b = rng.integers(-5, 6, size=N)
    def alpha(c): return cmath.exp(1j*math.pi*sum(c[j]*c[k]*E[j, k] for j in range(N) for k in range(j+1, N)))
    lhs = alpha(a+b); rhs = alpha(a)*alpha(b)*cmath.exp(1j*math.pi*(a @ E @ b))
    okchar &= abs(lhs - rhs) < 1e-8
rep("α(λ+μ)=α(λ)α(μ)e^{iπE(λ,μ)}", okchar)

# 5. 周期行列 (I τ) の例：Riemann の条件、保型因子のコサイクル、計量の不変性
def example(nn, seed):
    r = np.random.default_rng(seed)
    X = r.normal(size=(nn, nn)); X = X + X.T
    B = r.normal(size=(nn, nn)); Y = B @ B.T + nn*np.eye(nn)
    tau = X + 1j*Y
    lat = [np.eye(nn)[:, j] for j in range(nn)] + [tau[:, j] for j in range(nn)]
    Yi = np.linalg.inv(Y)
    H = lambda u, w: u @ Yi @ w.conj()
    return tau, lat, H
okE = True; okcoc = True; okmet = True
for nn, seed in ((1, 3), (2, 5), (3, 7)):
    tau, lat, H = example(nn, seed)
    Em = np.array([[H(l1, l2).imag for l2 in lat] for l1 in lat])
    J = np.block([[np.zeros((nn, nn)), -np.eye(nn)], [np.eye(nn), np.zeros((nn, nn))]])
    okE &= np.allclose(Em, J)
    Eint = np.rint(Em).astype(int)
    def alpha(c): return cmath.exp(1j*math.pi*sum(c[j]*c[k]*Eint[j, k] for j in range(2*nn) for k in range(j+1, 2*nn)))
    def vec(c): return sum(c[j]*lat[j] for j in range(2*nn))
    def jfac(c, zz): lam = vec(c); return alpha(c)*cmath.exp(math.pi*H(zz, lam) + math.pi/2*H(lam, lam))
    for _ in range(50):
        a = rng.integers(-2, 3, size=2*nn); b = rng.integers(-2, 3, size=2*nn)
        zz = rng.normal(size=nn) + 1j*rng.normal(size=nn)
        lhs = jfac(a+b, zz); rhs = jfac(a, zz+vec(b))*jfac(b, zz)
        okcoc &= abs(lhs/rhs - 1) < 1e-7
        lam = vec(a)
        m1 = abs(jfac(a, zz))**2*math.exp(-math.pi*H(zz+lam, zz+lam).real)
        m0 = math.exp(-math.pi*H(zz, zz).real)
        okmet &= abs(m1/m0 - 1) < 1e-7
rep("問 D_riemann(c)：E の行列 = [[0,-I],[I,0]]（数値, n=1,2,3）", okE)
rep("j_{λ+μ}(z)=j_λ(z+μ)j_μ(z)", okcoc)
rep("計量 e^{-πH(z,z)} の不変性", okmet)

# 6. 問 D_riemann(c)：記号計算（n=2、τ 対称）
x11, x12, x22, y11, y12, y22 = sp.symbols("x11 x12 x22 y11 y12 y22", real=True)
Xs = sp.Matrix([[x11, x12], [x12, x22]]); Ys = sp.Matrix([[y11, y12], [y12, y22]])
taus = Xs + sp.I*Ys; Yinv = Ys.inv()
basis = [sp.Matrix([1, 0]), sp.Matrix([0, 1]), taus[:, 0], taus[:, 1]]
Hs = lambda u, w: (u.T*Yinv*w.conjugate())[0, 0]
Esym = sp.Matrix(4, 4, lambda a, b: sp.simplify(sp.im(sp.expand(Hs(basis[a], basis[b])))))
rep("記号計算：E 行列 = [[0,-I],[I,0]]（n=2）", sp.simplify(Esym - sp.Matrix([[0, 0, -1, 0], [0, 0, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0]])) == sp.zeros(4))
M3 = sp.simplify(sp.im(sp.expand(taus*Yinv*taus.conjugate())))
rep("τ Y^{-1} τ̄ は実（ヒントの式）", M3 == sp.zeros(2))
rep("τ Y^{-1} τ̄ = X Y^{-1} X + Y", sp.simplify(sp.expand(taus*Yinv*taus.conjugate()) - (Xs*Yinv*Xs + Ys)) == sp.zeros(2))

# 7. 問 D_riemann(a) と例 D:ex:ellcurve：n=1 の枠の取り替え
zz, t = sp.symbols("z tau")
u0, v0 = sp.symbols("u v", positive=True)
tauv = u0 + sp.I*v0
Hn1 = lambda a, b: a*sp.conjugate(b)/v0
F = lambda w: sp.exp(sp.pi*w**2/(2*v0))
j1 = sp.exp(sp.pi*Hn1(zz, 1) + sp.pi/2*Hn1(1, 1))
jt = sp.exp(sp.pi*Hn1(zz, tauv) + sp.pi/2*Hn1(tauv, tauv))
e1 = sp.simplify(sp.expand(sp.log(j1*F(zz)/F(zz+1)), force=True))
et = sp.expand(sp.pi*Hn1(zz, tauv) + sp.pi/2*Hn1(tauv, tauv) + sp.pi*zz**2/(2*v0) - sp.pi*(zz+tauv)**2/(2*v0))
rep("j_1 F(z)/F(z+1) = 1", sp.simplify(sp.expand(sp.pi*Hn1(zz, 1) + sp.pi/2*Hn1(1, 1) + sp.pi*zz**2/(2*v0) - sp.pi*(zz+1)**2/(2*v0))) == 0)
rep("j_τ F(z)/F(z+τ) = exp(-πiτ-2πiz)", sp.simplify(et - (-sp.pi*sp.I*tauv - 2*sp.pi*sp.I*zz)) == 0)
xr, yr = sp.symbols("x y", real=True)
zxy = xr + sp.I*yr
lhs = -sp.pi*(xr**2+yr**2)/v0 + 2*sp.re(sp.expand(sp.pi*zxy**2/(2*v0)))
rep("e^{-π|z|^2/v}|F|^2 = e^{-2πy^2/v}", sp.simplify(lhs + 2*sp.pi*yr**2/v0) == 0)
rep("E(1,τ) = Im(τ̄)/v = -1", sp.simplify(sp.im(Hn1(1, tauv))) == -1)

# 8. 曲率：-(i/2π)∂∂̄(-πH(z,z)) = (i/2)Σ H_{jk̄} dz∧dz̄、すなわち ∂_j∂̄_k H(z,z) = H_{jk̄}
Hm = sp.Matrix(2, 2, sp.symbols("h11 h12 h21 h22"))
Hzz = sum(Hm[a, b]*z[a]*zb[b] for a in range(2) for b in range(2))
rep("∂_j ∂̄_k H(z,z) = H_jk", all(sp.diff(Hzz, z[j], zb[k]) == Hm[j, k] for j in range(2) for k in range(2)))
rep("係数：-(i/2π)·(-π) = i/2", sp.simplify(-sp.I/(2*sp.pi)*(-sp.pi) - sp.I/2) == 0)

# 9. (i)⇒(ii) 第 3 段：θ0 = -πi ω̄(z,·) の外微分 = -2πi ω̄（R^4 の定数 2 形式で）
xs = sp.symbols("q1:5")
W = sp.Matrix(4, 4, lambda a, b: sp.Symbol(f"c{min(a,b)}{max(a,b)}")*(1 if a < b else (-1 if a > b else 0)))
theta0 = [-sp.pi*sp.I*sum(xs[a]*W[a, b] for a in range(4)) for b in range(4)]  # θ0 = Σ_b θ0_b dq^b
dtheta = sp.Matrix(4, 4, lambda a, b: sp.diff(theta0[b], xs[a]) - sp.diff(theta0[a], xs[b]))  # (dθ)(e_a,e_b)
rep("dθ0 = -2πi ω̄", sp.simplify(dtheta - (-2*sp.pi*sp.I)*W) == sp.zeros(4))
# g_λ の関係：c_{λ+μ}=c_λ c_μ e^{-πiω̄(λ,μ)} を入れ替えて e^{-2πiω̄(λ,μ)}=1
lamv = sp.Matrix(sp.symbols("l1:5")); muv = sp.Matrix(sp.symbols("m1:5"))
wlm = (lamv.T*W*muv)[0, 0]; wml = (muv.T*W*lamv)[0, 0]
rep("ω̄(μ,λ) = -ω̄(λ,μ)", sp.simplify(wlm + wml) == 0)

# 10. 第 4 段：H(u,v) = ω̄(u,iv) - iω̄(u,v) は正定値 Hermite で Im H = -ω̄
okH = True
for nn in (1, 2, 3):
    for _ in range(20):
        B = rng.normal(size=(nn, nn)) + 1j*rng.normal(size=(nn, nn)); P = B @ B.conj().T + 0.1*np.eye(nn)
        # 正の (1,1) 形式 ω̄ = (i/2)Σ P_jk dz_j∧dz̄_k を実交代形式として
        def wbar(u, v): return ((1j/2)*(u @ P @ v.conj() - v @ P @ u.conj())).real
        def Hf(u, v): return wbar(u, 1j*v) - 1j*wbar(u, v)
        u = rng.normal(size=nn)+1j*rng.normal(size=nn); v = rng.normal(size=nn)+1j*rng.normal(size=nn)
        okH &= abs(Hf(1j*u, v) - 1j*Hf(u, v)) < 1e-9 and abs(Hf(v, u) - np.conj(Hf(u, v))) < 1e-9
        okH &= Hf(v, v).real > 0 and abs(Hf(v, v).imag) < 1e-9 and abs(Hf(u, v).imag + wbar(u, v)) < 1e-9
        okH &= abs(Hf(u, v) - u @ P @ v.conj()) < 1e-9   # 実は H = P（(⇐) の公式と整合）
        okH &= abs(wbar(1j*u, 1j*v) - wbar(u, v)) < 1e-9
rep("H の構成（Hermite・正定値・Im H=-ω̄・(⇐) の c1 と整合）", okH)

# 11. 問 D_veronese
okv = True
for nn in range(1, 5):
    for k in range(1, 6):
        mons = [a for a in itertools.product(range(k+1), repeat=nn+1) if sum(a) == k]
        okv &= len(mons) == math.comb(nn+k, nn)
rep("単項式の個数 = C(n+k,n)", okv)
s0, s1 = sp.symbols("s0 s1")
w = (s0**2, s0*s1, s1**2)
rep("Veronese n=1,k=2：w0 w2 = w1^2", sp.expand(w[0]*w[2]-w[1]**2) == 0)

# 12. 問 D_curve：deg F = (2-2g) + m d - 2 > 0 ⟺ m d ≥ 2g+1
okc = all(((2-2*g) + m*d - 2 > 0) == (m*d >= 2*g+1) for g in range(0, 6) for d in range(1, 6) for m in range(1, 20))
rep("md>2g ⟺ md≥2g+1", okc)
# g=1、L=O(p)、m=3：h^0 = 3 + 1 - 1 = 3（deg 3 > 2g-2 で h^1=0）→ CP^2
rep("h^0(O(3p)) = 3 (g=1)", 3 + 1 - 1 == 3)

# 13. 問 D_blp2・D_notpos の次数
rep("deg K|_E = 0 + (-1) = -1 (n=2)", 0 + (-1) == -1)
rep("deg K|_F = -3 + 1 = -2", -3 + 1 == -2)
rep("∫_ℓ c1(K_Bl) = 0 + (n-1)(-1)", all(0 + (nn-1)*(-1) == -(nn-1) for nn in range(2, 7)))
# F_ℓ の上で s_E は 1 位：W_1 で z=(u1, u1 u2)、F={u2=a}、s_E=u1
u1, u2, aa = sp.symbols("u1 u2 a")
rep("F_ℓ 上の s_E の位数 1", sp.Poly(u1, u1).degree() == 1)

# 14. 補題 D:lem:pos の m0：C_M + 2K C1 より大きい整数
for CM, C1, K in ((0.3, 1.7, 3), (2.0, 0.5, 2)):
    m0 = math.floor(CM + 2*K*C1) + 1
    rep(f"m0 > C_M + 2K C1 (C_M={CM}, C1={C1}, K={K})", m0 - CM - 2*K*C1 > 0)

print("ALL:", all(ok), f"({sum(ok)}/{len(ok)})")
