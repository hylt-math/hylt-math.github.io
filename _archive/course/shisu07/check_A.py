"""指数定理7 担当 A（§1〜§2・問題）の検算。numpy・fractions・math のみ。"""
import math, cmath
from fractions import Fraction as F
import numpy as np

rng = np.random.default_rng(7)
ok = True
def check(name, cond):
    global ok
    print(("OK  " if cond else "NG  ") + name)
    ok = ok and bool(cond)

# ---------- Mellin 変換（定義 A:def:Mellin、補題 A:lem:Mellin、問 A_mellin） ----------
# M u(lam) = int_0^inf x^{-i lam} u(x) dx/x ; t=-log x で int e^{i lam t} u(e^{-t}) dt
T = np.linspace(-40, 40, 400001); dT = T[1]-T[0]
def mellin_t(ufun, lam):
    x = np.exp(-T)
    return np.sum(np.exp(1j*lam*T)*ufun(x))*dT

# (a)(b) x^mu (log x)^k chi_[0,1]
for mu in [0.7, 1.3+0.4j]:
    for k in [0, 1, 2]:
        lam = 0.8 - 0.3j   # Im lam > -Re mu
        def u(x, mu=mu, k=k):
            return np.where(x <= 1, x**mu*np.log(np.minimum(x, 1.0))**k, 0)
        num = mellin_t(u, lam)
        exact = (-1)**k*math.factorial(k)/(mu-1j*lam)**(k+1)
        check(f"A_mellin (a)(b) mu={mu} k={k}", abs(num-exact) < 1e-3)

# M(x d_x u) = i lam M u ,  M(x^g u)(lam) = M u(lam + i g)
g0 = lambda x: np.exp(-(np.log(x))**2)          # Gauss in t
xdx_g0 = lambda x: -2*np.log(x)*np.exp(-(np.log(x))**2)
for lam in [0.5, -1.2+0.3j]:
    check(f"M(x d_x u)=i lam Mu, lam={lam}", abs(mellin_t(xdx_g0, lam) - 1j*lam*mellin_t(g0, lam)) < 1e-6)
    gam = 0.4
    check(f"M(x^g u)(lam)=Mu(lam+ig), lam={lam}",
          abs(mellin_t(lambda x: x**gam*g0(x), lam) - mellin_t(g0, lam+1j*gam)) < 1e-6)
# 重みつき Plancherel: ||x^{-a} u||^2_{L^2_b} = (1/2pi) int_{Im lam=-a} |Mu|^2
a = 0.3
lhs = np.sum(np.abs(np.exp(a*T)*g0(np.exp(-T)))**2)*dT
xi = np.linspace(-12, 12, 2401); dxi = xi[1]-xi[0]
rhs = sum(abs(mellin_t(g0, s-1j*a))**2 for s in xi)*dxi/(2*math.pi)
check("weighted Plancherel", abs(lhs-rhs) < 1e-4*lhs)
# 解析的にも: Mg0(lam)=sqrt(pi) e^{-lam^2/4}
check("M of Gauss", abs(mellin_t(g0, 0.7-0.2j) - math.sqrt(math.pi)*cmath.exp(-(0.7-0.2j)**2/4)) < 1e-8)

# 補題 A:lem:xpow: x^{i lam}(log x)^k in x^alpha L^2_b near 0 <=> -Im lam > alpha
def in_weighted(lam, alpha):
    # |x^{-alpha} x^{i lam}| = x^{-Im lam - alpha}; integrable^2 against dx/x iff exponent>0
    return (-lam.imag - alpha) > 0
check("xpow: x^{1/2} in L^2_b, x^0 not", in_weighted(-0.5j, 0) and not in_weighted(0j, 0))

# ---------- 命題 A:prop:line, A:prop:cyl の定数 ----------
for _ in range(2000):
    alpha = rng.uniform(-3, 3); delta = rng.uniform(0.05, 2)
    b = rng.choice([-1, 1])*rng.uniform(delta, 10)
    lam = b + alpha
    check_val = 1+lam**2 <= (2+(1+2*alpha**2)/delta**2)*b**2 + 1e-12
    if not check_val:
        check("prop cyl constant", False); break
