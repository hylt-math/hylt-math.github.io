# 査読 R-D の独立検算（python3 rv_D.py）
import re, cmath, math
import numpy as np
import sympy as sp
ok_all = True
def check(name, c):
    global ok_all
    print(('OK   ' if c else 'FAIL ') + name); ok_all &= bool(c)

# 1. 補題 D:lem:segment(c) を一般の線分・一般の正則 1 形式で数値確認
#    ∫ ω∧γ_S = -2i ∫ f(z) L(z) ∂_zbar χ dxdy  （ω=f dz、dz∧dz̄=-2i dx∧dy）
a, b = 0.1+0.2j, 0.6-0.1j
f = lambda z: 1+z+0.5*z**2
def dist_seg(z):
    t = np.clip(((z-a)*np.conj(b-a)).real/abs(b-a)**2, 0, 1)
    return np.abs(z-(a+t*(b-a)))
def psi(r):   # 滑らかな切り落とし：r<0.15 で 1、r>0.45 で 0
    s = np.clip((r-0.15)/0.3, 0, 1)
    e = lambda x: np.where(x > 0, np.exp(-1/np.where(x > 0, x, 1)), 0.0)
    return e(1-s)/(e(1-s)+e(s))
n = 1601; xs = np.linspace(-0.6, 1.3, n); h = xs[1]-xs[0]
X, Y = np.meshgrid(xs, np.linspace(-0.7, 0.8, int(1.5/h)+1)); Z = X+1j*Y
chi = psi(dist_seg(Z))
cx = np.gradient(chi, h, axis=1); cy = np.gradient(chi, h, axis=0)
dzb = 0.5*(cx+1j*cy)
L = np.log((Z-b)/(Z-a))   # 主値。γ の台（χ が 1 でない所）は S から離れている
lhs = -2j*np.sum(f(Z)*L*dzb)*h*h
F = lambda z: z+z**2/2+z**3/6
rhs = -2j*math.pi*(F(b)-F(a))
check(f'線分の補題 ∫ω∧γ_S={lhs:.5f}、-2πi∫_Sω={rhs:.5f}', abs(lhs-rhs) < 2e-3)

# 2. 補題 D:lem:level の符号：C/(Z+Zτ)、α1 は 1 方向の周期 1・τ 方向の周期 0
u_, v_ = sp.symbols('u v', positive=True)
tau = u_+sp.I*v_
# α1 = dx - (u/v)dy、dz∧α1 = (dx+i dy)∧(dx-(u/v)dy) = (-(u/v) - i) dx∧dy、面積 v
rho = sp.expand((-(u_/v_)-sp.I)*v_)
check('ρ[α1](dz) = -τ（したがって -ρ[α1] = τ ∈ Λ）', sp.simplify(rho+tau) == 0)
# α = dx (τ=i)：等位集合は縦の円周、境界の向きで上向き、P_ε(dz)=i = -ρ[dx](dz)
rho_dx = sp.expand(-sp.I*1)   # dz∧dx = -i dx∧dy、面積 1
check('τ=i, α=dx：P_ε = i = -ρ[α]', sp.simplify(sp.I+rho_dx) == 0)

# 3. 判別式と Laurent 係数
G4, G6, G8, z = sp.symbols('G4 G6 G8 z')
wp = z**-2+3*G4*z**2+5*G6*z**4+7*G8*z**6
g2, g3 = 60*G4, 140*G6
Fz = sp.expand(sp.diff(wp, z)**2-4*wp**3+g2*wp+g3)
low = [Fz.coeff(z, k) for k in (-6, -4, -2, 0)]
check('℘\'^2-4℘^3+g2℘+g3 の z^-6..z^0 の係数が 0', all(sp.simplify(c) == 0 for c in low))
e1, e2 = sp.symbols('e1 e2'); e3 = -e1-e2
G2 = -4*(e1*e2+e2*e3+e3*e1); G3 = 4*e1*e2*e3
check('g2^3-27g3^2 = 16Π(ei-ej)^2', sp.expand(G2**3-27*G3**2-16*((e1-e2)*(e2-e3)*(e3-e1))**2) == 0)
c4 = sp.expand(sp.diff(wp, z, 2)-6*wp**2+g2/2).coeff(z, 4)
check('G8 = 3G4^2/7', sp.simplify(sp.solve(c4, G8)[0]-sp.Rational(3, 7)*G4**2) == 0)

# 4. 問 D_aut の被覆半径
check('正方格子の被覆半径 √2/2 < 1', math.isclose(math.hypot(.5, .5), math.sqrt(2)/2) and math.sqrt(2)/2 < 1)
zeta = cmath.exp(1j*math.pi/3)
cen = (0+1+zeta)/3
check('6 角格子の被覆半径 1/√3 < 1', math.isclose(abs(cen), 1/math.sqrt(3)) and 1/math.sqrt(3) < 1)
check('ρ = ζ^2 = ζ-1', abs(zeta**2-(zeta-1)) < 1e-12)

# 5. 問 D_genus2(c)：無限遠での x^k dx/y の位数（t=1/x、y ~ t^-3）
t = sp.symbols('t')
for k in (0, 1, 2):
    order = -k-2+3
    check(f'x^{k} dx/y の t での位数 {order}（k=0,1 で正則、k=2 で極）', (order >= 0) == (k <= 1))

# 6. テータの関数等式（D:rem:theta）
tt = 0.2+0.9j
th = lambda w: sum(cmath.exp(1j*math.pi*m*m*tt+2j*math.pi*m*w) for m in range(-30, 31))
w0 = 0.31-0.17j
check('ϑ(z+τ)=e^{-πiτ-2πiz}ϑ(z)', abs(th(w0+tt)-cmath.exp(-1j*math.pi*tt-2j*math.pi*w0)*th(w0)) < 1e-9)
check('ϑ((1+τ)/2)=0', abs(th((1+tt)/2)) < 1e-10)

# 7. 統合論文の通し番号（定理 9、補題 12・13、定理 22・25・92、予想 94）
d = '/home/claude/hylt-math.github.io/_archive/2026-11-22/paper_cond_ja/'
want = {'thm:main1': 9, 'lem:iso': 12, 'lem:res': 13, 'thm:E': 22, 'thm:K1': 25, 'thm:K': 92, 'conj:index': 94}
nn = 0; got = {}; sec = 0; ss = 0; where = {}
for fn in ['sec01', 'sec02', 'sec03', 'sec04', 'sec05', 'sec06', 'sec07', 'sec08', 'sec09', 'sec10', 'sec12']:
    s = re.sub(r'(?<!\\)%.*', '', open(d+fn+'.tex').read())
    for m in re.finditer(r'\\section\{|\\subsection\{|\\begin\{(defn|thm|prop|lem|cor|ex|rem|obs|conj)\}', s):
        if m.group(0).startswith('\\section'): sec += 1; ss = 0; continue
        if m.group(0).startswith('\\subsection'): ss += 1; continue
        nn += 1
        lab = re.search(r'\\label\{([^}]*)\}', s[m.end():m.end()+300])
        if lab: got[lab.group(1)] = nn; where[lab.group(1)] = (sec, ss)
check('統合論文の番号 ' + str({k: got.get(k) for k in want}), all(got.get(k) == v for k, v in want.items()))
check('予想 94 は §10.4', where['conj:index'] == (10, 4))
print('ALL OK' if ok_all else 'SOME FAILED')
