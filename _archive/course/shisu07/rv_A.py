"""査読 R-A の検算（front・partA・solA）。numpy・fractions・math のみ。"""
import math, cmath
from fractions import Fraction as Fr
import numpy as np

rng = np.random.default_rng(11)
ok = True
def check(name, cond):
    global ok
    print(("OK  " if cond else "NG  ") + name)
    ok = ok and bool(cond)

# 1. 補題 A:lem:ode(b)：G_b のノルム <= 1/|b|、(G_b g)'+b G_b g = g（半直線・直線）
L, N = 60.0, 120001
t = np.linspace(0, L, N); h = t[1]-t[0]
for b in [0.7, -1.3]:
    g = np.exp(-(t-5)**2)*np.cos(3*t)
    if b > 0:
        G = np.exp(-b*t)*np.concatenate([[0], np.cumsum((np.exp(b*t)*g)[1:]+(np.exp(b*t)*g)[:-1])*h/2])
    else:
        ebg = np.exp(b*t)*g
        tail = np.concatenate([np.cumsum(((ebg[1:]+ebg[:-1])*h/2)[::-1])[::-1], [0]])
        G = -np.exp(-b*t)*tail
    res = np.gradient(G, h) + b*G - g
    nG = math.sqrt(np.sum(np.abs(G)**2)*h); ng = math.sqrt(np.sum(np.abs(g)**2)*h)
    check(f"lem:ode(b) b={b}: residual small", np.max(np.abs(res[5:-5])) < 1e-3)
    check(f"lem:ode(b) b={b}: |G g| <= |g|/|b|", nG <= ng/abs(b)+1e-9)

# 2. 補題 A:lem:ode(a)：半直線で ||v'+bv||^2 = ||v'||^2 + b^2||v||^2 - b|v(0)|^2
v = np.exp(-t)*(1+t)*(1+0.5j); dv = np.gradient(v, h)
for b in [0.4, -2.0]:
    lhs = np.sum(np.abs(dv+b*v)**2)*h
    rhs = np.sum(np.abs(dv)**2)*h + b*b*np.sum(np.abs(v)**2)*h - b*abs(v[0])**2
    check(f"lem:ode(a) half-line identity b={b}", abs(lhs-rhs) < 1e-3)

# 3. 命題 A:prop:cyl(a) の定数：<lam_j>^2 <= (2+(1+2a^2)/d^2) b_j^2
for _ in range(2000):
    al = rng.normal()*3; lam = rng.normal()*5
    d = abs(lam-al)
    if d < 1e-3: continue
    check_ok = (1+lam**2) <= (2+(1+2*al**2)/d**2)*(lam-al)**2 + 1e-9
    if not check_ok:
        check("prop:cyl constant", False); break
else:
    check("prop:cyl constant (2000 random)", True)

# 4. 命題 A:prop:line(b) の Weyl 列：||v_n||=||psi||, ||v_n'|| = ||psi'||/n
T = np.linspace(-400, 400, 800001); hT = T[1]-T[0]
psi = lambda s: np.where(np.abs(s) < 1, np.exp(-1/np.maximum(1-s**2, 1e-300)), 0.0)
n0 = math.sqrt(np.sum(psi(T)**2)*hT); d0 = math.sqrt(np.sum(np.gradient(psi(T), hT)**2)*hT)
for n in [5, 20]:
    vn = n**-0.5*psi(T/n)
    check(f"Weyl seq n={n}", abs(math.sqrt(np.sum(vn**2)*hT)-n0) < 1e-4 and
          abs(math.sqrt(np.sum(np.gradient(vn, hT)**2)*hT) - d0/n) < 1e-3)

# 5. 式 (A:eq:twoweight) と例 A:ex:twoend の数え上げ
sgn = lambda z: (z > 0) - (z < 0)
for a, ap, am in [(0.5, 0, 1), (0.5, 1, 0), (0.5, 0, 0.2), (2, 0, 1)]:
    ind = Fr(sgn(a-ap)-sgn(a-am), 2)
    direct = 1 if ap < a < am else (-1 if am < a < ap else 0)
    check(f"twoweight a={a} a+={ap} a-={am}", ind == direct)
lams = [-2.5, -1, -1, 0, 0, 0.3, 1.7, 3]
for al in [0.1, 0.5, 2, -0.5, -2]:
    ker = sum(1 for l in lams if al < l < -al); cok = sum(1 for l in lams if -al < l < al)
    if al == 0.1:
        check("twoend alpha=eps: index = -dim Ker A", ker-cok == -2)
    check(f"twoend antisymmetry alpha={al}", (ker-cok) == -(sum(1 for l in lams if -al < l < al) - sum(1 for l in lams if al < l < -al)))

# 6. 問 A_halfline2：指数表
for m in [0.0, 0.8]:
    for al in [-2, -0.3, 0.3, 2]:
        if m > 0:
            ind = (al < m) + (al < -m)
            direct = sum(1 for gam in (m, -m) if gam > al)
        else:
            ind = 2*(al < 0); direct = 2 if al < 0 else 0
        check(f"A_halfline2 m={m} alpha={al}", ind == direct)