else:
    check("prop cyl constant <lam>^2 <= (2+(1+2a^2)/d^2) b^2", True)

# 補題 A:lem:ode の等式 ||v'+bv||^2 = ||v'||^2 + b^2||v||^2 （v in H^1(R)）
t = np.linspace(-30, 30, 600001); dt = t[1]-t[0]
v = np.exp(-t**2)*(1+t); vp = np.gradient(v, dt); b = 1.7
check("||v'+bv||^2 = ||v'||^2+b^2||v||^2",
      abs(np.sum((vp+b*v)**2)-np.sum(vp**2)-b**2*np.sum(v**2))*dt < 1e-6)

# ---------- 例 A:ex:twoend ----------
def twoend(spec, ap, am):
    ker = sum(1 for l in spec if ap < l < am)
    coker = sum(1 for l in spec if am < l < ap)
    return ker, coker
spec = [-2, -1, 0, 0, 0.5, 3]   # dim Ker A = 2
k, c = twoend(spec, 0.1, -0.1)
check("twoend eps: index = -dim Ker A", k-c == -2)
k, c = twoend(spec, -1.5, 1.5)
check("twoend alpha=-1.5: index = #{-1.5<l<1.5}", k-c == 4)

# ---------- 問 A_halfline2 ----------
def ind_half(m, alpha):
    return sum(1 for gam in (m, -m) if gam > alpha)
check("A_halfline2 m=1", [ind_half(1, a) for a in (-2, 0, 2)] == [2, 1, 0])
check("A_halfline2 m=0", [ind_half(0, a) for a in (-0.5, 0.5)] == [2, 0])
# L = (-d+m)(d+m) = -d^2+m^2 on test function
m = 1.3; w = np.exp(-t**2)
w1 = np.gradient(w, dt); w2 = np.gradient(w1, dt)
inner = w1 + m*w; outer = -np.gradient(inner, dt) + m*inner
check("(-d+m)(d+m) = -d^2+m^2", np.max(np.abs(outer-(-w2+m**2*w))[1000:-1000]) < 1e-5)

# ---------- 問 A_bdf ----------
# x' = e^{f(th)} x ; P = x dx + i dth ; in (x',th): (1+i f') x'dx' + i dth
# I'(P,lam) = e^{-i lam f}(i lam + i dth) e^{i lam f}
N = 256; th = np.arange(N)*2*np.pi/N
f = 0.3*np.sin(th) + 0.1*np.cos(2*th); fp = 0.3*np.cos(th) - 0.2*np.sin(2*th)
def dth(u):
    k = np.fft.fftfreq(N, 1/N)
    return np.fft.ifft(1j*k*np.fft.fft(u))
vv = np.exp(np.cos(th)) + 0j
for lam in [0.7, 1.1-0.4j]:
    lhs = (1+1j*fp)*1j*lam*vv + 1j*dth(vv)
    rhs = np.exp(-1j*lam*f)*(1j*lam*np.exp(1j*lam*f)*vv + 1j*dth(np.exp(1j*lam*f)*vv))
    check(f"A_bdf conjugation lam={lam}", np.max(np.abs(lhs-rhs)) < 1e-9)
# 座標変換 x dx, dth の公式を数値微分で
def U(x, th_):  # 任意の関数
    return np.sin(x*3+th_)*np.exp(x)
x0, th0, h = 0.37, 1.1, 1e-5
ff = lambda s: 0.3*math.sin(s)+0.1*math.cos(2*s)
ffp = lambda s: 0.3*math.cos(s)-0.2*math.sin(2*s)
# W(x',th) := U(e^{-f}x', th)
W = lambda xp, s: U(math.exp(-ff(s))*xp, s)
xp0 = math.exp(ff(th0))*x0
dth_old = (U(x0, th0+h)-U(x0, th0-h))/(2*h)          # d_th at fixed x
dth_new = (W(xp0, th0+h)-W(xp0, th0-h))/(2*h)        # d_th at fixed x'
xpdxp = xp0*(W(xp0+h, th0)-W(xp0-h, th0))/(2*h)
xdx = x0*(U(x0+h, th0)-U(x0-h, th0))/(2*h)
check("A_bdf x dx = x' dx'", abs(xdx-xpdxp) < 1e-7)
check("A_bdf d_th = d_th' + f' x' dx'", abs(dth_old-(dth_new+ffp(th0)*xpdxp)) < 1e-7)

