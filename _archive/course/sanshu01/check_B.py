# 三種の神器 第1巻 担当 B（§3〜§4・解答）の計算の検算
import sympy as sp
from fractions import Fraction

z, w = sp.symbols('z w')
ok = True
def check(name, cond):
    global ok
    print(('OK   ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

def ord_at(expr, var, pt):
    """var=pt での位数（有理関数）"""
    e = sp.factor(expr.subs(var, var + pt)) if pt != 0 else sp.factor(expr)
    num, den = sp.fraction(sp.together(e))
    return sp.Poly(num, var).monoms()[-1][0] - sp.Poly(den, var).monoms()[-1][0]

def at_inf_fn(f):   # f(z) を w=1/z で
    return sp.simplify(f.subs(z, 1/w))
def at_inf_form(h): # h(z)dz = h(1/w)(-1/w^2)dw の係数
    return sp.simplify(h.subs(z, 1/w) * (-1/w**2))

# --- 問 B_cp1 (a)
f = (z**2 - 1)/z**3
div = {1: ord_at(f, z, 1), -1: ord_at(f, z, -1), 0: ord_at(f, z, 0), 'inf': ord_at(at_inf_fn(f), w, 0)}
check('B_cp1(a) (f)=1+(-1)+inf-3*0', div == {1: 1, -1: 1, 0: -3, 'inf': 1})
check('B_cp1(a) deg(f)=0', sum(div.values()) == 0)
# --- 問 B_cp1 (b)
h = 1/(z*(z**2 - 1))
res = {p: sp.residue(h, z, p) for p in [0, 1, -1]}
hinf = at_inf_form(h)
res['inf'] = sp.residue(hinf, w, 0)
check('B_cp1(b) residues -1,1/2,1/2,0', res == {0: -1, 1: sp.Rational(1, 2), -1: sp.Rational(1, 2), 'inf': 0})
check('B_cp1(b) sum of residues 0', sum(res.values()) == 0)
check('B_cp1(b) omega at inf = -w/(1-w^2) dw', sp.simplify(hinf + w/(1 - w**2)) == 0)
dv = [ord_at(h, z, 0), ord_at(h, z, 1), ord_at(h, z, -1), ord_at(hinf, w, 0)]
check('B_cp1(b) (omega) = -0-1-(-1)+inf, deg -2', dv == [-1, -1, -1, 1] and sum(dv) == -2)
# --- 問 B_cp1 (c)
a, b = sp.symbols('a b')
F = a/z + b/(z - 1)
ser = sp.series(at_inf_fn(F), w, 0, 3).removeO()
check('B_cp1(c) a/z+b/(z-1) = (a+b)w + b w^2 + ...', sp.expand(ser - ((a + b)*w + b*w**2)) == 0)

# --- 例 B:ex:rescp1
check('ex rescp1 (1) dz/z: Res_0=1, Res_inf=-1', sp.residue(1/z, z, 0) == 1 and sp.residue(at_inf_form(1/z), w, 0) == -1)
g2 = 1/(z**2 + 1)
r2 = [sp.residue(g2, z, sp.I), sp.residue(g2, z, -sp.I), sp.residue(at_inf_form(g2), w, 0)]
check('ex rescp1 (2) 1/(2i), -1/(2i), 0', [sp.simplify(x) for x in r2] == [sp.simplify(1/(2*sp.I)), sp.simplify(-1/(2*sp.I)), 0])
check('ex rescp1 (2) omega at inf = -dw/(1+w^2)', sp.simplify(at_inf_form(g2) + 1/(1 + w**2)) == 0)
# 例 B:ex:div (1)(2)：多項式の ∞ での位数、dz の因子
P = (z - 2)**2*(z + 3)
check('ex div (1) ord_inf P = -deg P', ord_at(at_inf_fn(P), w, 0) == -3)
check('ex div (2) (dz) = -2 inf', ord_at(at_inf_form(sp.Integer(1)), w, 0) == -2)

# --- 問 B_sky (a)：1/z は O(C)+w^2O(w) の和で書けない（z^{-1} の係数）
check('B_sky(a) cocycle 1/z = w', sp.simplify((1/z).subs(z, 1/w) - w) == 0)
# --- 問 B_sky (b)：chi(O(k inf)) = k+1、h^1 = max(0,-k-1)
for k in range(-6, 7):
    l = k + 1 if k >= 0 else 0
    h1 = l - (k + 1)
    if h1 != max(0, -k - 1):
        check('B_sky(b) k=%d' % k, False)
check('B_sky(b) h^1(O(k inf)) = max(0,-k-1) for -6<=k<=6', True)
# (c) 貼り合わせ関数 g01 = f0/f1 = w^2 = z^{-2}
f0, f1 = sp.Integer(1), w**(-2)   # D=-2inf の局所定義関数
check('B_sky(c) g01 = f0/f1 = w^2 = z^-2', sp.simplify((f0/f1).subs(w, 1/z) - z**(-2)) == 0)

# --- 補題 B:lem:discnorm：∫_{D(t)} z^k conj(z)^j dA
r, th, t = sp.symbols('r theta t', positive=True)
for k in range(4):
    for j in range(4):
        I = sp.integrate(sp.integrate(r**(k + j)*sp.exp(sp.I*(k - j)*th)*r, (th, 0, 2*sp.pi)), (r, 0, t))
        expect = sp.pi*t**(2*k + 2)/(k + 1) if k == j else 0
        if sp.simplify(I - expect) != 0:
            check('discnorm k=%d j=%d' % (k, j), False)
check('lem discnorm: int_{D(t)} z^k zbar^j dA = delta pi t^{2k+2}/(k+1)', True)
# 問 B_L2 (b)：比 (t/R)^{2k+2}、最良の比 (t/R)^{m+1}
R = sp.symbols('R', positive=True)
check('B_L2(b) ||phi_k||^2_{D(t)} = (t/R)^{2k+2}',
      all(sp.simplify((k + 1)/sp.pi/R**(2*k + 2)*sp.pi*t**(2*k + 2)/(k + 1) - (t/R)**(2*k + 2)) == 0 for k in range(5)))

# --- 補題 B:lem:dbar：∫_{|v|<2R} dA/|v| = 4πR と L^2 評価の数値例（放射対称な g）
check('lem dbar: int_{|v|<2R} dA/|v| = 4 pi R', sp.simplify(sp.integrate(sp.integrate(1, (r, 0, 2*R)), (th, 0, 2*sp.pi)) - 4*sp.pi*R) == 0)
# g(ρ) = (1-ρ^2)^2 （R=1）。Cauchy 変換は u(z) = (2/z)∫_0^{|z|} g(ρ)ρ dρ
rho = sp.symbols('rho', positive=True)
gr = (1 - rho**2)**2
Gint = sp.integrate(gr*rho, (rho, 0, r))
u_abs2 = (2*Gint/r)**2
L2u = sp.integrate(u_abs2*2*sp.pi*r, (r, 0, 1))
L2g = sp.integrate(gr**2*2*sp.pi*rho, (rho, 0, 1))
check('lem dbar numeric: ||u||^2=%s <= 16||g||^2=%s' % (sp.nsimplify(L2u), sp.nsimplify(16*L2g)), L2u <= 16*L2g)
# ∂_{zbar} u = g の確認：u = zbar * H(|z|^2)、H(s) = 2 G(√s)/s
zb, s = sp.symbols('zbar s')
H = sp.simplify(2*Gint.subs(r, sp.sqrt(s))/s)
uz = zb*H.subs(s, z*zb)
check('lem dbar: radial solution satisfies d/dzbar u = g', sp.simplify(sp.diff(uz, zb) - gr.subs(rho, sp.sqrt(z*zb))) == 0)
# 拡張の補題の定数
n_, M_, C0 = sp.symbols('n M C_0', positive=True)
check('lem key: 4n * n * 144 n M^2 C0^2 = (24 n^{3/2} M C0)^2',
      sp.simplify(4*n_*n_*144*n_*M_**2*C0**2 - (24*n_**sp.Rational(3, 2)*M_*C0)**2) == 0)

# --- 問 B_MLcp1：1/(z-q) の ∞ での展開、Res_∞(π_∞ dz) = -b_1
q = sp.symbols('q')
check('B_MLcp1(c) 1/(z-q) = w + q w^2 + ...', sp.expand(sp.series(w/(1 - q*w), w, 0, 3).removeO() - (w + q*w**2)) == 0)
check('B_MLcp1(c) 1/(z-q)^2 = O(w^2)', sp.series((w/(1 - q*w))**2, w, 0, 2).removeO() == 0)
bs = sp.symbols('b1 b0 bm1')
pinf = bs[0]*w + bs[1] + bs[2]/w
check('B_MLcp1(b) Res_inf(pi_inf dz) = -b_1', sp.residue(pinf*(-1/w**2), w, 0) == -bs[0])
# 具体例：π = {1/(z-1) at 1, 2/(z+1) at -1, π_∞ = 3w + 5 + z}；R(π)=1+2-3=0 なら実現される
fr = 1/(z - 1) + 2/(z + 1) + 5 + z
ser = sp.series(at_inf_fn(fr), w, 0, 2).removeO()
check('B_MLcp1(c) example: D-principal part at inf = 1/w + 5 + 3w', sp.expand(ser - (1/w + 5 + 3*w)) == 0)

# --- 問 B_torus (b)：ℓ(3p) ≤ ℓ(p)+2 = 3、(c) 次数 0 の有効因子は 0（論理のみ）
check('B_torus(b) upper bound 1+2 = 3', Fraction(1) + 2 == 3)

print('ALL OK' if ok else 'SOME FAILED')