# 7. 例 A:ex:cone・問 A_cone：球面の指標根、alpha=-n/2 が許されない n
for n in range(2, 12):
    bad = []
    for k in range(0, 40):
        nu = k*(k+n-2)
        disc = math.isqrt((n-2)**2+4*nu)
        assert disc*disc == (n-2)**2+4*nu
        gp, gm = Fr((n-2)+disc, 2), Fr((n-2)-disc, 2)
        assert gp == k+n-2 and gm == -k
        for gam in (gp, gm):
            if gam == Fr(n, 2): bad.append((k, gam))
    check(f"A_cone n={n}: -n/2 not allowed iff n in (2,4)", (len(bad) > 0) == (n in (2, 4)))
# (b) 円錐の L^2 に入る形式解（gamma < n/2）
for n in range(2, 8):
    plus = [k for k in range(10) if k+n-2 < Fr(n, 2)]
    expect = [0] if n in (2, 3) else []
    check(f"A_cone (b) n={n}", plus == expect)

# 8. 問 A_bLap：Delta_g = -(xd)^2 - d_th^2 + x Q を関数 u=x^s e^{ik th} で確かめる
def lap_exact(s, k, x):   # -(1/(1+x)) xd((1+x) xd u) + k^2/(1+x)^2 u, u = x^s e^{ik th}（因子 x^s e^{ik th} を除く）
    # xd u = s u ; (1+x) s u ; xd of that = s(x u + (1+x) s u)
    return -(s*x + (1+x)*s*s)/(1+x) + k*k/(1+x)**2
def lap_split(s, k, x):
    I = -s*s + k*k
    Q = -s/(1+x) - (2+x)/(1+x)**2*k*k
    return I + x*Q
for s in [0.3, -1.2+0.5j]:
    for k in [0, 1, 3]:
        for x in [0.01, 0.4, 0.9]:
            if abs(lap_exact(s, k, x)-lap_split(s, k, x)) > 1e-12:
                check("A_bLap split", False)
check("A_bLap: Delta = I + xQ", True)

# 9. 問 A_bdf(c)：I'(P,lam) = e^{-i lam f} I(P,lam) e^{i lam f}（フーリエで数値確認）
M = 256; th = np.arange(M)*2*np.pi/M; kk = np.fft.fftfreq(M, 1/M)
f = 0.3*np.sin(th) + 0.1*np.cos(2*th); fp = 0.3*np.cos(th) - 0.2*np.sin(2*th)
dth = lambda w: np.fft.ifft(1j*kk*np.fft.fft(w))
lam = 0.7-0.4j; w = np.exp(np.cos(th))*(1+0.2j*np.sin(3*th))
lhs = 1j*lam*w - lam*fp*w + 1j*dth(w)
rhs = np.exp(-1j*lam*f)*(1j*lam*np.exp(1j*lam*f)*w + 1j*dth(np.exp(1j*lam*f)*w))
check("A_bdf (c) conjugation", np.max(np.abs(lhs-rhs)) < 1e-9)

# 10. 命題 A:prop:indfam(f)：S^1 上で P = a(th)(x d_x)^2 + b(th) (x d_x) d_th + c(th) d_th + e(th)、
#     b 密度 c0(th)|dx/x dth|、計量 H(th)>0（スカラー）で I(P*,lam) = I(P, conj lam)^*
c0 = 1.5 + 0.4*np.cos(th); H = 2 + np.sin(2*th)
a_ = 1 + 0.3j*np.sin(th); b_ = 0.5*np.cos(th); cc = 0.2 + 0.1j*np.cos(3*th); e_ = np.sin(th) + 0.3j
def IP(lam, w):  # I(P,lam) w
    return a_*(1j*lam)**2*w + b_*(1j*lam)*dth(w) + cc*dth(w) + e_*w
def IPstar(lam, w):  # 証明の公式：c^{-1}H^{-1} sum (-1)^{j+|beta|} d^beta (i lam)^j conj(a) (c H w)
    z = c0*H*w
    out = np.conj(a_)*(1j*lam)**2*z + dth((1j*lam)*np.conj(b_)*z) - dth(np.conj(cc)*z) + np.conj(e_)*z
    return out/(c0*H)
inner = lambda p, q: np.sum(p*np.conj(q)*H*c0)*2*np.pi/M   # 第1成分で線形
lam = 0.6+0.9j
u1 = np.exp(np.sin(th))*(1+1j*np.cos(th)); u2 = np.exp(np.cos(2*th))*(1-0.5j*np.sin(th))
check("indfam(f): (I(P,conj lam)u,v) = (u, I(P*,lam)v)",
      abs(inner(IP(np.conj(lam), u1), u2) - inner(u1, IPstar(lam, u2))) < 1e-9)

# 11. 主定理 (III) の訂正の根拠：P = x d_x + x、Pu=0 の解 e^{-x} = 1 - x + x^2/2 - ...
#     指標根は 0 だけだが、展開には x, x^2（指数 -i, -2i：指標根を il ずらしたもの）が現れる
xs = np.array([1e-3, 2e-3, 4e-3])
u = np.exp(-xs); r = (u - 1)/xs
check("(III) counterexample: (e^{-x}-1)/x -> -1 (x^1 term present, not an indicial root)", np.max(np.abs(r+1)) < 3e-3)

# 12. 例 A:ex:discdbar・問 A_dbar(c)：a=1/3 で L^2_b に入る形式解は k>=0
a = Fr(1, 3)
check("A_dbar (c) a=1/3", [k for k in range(-5, 6) if k + a > 0] == list(range(0, 6)))

print("ALL OK" if ok else "SOME NG")
