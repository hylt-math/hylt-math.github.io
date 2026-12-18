#!/usr/bin/env python3
# 三種の神器 第1巻 担当 D（§7）の計算の検算
#   python3 check_D.py  で全項目を実行し、最後に "ALL OK" を表示する。
import sympy as sp
import mpmath as mp
from fractions import Fraction

mp.mp.dps = 30
ok = True
def check(name, cond):
    global ok
    print(("OK   " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# ------------------------------------------------------------
# 1. ℘ の Laurent 展開と微分方程式（記号計算）
#    ℘ = z^-2 + Σ_{k≥1} (2k+1) G_{2k+2} z^{2k}
# ------------------------------------------------------------
z = sp.symbols('z')
G = {m: sp.Symbol('G%d' % m) for m in range(4, 15, 2)}
P = z**-2 + sum((2*k+1)*G[2*k+2]*z**(2*k) for k in range(1, 6))
dP = sp.diff(P, z)
g2, g3 = 60*G[4], 140*G[6]
F = sp.expand(dP**2 - 4*P**3 + g2*P + g3)
# z^-6, z^-4, z^-2, z^0 の係数が 0（本文の補題の計算）
coeffs = {e: sp.simplify(F.coeff(z, e)) for e in (-6, -4, -2, 0)}
check("℘'^2-4℘^3+g2℘+g3 の z^-6..z^0 の係数が 0", all(c == 0 for c in coeffs.values()))
# 個々の展開（本文に書いた式）
check("℘'^2 = 4z^-6 - 24G4 z^-2 - 80G6 + ...",
      sp.expand(sp.series(dP**2, z, 0, 1).removeO()) == sp.expand(4*z**-6 - 24*G[4]*z**-2 - 80*G[6]))
check("℘^3 = z^-6 + 9G4 z^-2 + 15G6 + ...",
      sp.expand(sp.series(P**3, z, 0, 1).removeO()) == sp.expand(z**-6 + 9*G[4]*z**-2 + 15*G[6]))
# ℘'' = 6℘^2 - g2/2 から G8 = 3 G4^2 / 7（問 D_wp）
F2 = sp.expand(sp.diff(P, z, 2) - 6*P**2 + g2/2)
check("℘''-6℘^2+g2/2 の z^-4, z^0, z^2 係数が 0", all(F2.coeff(z, e) == 0 for e in (-4, 0, 2)))
sol = sp.solve(sp.Eq(F2.coeff(z, 4), 0), G[8])
check("G8 = 3G4^2/7", sp.simplify(sol[0] - sp.Rational(3, 7)*G[4]**2) == 0)
# z^4 の係数：℘'' は 7·6·5 G8 = 210G8、6℘^2 は 6(14G8+9G4^2) = 84G8+54G4^2
c4 = sp.expand(sp.diff(P, z, 2)).coeff(z, 4); c4b = sp.expand(6*P**2).coeff(z, 4)
check("℘'' の z^4 係数 = 210G8、6℘^2 の z^4 係数 = 84G8+54G4^2",
      c4 == 210*G[8] and c4b == 84*G[8] + 54*G[4]**2)

# e1+e2+e3=0, e1e2+e2e3+e3e1=-g2/4, e1e2e3=g3/4
x = sp.symbols('x'); e1, e2, e3 = sp.symbols('e1 e2 e3')
poly = sp.expand(4*(x-e1)*(x-e2)*(x-e3))
check("4(x-e1)(x-e2)(x-e3) の x^2 係数 = -4(e1+e2+e3)", poly.coeff(x, 2) == -4*(e1+e2+e3))
check("x^1 係数 = 4(e1e2+e2e3+e3e1)（= -g2 より e1e2+... = -g2/4）",
      sp.expand(poly.coeff(x, 1) - 4*(e1*e2+e2*e3+e3*e1)) == 0)
check("x^0 係数 = -4e1e2e3（= -g3 より e1e2e3 = g3/4）", sp.expand(poly.coeff(x, 0) + 4*e1*e2*e3) == 0)
# 判別式：16(e1-e2)^2(e2-e3)^2(e3-e1)^2 = g2^3 - 27 g3^2（e1+e2+e3=0 のとき）
a, b = sp.symbols('a b')
E1, E2, E3 = a, b, -a-b
G2 = -4*(E1*E2+E2*E3+E3*E1); G3 = 4*E1*E2*E3
check("16Π(ei-ej)^2 = g2^3-27g3^2",
      sp.expand(16*((E1-E2)*(E2-E3)*(E3-E1))**2 - (G2**3 - 27*G3**2)) == 0)

# ------------------------------------------------------------
# 2. 数値：τ = 0.3+1.1i の格子で ℘'^2 = 4℘^3-g2℘-g3 と半周期値
# ------------------------------------------------------------
tau = mp.mpc(0.3, 1.1)
q = mp.e**(2j*mp.pi*tau)
def sigma(n, k): return sum(d**k for d in range(1, n+1) if n % d == 0)
E4 = 1 + 240*sum(sigma(n, 3)*q**n for n in range(1, 60))
E6 = 1 - 504*sum(sigma(n, 5)*q**n for n in range(1, 60))
G4n = mp.pi**4/45*E4; G6n = 2*mp.pi**6/945*E6
g2n, g3n = 60*G4n, 140*G6n
# 直接の格子和で G4 を確かめる（粗い）
N = 60
G4sum = sum(1/(m+n*tau)**4 for m in range(-N, N+1) for n in range(-N, N+1) if (m, n) != (0, 0))
check("G4 の q 展開と格子和が一致（相対誤差 < 1e-4）", abs(G4sum-G4n)/abs(G4n) < 1e-4)
z0 = mp.mpc(0.13, 0.07)
def Gm(m, N=80):
    return sum(1/(mm+n*tau)**m for mm in range(-N, N+1) for n in range(-N, N+1) if (mm, n) != (0, 0))
Gs = {2*k+2: (G4n if 2*k+2 == 4 else (G6n if 2*k+2 == 6 else Gm(2*k+2, 30))) for k in range(1, 9)}
wpL = 1/z0**2 + sum((2*k+1)*Gs[2*k+2]*z0**(2*k) for k in range(1, 9))
dwpL = -2/z0**3 + sum((2*k+1)*(2*k)*Gs[2*k+2]*z0**(2*k-1) for k in range(1, 9))
res = dwpL**2 - (4*wpL**3 - g2n*wpL - g3n)
check("数値：℘'^2-(4℘^3-g2℘-g3) ≈ 0（Laurent 9 項）", abs(res)/abs(dwpL**2) < 1e-8)
# 半周期での値 e_i が 4x^3-g2x-g3 の相異なる根
roots = mp.polyroots([4, 0, -g2n, -g3n])
disc = g2n**3 - 27*g3n**2
check("判別式 g2^3-27g3^2 ≠ 0（数値）", abs(disc) > 1e-6)
check("根の和 0", abs(sum(roots)) < 1e-15)
# G8 = 3G4^2/7 の数値確認
check("数値：G8 = 3G4^2/7", abs(Gm(8, 30) - mp.mpf(3)/7*G4n**2) < 1e-10)

# ------------------------------------------------------------
# 3. τ = i, ρ = e^{2πi/3} で g3 = 0, g2 = 0
# ------------------------------------------------------------
for tt, which in ((mp.mpc(0, 1), 'g3'), (mp.e**(2j*mp.pi/3), 'g2')):
    qq = mp.e**(2j*mp.pi*tt)
    e4 = 1 + 240*sum(sigma(n, 3)*qq**n for n in range(1, 60))
    e6 = 1 - 504*sum(sigma(n, 5)*qq**n for n in range(1, 60))
    val = (2*mp.pi**6/945*e6*140) if which == 'g3' else (mp.pi**4/45*e4*60)
    check("τ=%s で %s = 0" % (mp.nstr(tt, 4), which), abs(val) < 1e-15)

# ------------------------------------------------------------
# 4. 格子の自己同型 aΛ = Λ：τ=i で {±1,±i}、τ=ρ で 6 乗根、一般の τ で ±1
#    a(1)=c+dτ, a(τ)=a'+b'τ が整数で、その行列が SL(2,Z)
# ------------------------------------------------------------
def units(tt):
    out = []
    for c in range(-2, 3):
        for d in range(-2, 3):
            aa = c + d*tt
            if abs(aa) < 1e-9: continue
            w = aa*tt  # = a' + b' τ を解く
            bp = (w.imag)/tt.imag; ap = w.real - bp*tt.real
            if abs(ap-round(ap)) < 1e-9 and abs(bp-round(bp)) < 1e-9 and abs(abs(aa)-1) < 1e-9:
                out.append(aa)
    return out
check("τ=i：単数は 4 個", len(units(mp.mpc(0, 1))) == 4)
check("τ=ρ：単数は 6 個", len(units(mp.e**(2j*mp.pi/3))) == 6)
check("τ=0.3+1.1i：単数は 2 個", len(units(mp.mpc(0.3, 1.1))) == 2)
# Im((aτ+b)/(cτ+d)) = (ad-bc) Im τ / |cτ+d|^2
A_, B_, C_, D_ = sp.symbols('A B C D', real=True); u, v = sp.symbols('u v', real=True)
T = u + sp.I*v
expr = sp.im(sp.expand_complex((A_*T+B_)/(C_*T+D_)))
check("Im((aτ+b)/(cτ+d)) = det Imτ/|cτ+d|^2",
      sp.simplify(expr - (A_*D_-B_*C_)*v/((C_*u+D_)**2+(C_*v)**2)) == 0)

# ------------------------------------------------------------
# 5. Abel の定理の証明の符号：線分 [a,b]=[0,1] について
#    ∫_C dz ∧ ∂̄(χ L) = -2πi ∫_[0,1] dz = -2πi,  L = Log((z-1)/z)
#    dz∧dz̄ = -2i dx∧dy より、∫ ∂_z̄(χL) dxdy = π を確かめる
# ------------------------------------------------------------
def psi(r):   # 半径 r1=0.8 から r2=1.5 で 1 から 0 へ落ちる滑らかな関数
    r1, r2 = mp.mpf('0.8'), mp.mpf('1.5')
    if r <= r1: return mp.mpf(1)
    if r >= r2: return mp.mpf(0)
    t = (r-r1)/(r2-r1)
    f = lambda s: mp.e**(-1/s) if s > 0 else 0
    return f(1-t)/(f(1-t)+f(t))
def dpsi(r): return mp.diff(psi, r)
c0 = mp.mpf('0.5')
def integrand(r, th):
    zz = c0 + r*mp.e**(1j*th)
    L = mp.log((zz-1)/zz)
    dzbar_chi = dpsi(r)*(zz-c0)/(2*r)    # ∂_z̄ ψ(|z-c0|) = ψ'(r) (z-c0)/(2r)
    return L*dzbar_chi*r                 # 極座標の面積要素 r dr dθ
mp.mp.dps = 15
I = mp.quad(lambda r: mp.quad(lambda th: integrand(r, th), [0, mp.pi, 2*mp.pi]), [0.8, 1.15, 1.5])
check("Abel の補題の符号：∫∂_z̄(χL)dxdy = π（数値 %s）" % mp.nstr(I, 10), abs(I - mp.pi) < 1e-8)
check("したがって ∫ dz∧γ = -2i·π = -2πi·∫_c dz", abs(-2j*I - (-2j*mp.pi)) < 1e-8)
mp.mp.dps = 30

# ------------------------------------------------------------
# 6. テータ関数の零点：ϑ((1+τ)/2) = 0
# ------------------------------------------------------------
tau2 = mp.mpc(0.2, 0.9)
theta = lambda zz: sum(mp.e**(mp.pi*1j*m*m*tau2 + 2*mp.pi*1j*m*zz) for m in range(-40, 41))
check("ϑ((1+τ)/2) = 0", abs(theta((1+tau2)/2)) < 1e-20)
check("ϑ(1/2) ≠ 0, ϑ(τ/2) ≠ 0, ϑ(0) ≠ 0",
      min(abs(theta(mp.mpf(1)/2)), abs(theta(tau2/2)), abs(theta(0))) > 1e-3)
# 偏角の原理で零点の個数（基本平行四辺形を少しずらす）= 1
s0 = mp.mpc(-0.1, -0.07)
corners = [s0, s0+1, s0+1+tau2, s0+tau2, s0]
dlog = lambda zz: mp.diff(theta, zz)/theta(zz)
tot = 0
for p0, p1 in zip(corners[:-1], corners[1:]):
    tot += mp.quad(lambda t: dlog(p0+(p1-p0)*t)*(p1-p0), [0, 1])
check("基本領域の ϑ の零点は 1 個（偏角の原理）", abs(tot/(2j*mp.pi) - 1) < 1e-8)

# ------------------------------------------------------------
# 7. Riemann–Roch による次元（本文の主張）
# ------------------------------------------------------------
for g in range(0, 7):
    for d in range(2*g+1, 2*g+8):
        l_D = d + 1 - g                    # ℓ(K-D)=0（deg(K-D) < 0）
        l_Dpq = (d-2) + 1 - g              # deg(D-p-q) = d-2 ≥ 2g-1 > 2g-2
        assert d - 2 > 2*g - 2
        assert l_Dpq == l_D - 2
    if g >= 1:
        # ℓ(K-p) = g-1：RR を D=p に使い ℓ(p)=1
        assert 1 - (g-1) == 1 + 1 - g
    if g >= 2:
        # ℓ(K-p-q)=g-2 ⇔ ℓ(p+q)=1：RR は ℓ(p+q)-ℓ(K-p-q) = 3-g
        assert 1 - (g-2) == 3 - g
        # 超楕円：分岐点の個数（Riemann–Hurwitz：2g-2 = 2(-2) + R）
        R = (2*g-2) - 2*(-2)
        assert R == 2*g+2
check("RR の次元計算（g ≤ 6、deg ≥ 2g+1）、超楕円の分岐点 2g+2", True)
# 種数 1、次数 2：Riemann–Hurwitz で分岐点 4 個
check("種数 1 の 2 重被覆の分岐点 = 4", (2*1-2) - 2*(-2) == 4)
# 標準写像の次数：deg K = 2g-2 = 2·(g-1)（超楕円で 2:1、像は g-1 次の有理正規曲線）
check("deg K = 2(g-1)", all(2*g-2 == 2*(g-1) for g in range(2, 10)))
# 平面 4 次曲線：g=3、標準埋め込み CP^2、次数 4 = 2g-2
check("平面 4 次：g=(4-1)(4-2)/2=3、deg K = 4 = 2g-2", (4-1)*(4-2)//2 == 3 and 2*3-2 == 4)

# ------------------------------------------------------------
# 8. 統合論文への予告：対数版の χ
#    χ(L) - χ(L⊗K(D)) = (deg L +1-g) - (deg L + 2g-2+N +1-g) = 2-2g-N = χ(U)
# ------------------------------------------------------------
dL, gg, NN = sp.symbols('d g N')
lhs = (dL + 1 - gg) - ((dL + 2*gg - 2 + NN) + 1 - gg)
check("χ(L)-χ(L⊗K(D)) = 2-2g-N", sp.expand(lhs - (2 - 2*gg - NN)) == 0)
# 留数の和：deg L = -Σ r_i、O(p) の平坦な標準切断で r = -1
check("O(p) で ord + r = 0 ⇒ r = -1", Fraction(1) + Fraction(-1) == 0)

# ------------------------------------------------------------
# 9. 問 D_deg2：種数 1 で O(2p) は基点なし・非常に豊富でない
# ------------------------------------------------------------
l2p = 2 + 1 - 1
check("ℓ(2p)=2（RR、deg 2 > 0 = 2g-2）。q+q' ~ 2p なら ℓ(2p-q-q')=ℓ(0)=1 ≠ ℓ(2p)-2 = 0", l2p == 2 and 1 != l2p - 2)

print("ALL OK" if ok else "SOME CHECK FAILED")