# ---------- 例 A:ex:cone, 問 A_cone ----------
# x^2 Delta = -(x dx)^2 -(n-2) x dx + nu ; on x^{-g}: -g^2 + (n-2) g + nu = 0
good = True
for n in range(2, 9):
    for k in range(0, 8):
        nu = k*(k+n-2)
        gp, gm = k+n-2, -k
        good &= (-gp*gp+(n-2)*gp+nu == 0) and (-gm*gm+(n-2)*gm+nu == 0)
        disc = (n-2)**2+4*nu
        good &= math.isclose(((n-2)+math.sqrt(disc))/2, gp) and math.isclose(((n-2)-math.sqrt(disc))/2, gm)
check("cone: gamma_+ = k+n-2, gamma_- = -k on S^{n-1}", good)
# (b) L^2 at the tip: gamma < n/2
res_b = {n: [k for k in range(6) if F(k+n-2) < F(n, 2)] for n in range(2, 8)}
check("A_cone (b): gamma_+ in L^2 only n=2,3 with k=0",
      res_b == {2: [0], 3: [0], 4: [], 5: [], 6: [], 7: []})
# (c) alpha=-n/2 not allowed <=> gamma_+ = n/2 for some k>=0
bad = [n for n in range(2, 30) if any(F(k+n-2) == F(n, 2) for k in range(40))]
check("A_cone (c): exceptional n = 2, 4", bad == [2, 4])
# radial Laplacian check: Delta = -dr^2 -(n-1)/r dr + Delta_Y/r^2 on r^{-g} phi_k
for n in [2, 3, 4, 5]:
    for k in [0, 1, 2]:
        for g in (k+n-2, -k):
            r = 0.83
            val = -(-g)*(-g-1)*r**(-g-2) - (n-1)/r*(-g)*r**(-g-1) + k*(k+n-2)*r**(-g)/r**2
            good &= abs(val) < 1e-12
check("cone: r^{-gamma} phi_k harmonic", good)

# ---------- 問 A_bLap ----------
# g = dx^2/x^2 + (1+x)^2 dth^2 ;  Delta = -(x dx)^2 - dth^2 + x Q
# Q = -(1/(1+x)) x dx + ((2+x)/(1+x)^2) dth^2
def Delta_formula(u, x, s, h=1e-4):
    # -1/(1+x) x dx((1+x) x dx u) - dth^2 u/(1+x)^2
    xdxu = lambda xx, ss: xx*(u(xx+h, ss)-u(xx-h, ss))/(2*h)
    inner = lambda xx, ss: (1+xx)*xdxu(xx, ss)
    term1 = -1/(1+x)*x*(inner(x+h, s)-inner(x-h, s))/(2*h)
    d2 = (u(x, s+h)-2*u(x, s)+u(x, s-h))/h**2
    return term1 - d2/(1+x)**2
def Delta_expanded(u, x, s, h=1e-4):
    xdx = lambda fun: (lambda xx, ss: xx*(fun(xx+h, ss)-fun(xx-h, ss))/(2*h))
    xdx2 = xdx(xdx(u))(x, s)
    d2 = (u(x, s+h)-2*u(x, s)+u(x, s-h))/h**2
    Q = -1/(1+x)*xdx(u)(x, s) + (2+x)/(1+x)**2*d2
    return -xdx2 - d2 + x*Q
