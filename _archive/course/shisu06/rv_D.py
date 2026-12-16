# 査読 R-D の検算（numpy と標準ライブラリ math のみ）
import math
import numpy as np

erfc = np.vectorize(math.erfc)
ok = True
def check(name, cond):
    global ok
    print(("OK  " if cond else "NG  ") + name)
    ok = ok and cond

def G(t, x): return np.exp(-x**2/(4*t))/np.sqrt(4*np.pi*t)
def W(k, t, s): return np.exp(k*s)*erfc(s/(2*np.sqrt(t))+k*np.sqrt(t))
def pD(t, u, v): return G(t, u-v)-G(t, u+v)
def pk(k, t, u, v): return G(t, u-v)+G(t, u+v)-k*np.exp(k*k*t)*W(k, t, u+v)

# 補題 D:lem:W (a)(b)
for k in [0.0, 0.7, 2.5]:
    for t in [0.05, 0.4, 1.3]:
        s = np.linspace(0, 3, 31)
        check(f"W(a) k={k},t={t}", np.all(W(k, t, s) <= np.exp(-s**2/(4*t)-k*k*t)+1e-15))
        h = 1e-5
        ds = (W(k, t, s+h)-W(k, t, s-h))/(2*h)
        check(f"W(b1) k={k},t={t}", np.allclose(ds, k*W(k, t, s)-2*np.exp(-k*k*t)*G(t, s), atol=1e-6))
        dt = (W(k, t+h, s)-W(k, t-h, s))/(2*h)
        dss = (W(k, t, s+h)-2*W(k, t, s)+W(k, t, s-h))/h**2
        check(f"W(b2) k={k},t={t}", np.allclose(dt, dss-k*k*W(k, t, s), atol=1e-3))
        # (d)
        u = np.linspace(0, 40*np.sqrt(t)+5, 400001)
        I = np.trapezoid(k*W(k, t, 2*u), u)
        check(f"W(d) k={k},t={t}", abs(I-0.5*(np.exp(-k*k*t)-math.erfc(k*np.sqrt(t)))) < 1e-6)

# 命題 D:prop:halfline (a)(b)：方程式と Robin 条件
for k in [0.3, 1.7]:
    t, v = 0.3, 0.45
    u = np.linspace(0.0, 2, 21)
    h = 1e-4
    f = lambda tt, uu: pk(k, tt, uu, v)
    dt = (f(t+h, u)-f(t-h, u))/(2*h)
    duu = (f(t, u+h)-2*f(t, u)+f(t, u-h))/h**2
    check(f"heat eq Robin k={k}", np.allclose(dt, duu, atol=1e-4))
    du0 = (f(t, h)-f(t, -h))/(2*h)
    check(f"Robin BC k={k}", abs(du0-k*f(t, 0.0)) < 1e-6)
check("sqrt(2pi/e)<=2", math.sqrt(2*math.pi/math.e) <= 2)
# |m|<=4G
for k in [0.0, 0.5, 5.0, 50.0]:
    t = 0.2; U, V = np.meshgrid(np.linspace(0, 2, 41), np.linspace(0, 2, 41))
    m = np.exp(-t*k*k)*pk(k, t, U, V)
    check(f"|m|<=4G k={k}", np.all(np.abs(m) <= 4*G(t, U-V)+1e-14))

# 命題 D:prop:trace (a)
for lam in [-2.0, -0.4, 0.0, 0.4, 2.0]:
    for t in [0.05, 0.5]:
        k = abs(lam)
        u = np.linspace(0, 30*np.sqrt(t)+3, 300001)
        m1 = np.exp(-t*lam*lam)*(pD(t, u, u) if lam >= 0 else pk(k, t, u, u))
        m2 = np.exp(-t*lam*lam)*(pk(k, t, u, u) if lam >= 0 else pD(t, u, u))
        I = np.trapezoid(m1-m2, u)
        exp = -0.5 if lam == 0 else -0.5*np.sign(lam)*math.erfc(k*np.sqrt(t))
        check(f"trace lam={lam},t={t}", abs(I-exp) < 1e-6)

# 補題 D:lem:etaerfc の置換積分：int_t^inf s^{-1/2} lam e^{-s lam^2} ds = sqrt(pi) sgn erfc
for lam in [-1.3, 0.8]:
    t = 0.2
    w = np.linspace(np.sqrt(t), 12, 400001)       # s = w^2
    I = np.trapezoid(lam*np.exp(-w**2*lam**2)*2, w)   # s^{-1/2} ds = 2 dw
    check(f"etaerfc lam={lam}", abs(I-math.sqrt(math.pi)*np.sign(lam)*math.erfc(abs(lam)*math.sqrt(t))) < 1e-6)

# S^1 で eta(0) = lim sum sgn erfc（A_a = -i d/dθ + a、0<a<1、eta(0)=1-2a）
for a in [0.2, 0.5, 0.83]:
    t = 1e-4
    ks = np.arange(-20000, 20001); lam = ks+a
    S = np.sum(np.sign(lam)*erfc(np.abs(lam)*np.sqrt(t)))
    check(f"S1 eta a={a}", abs(S-(1-2*a)) < 0.05)

# 例 D:ex:cylS1・問 D_cyl：円周の円柱の核・余核の数え上げ
def cyl(a0, a1):
    ker = sum(1 for k in range(-50, 51) if k+a0 < 0 < k+a1)
    cok = sum(1 for k in range(-50, 51) if k+a1 <= 0 <= k+a0)
    return ker-cok
def h(a): return 1 if float(a).is_integer() else 0
for a0, a1 in [(-1.3, 2.4), (0.0, 2.0), (0.5, 3.0), (2.4, -1.3), (2.0, 0.0), (3.0, 0.5), (1.0, 1.0), (0.3, 0.3)]:
    rhs = math.floor(a1)-math.floor(a0)-h(a1)
    check(f"cyl a0={a0},a1={a1}", cyl(a0, a1) == rhs)

# 例 D:ex:disk：葉巻形円板 + 直線束
for b in [-2.5, -2.0, -0.3, 0.0, 0.4, 1.0, 1.7, 3.0]:
    ker = sum(1 for k in range(0, 60) if k+b < 0)
    cok = sum(1 for m in range(0, 60) if b-m-1 >= 0)
    xi = 0.5-(b-math.floor(b))
    rhs = (0.5-b)-xi
    check(f"disk b={b}", ker-cok == -math.floor(b) and abs(rhs+math.floor(b)) < 1e-12)

print("ALL OK" if ok else "SOME NG")
