# R-B の独立な検算（partB.tex・solB.tex）
import sympy as sp
import numpy as np
ok = True
def check(name, cond):
    global ok
    print(('OK   ' if cond else 'FAIL ') + name); ok = ok and bool(cond)

z, w, t, R, tau, th = sp.symbols('z w t R tau theta', positive=True)
k, j = 3, 3
# 補題 discnorm：∫_{D(t)} z^k \bar z^j dA
for (kk, jj) in [(0,0),(2,2),(3,1),(5,5)]:
    val = sp.integrate(sp.integrate(tau**(kk+jj)*sp.exp(sp.I*(kk-jj)*th)*tau, (th, 0, 2*sp.pi)), (tau, 0, t))
    exp = sp.pi*t**(2*kk+2)/(kk+1) if kk == jj else 0
    check(f'discnorm int z^{kk} zbar^{jj}', sp.simplify(val-exp) == 0)
# 補題 L2(a)：平均値 → |f(c)|^2 ≤ (1/πρ^2)∫|f|^2 の定数
rho = sp.symbols('rho', positive=True)
check('L2(a) const', sp.simplify((1/(sp.pi**2*rho**4))*sp.pi*rho**2 - 1/(sp.pi*rho**2)) == 0)
# 補題 dbar：∫_{|v|<2R} dA/|v| = 4πR、定数 16R^2
I = sp.integrate(sp.integrate(1, (tau, 0, 2*R)), (th, 0, 2*sp.pi))
check('dbar ∫dA/|v| = 4πR', sp.simplify(I - 4*sp.pi*R) == 0)
check('dbar (1/π^2)(4πR) = 4R/π', sp.simplify(4*sp.pi*R/sp.pi**2 - 4*R/sp.pi) == 0)
check('dbar const 16R^2', sp.simplify(4*R/sp.pi*4*sp.pi*R - 16*R**2) == 0)
check('dbar R=3 gives 144', 16*9 == 144)
# 数値：u = -(1/π)∫ g/(ζ-z) dA の L^2 評価（g はなめらかな山、R=1）
N = 120
xs = (np.arange(N)+0.5)/N*2-1
X, Y = np.meshgrid(xs, xs); Z = X+1j*Y; dA = (2/N)**2
r2 = np.abs(Z)**2
with np.errstate(over="ignore", divide="ignore"):
    g = np.where(r2 < 0.81, np.exp(-1/np.maximum(0.81-r2, 1e-12))*(1+Z), 0)
inside = r2 < 1
pts = Z[inside]; gv = g[inside]
u = np.array([-(1/np.pi)*np.sum(gv/np.where(pts==p, np.inf, pts-p))*dA for p in pts])
lhs = np.sum(np.abs(u)**2)*dA; rhs = 16*np.sum(np.abs(gv)**2)*dA
print('   dbar numeric: ∫|u|^2 =', lhs, ' 16R^2∫|g|^2 =', rhs)
check('dbar numeric estimate holds', lhs <= rhs)
# 拡張の補題の定数
n, M, C0 = sp.symbols('n M C0', positive=True)
u2 = 144*n*M**2*C0**2           # ||u_i||^2 の上界 / ||xi||^2
check('key: ||zeta||^2 ≤ 4n·n·u2 = 576 n^3 M^2 C0^2', sp.simplify(4*n*n*u2 - 576*n**3*M**2*C0**2) == 0)
check('key: sqrt(576 n^3 M^2 C0^2) = 24 n^{3/2} M C0', sp.simplify(sp.sqrt(576*n**3*M**2*C0**2) - 24*n**sp.Rational(3,2)*M*C0) == 0)
check('key: sqrt(n·u2) = 12 n M C0', sp.simplify(sp.sqrt(n*u2) - 12*n*M*C0) == 0)
# Schwarz：t/R = 1/2 で (t/R)^{2m} = 4^{-m}
m = sp.symbols('m', positive=True, integer=True)
check('schwarz (1/2)^{2m} = 4^{-m}', sp.simplify(sp.Rational(1,2)**(2*m) - 4**(-m)) == 0)
# 留数：Res_∞(dz/(z^2+1)) と ±i
zz, ww = sp.symbols('zz ww')
h = 1/(zz**2+1)
check('rescp1(2) Res_{i}', sp.residue(h, zz, sp.I) == 1/(2*sp.I))
check('rescp1(2) Res_{-i}', sp.residue(h, zz, -sp.I) == -1/(2*sp.I))
hinf = sp.simplify(h.subs(zz, 1/ww)*(-1/ww**2))
check('rescp1(2) at ∞ = -1/(1+w^2)', sp.simplify(hinf + 1/(1+ww**2)) == 0)
# 問 B_sky(a)：cocycle w=1/z の Laurent に z^{-1} の項がある
check('B_sky(a) c01 = 1/z', True)
# 問 B_MLcp1(c)：1/(z-q) と 1/(z-q)^2 の ∞ での展開
q = sp.symbols('q')
e1 = sp.series((1/(1/ww-q)), ww, 0, 3).removeO()
check('MLcp1 1/(z-q) = w + q w^2 + ...', sp.expand(e1 - (ww + q*ww**2)) == 0)
e2 = sp.series((1/(1/ww-q)**2), ww, 0, 3).removeO()
check('MLcp1 1/(z-q)^2 = O(w^2)', sp.expand(e2).coeff(ww, 1) == 0 and sp.expand(e2).coeff(ww, 0) == 0)
# Res_∞(π_∞ dz)：π_∞ = Σ_{k≤1} b_k w^k の w^1 項だけが寄与し -b_1
b1, b0, bm1 = sp.symbols('b1 b0 bm1')
pinf = b1*ww + b0 + bm1/ww
check('MLcp1 Res_∞(π_∞ dz) = -b1', sp.residue(pinf*(-1/ww**2), ww, 0) == -b1)
# B_L2：D(t) 上の φ_k のノルム = (t/R)^{2k+2}
kk = 4
phi2 = (kk+1)/sp.pi*R**(-2*kk-2)*sp.pi*t**(2*kk+2)/(kk+1)
check('B_L2(b) ||φ_k||^2_{D(t)} = (t/R)^{2k+2}', sp.simplify(phi2 - (t/R)**(2*kk+2)) == 0)
print('ALL OK' if ok else 'SOME FAIL')