uu = lambda xx, ss: math.exp(xx)*math.cos(2*ss) + xx**2*math.sin(ss)
check("A_bLap expansion", abs(Delta_formula(uu, 0.4, 0.9)-Delta_expanded(uu, 0.4, 0.9)) < 1e-4)
# metric Laplacian from sqrt(det g) = (1+x)/x , compare with term1 form
def Delta_metric(u, x, s, h=1e-4):
    sq = lambda xx: (1+xx)/xx
    Fx = lambda xx, ss: sq(xx)*xx**2*(u(xx+h, ss)-u(xx-h, ss))/(2*h)
    Fs = lambda xx, ss: sq(xx)*(1+xx)**-2*(u(xx, ss+h)-u(xx, ss-h))/(2*h)
    return -(1/sq(x))*((Fx(x+h, s)-Fx(x-h, s))/(2*h) + (Fs(x, s+h)-Fs(x, s-h))/(2*h))
check("A_bLap metric Laplacian", abs(Delta_metric(uu, 0.4, 0.9)-Delta_formula(uu, 0.4, 0.9)) < 1e-4)
# roots lam = +- i k
check("A_bLap roots", all(abs((1j*k)**2 + k**2) < 1e-12 for k in range(5)))

# ---------- 問 A_dbar / 例 A:ex:discdbar ----------
z0 = 0.6*cmath.exp(0.8j); h = 1e-6
G = lambda z: z**2*z.conjugate() + cmath.exp(z.conjugate())   # 任意の関数
d_zbar = 0.5*((G(z0+h)-G(z0-h))/(2*h) + 1j*(G(z0+1j*h)-G(z0-1j*h))/(2*h))
x0_, th0_ = abs(z0), cmath.phase(z0)
Gp = lambda x, s: G(x*cmath.exp(1j*s))
xdx = x0_*(Gp(x0_+h, th0_)-Gp(x0_-h, th0_))/(2*h)
dth_ = (Gp(x0_, th0_+h)-Gp(x0_, th0_-h))/(2*h)
check("zbar d_zbar = (x dx + i dth)/2", abs(z0.conjugate()*d_zbar - 0.5*(xdx+1j*dth_)) < 1e-6)
d_z = 0.5*((G(z0+h)-G(z0-h))/(2*h) - 1j*(G(z0+1j*h)-G(z0-1j*h))/(2*h))
check("z d_z = (x dx - i dth)/2", abs(z0*d_z - 0.5*(xdx-1j*dth_)) < 1e-6)
# P_a = (x dx + i dth - a)/2 ; on x^{i lam} e^{ik th}: (i lam - k - a)/2 ; root lam=-i(k+a)
a = F(1, 3)
roots = [-(k+a) for k in range(-3, 4)]   # -Im lam = k + a  -> weights
check("A_dbar weight 0 allowed iff a not in Z", all(r != 0 for r in roots))
check("A_dbar a=1/3: x^{k+1/3} in L^2_b iff k>=0",
      [k for k in range(-3, 4) if k + a > 0] == [0, 1, 2, 3])
# x^a z^k is a formal solution: P_a(x^{k+a} e^{ik th}) = 0
xx, ss = 0.5, 0.3; aa = 1/3; kk = 2
fun = lambda x, s: x**(kk+aa)*cmath.exp(1j*kk*s)
xdx_f = xx*(fun(xx+h, ss)-fun(xx-h, ss))/(2*h)
dth_f = (fun(xx, ss+h)-fun(xx, ss-h))/(2*h)
check("x^a z^k solves P_a", abs(0.5*(xdx_f+1j*dth_f-aa*fun(xx, ss))) < 1e-7)

# ---------- 指数定理6 との対応（表 A:tab:corr、注意 A:rem:shisu6） ----------
# x = e^{u-1} -> x dx = du ;  D+ = sigma(x dx + A) ; spec_b = { i mu }, bad weights = -spec A
specA = [-1.5, 0, 2]
specb = [1j*mu for mu in specA]
bad_weights = sorted(-l.imag for l in specb)
check("shisu06 correspondence: bad weights = -spec A", bad_weights == sorted(-mu for mu in specA))
uu0 = 0.37; check("x=e^{u-1}: x dx = d_u", abs(math.exp(uu0-1)*math.exp(-(uu0-1)) - 1) < 1e-15)

print("ALL OK" if ok else "SOME CHECK FAILED")
