#!/usr/bin/env python3
"""三種の神器 第1巻 担当 C（§5・§6 と解答）の計算の検算。
実行: python3 check_C.py   （すべて OK なら最後に ALL OK）
"""
from fractions import Fraction as Fr
import itertools, random, cmath
import sympy as sp

ok = True
def check(cond, msg):
    global ok
    print(("OK   " if cond else "FAIL ") + msg)
    ok = ok and bool(cond)

# ---------- §5 Riemann--Roch ----------
# 例 C:ex:RRcp1 / C:ex:serrecp1：CP^1 上 h^0, h^1, Serre 双対
h0 = lambda k: max(k+1, 0)
h1 = lambda k: max(-k-1, 0)
check(all(h0(k)-h1(k) == k+1 for k in range(-12, 13)), "CP^1: chi(O(k)) = k+1")
check(all(h1(k) == h0(-2-k) for k in range(-12, 13)), "CP^1: h^1(O(k)) = h^0(O(-2-k))")

# 例 C:ex:serrecp1：<w^m, z^j dz> = Res_∞ = -δ_{m,j+1}
w = sp.symbols('w')
def pair(m, j):
    # z^j dz = w^{-j} * (-w^{-2}) dw ; 留数は w^{-1} の係数
    expr = w**m * w**(-j) * (-w**-2)
    return sp.residue(expr, w, 0)
for k in [-2, -3, -5, -7]:
    M = sp.Matrix(-k-1, -k-1, lambda a, b: pair(a+1, b))   # m=1..-k-1, j=0..-k-2
    check(M == -sp.eye(-k-1), f"CP^1, k={k}: 留数の対の行列 = -I（大きさ {-k-1}）")
check(all(-2-j >= k for k in [-2,-3,-6] for j in range(0, -k-1)) and
      all(not (-2-(-k-1) >= k) for k in [-2,-3,-6]), "CP^1: ord_∞(z^j dz)=-2-j >= k ⟺ j <= -k-2")

# 定理 C:thm:serre 第3段：次元の比較
n, g, dK, dD = sp.symbols('n g degK degD', integer=True)
excess = (n+1-g) + (n+dK-dD+1-g) - (n-dD-1+g)
check(sp.simplify(excess - (n+3-3*g+dK)) == 0, "Serre 第3段：像の次元の和 - 入れ物の次元 = n+3-3g+deg K")

# 系 C:cor:degK：D=0, D=K から deg K = 2g-2
gg, ellK, degK = sp.symbols('gg ellK degK')
sol = sp.solve([sp.Eq(1-ellK, 1-gg), sp.Eq(ellK-1, degK+1-gg)], [ellK, degK])
check(sol[ellK] == gg and sp.expand(sol[degK]-(2*gg-2)) == 0, "h^0(K)=g, deg K = 2g-2")

# 定理 C:thm:RRvb 第3段：chi(E^* ⊗ K) = -chi(E)
r, dE = sp.symbols('r degE')
chiE = dE + r*(1-g)
chiEK = (-dE + r*(2*g-2)) + r*(1-g)
check(sp.expand(chiEK + chiE) == 0, "chi(E^*⊗K) = -chi(E)")

# 例 C:ex:RRvbcp1 / 問 C_vb(a)
good = True
for N in range(0, 8):
    for Mm in range(0, 8):
        hE0 = h0(N) + h0(-Mm); hE1 = h1(N) + h1(-Mm)
        hdual = h0(-N-2) + h0(Mm-2)
        good &= (hE0 - hE1 == (N-Mm) + 2) and (hdual == hE1) and (hE1 == max(Mm-1, 0))
check(good, "問 C_vb(a)：O(N)+O(-M) on CP^1 で RR・Serre・h^1 = max(M-1,0)")

# 例 C:ex:atiyah：chi=0
check(1-1 == 0 + 2*(1-1), "Atiyah の束：chi = 0 = deg + 2(1-g)")

# Clifford：|A+B| >= |A|+|B|-1（総当たり）
random.seed(1)
cl = True
for _ in range(2000):
    A = set(random.sample(range(-15, 15), random.randint(1, 6)))
    B = set(random.sample(range(-15, 15), random.randint(1, 6)))
    cl &= len({a+b for a in A for b in B}) >= len(A)+len(B)-1
check(cl, "補題 Clifford(a)：|A+B| >= |A|+|B|-1（2000 例）")
# 表の中段：ℓ(K-D)=0 のとき d+1-g <= d/2+1 (0<=d<=2g-2)
check(all(Fr(d+1-G) <= Fr(d, 2)+1 for G in range(1, 12) for d in range(0, 2*G-1)), "表：d+1-g <= d/2+1（0<=d<=2g-2）")

# 例 C:ex:genus2：RR の確認
G = 2
for (deg, l, lKD) in [(1, 1, 1), (2, 2, 1), (3, 2, 0)]:
    check(l - lKD == deg + 1 - G, f"種数 2：deg D={deg}, ℓ={l}, ℓ(K-D)={lKD} で RR")

# ---------- §6 ----------
# 命題 C:prop:planegenus(a)
for d in range(1, 15):
    gpl = Fr((d-1)*(d-2), 2)
    check(2*gpl-2 == d*(d-3), f"平面 {d} 次曲線：2g-2 = d(d-3)、g = {gpl}") if d <= 6 else None
check(all(2*Fr((d-1)*(d-2), 2)-2 == d*(d-3) for d in range(1, 40)), "平面曲線 d=1..39 で 2g-2=d(d-3)")
# 注意 C:rem:polar：sum(e-1) = d(d-1)
check(all(2*Fr((d-1)*(d-2), 2)-2 + 2*d == d*(d-1) for d in range(1, 40)), "射影の分岐総数 = d(d-1)")
# Fermat：RH  2g-2 = -2d + d(d-1)
check(all(-2*d + d*(d-1) == 2*Fr((d-1)*(d-2), 2)-2 for d in range(1, 40)), "Fermat 曲線：RH と平面曲線の公式が一致")
check([((d-1)*(d-2))//2 for d in range(1, 7)] == [0, 0, 1, 3, 6, 10], "Fermat：d=1..6 で g = 0,0,1,3,6,10")
# Fermat の y=0 の点で x-ζ = -(ζ/d) y^d + ...
y, x = sp.symbols('y x')
for d in [2, 3, 4, 5]:
    zeta = sp.exp(sp.I*sp.pi/d)       # ζ^d = -1
    xs = zeta*(1 + y**d)**sp.Rational(1, d)   # x^d = -1 - y^d の解（ζ の枝）
    ser = sp.series(xs - zeta, y, 0, d+1).removeO()
    check(sp.simplify(ser - zeta*y**d/d) == 0, f"Fermat d={d}：x-ζ = (ζ/d)y^d + O(y^{{2d}})")
# x^d = -1-y^d = ζ^d(1+y^d) なので x-ζ = (ζ/d)y^d + ...（本文の式）
zeta4 = sp.exp(sp.I*sp.pi/4)
check(sp.simplify(zeta4**4 + 1) == 0, "ζ=e^{iπ/d} は ζ^d=-1")

# 超楕円曲線：RH
for gh in range(0, 10):
    for m in [2*gh+1, 2*gh+2]:
        if m < 1: continue
        R = 2*gh + 2            # 分岐点の数（各 e=2）
        check(2*gh-2 == 2*(-2) + R, f"超楕円 m={m}：RH で種数 {gh}") if gh <= 2 else None
check(all(2*gh-2 == -4 + (2*gh+2) for gh in range(0, 50)), "超楕円：分岐 2g+2 個 ⟹ 種数 g")
# 例 C:ex:RHpower(2)：℘ は次数 2、Σ(e-1)=4
check(2*1-2 == 2*(2*0-2) + 4, "℘ : 分岐の総数 4")
# 例 C:ex:RHpower(1)：z^n
check(all(-2 == nn*(-2) + 2*(nn-1) for nn in range(1, 30)), "z^n：RH")

# 問 C_RH(c)：Fermat 4 次 → 2 次曲線、次数 4、分岐 12 点
check(2*3-2 == 4*(2*0-2) + 12, "問 C_RH(c)：2g-2 = 4(-2)+12 ⟹ g=3")
random.seed(3)
cnt_ok = True
for _ in range(20):
    a = complex(random.uniform(-2, 2), random.uniform(-2, 2))
    b = complex(random.uniform(-2, 2), random.uniform(-2, 2))
    c = cmath.sqrt(-(a*a + b*b))           # a^2+b^2+c^2 = 0（C の点）
    pts = set()
    for sx, sy, sz in itertools.product([1, -1], repeat=3):
        X, Y, Z = sx*cmath.sqrt(a), sy*cmath.sqrt(b), sz*cmath.sqrt(c)
        assert abs(X**4 + Y**4 + Z**4) < 1e-9
        # 射影同値 (X,Y,Z)~(-X,-Y,-Z) で正規化
        if (X.real, X.imag) < (0, 0): X, Y, Z = -X, -Y, -Z
        pts.add((round(X.real, 8), round(X.imag, 8), round(Y.real, 8), round(Y.imag, 8), round(Z.real, 8), round(Z.imag, 8)))
    cnt_ok &= len(pts) == 4
check(cnt_ok, "問 C_RH(c)：C の一般の点の逆像は 4 点（数値 20 例）")

# 問 C_planeforms：単項式の数 = g、u の冪の打ち消し、具体的な変換
check(all(len([(i, j) for i in range(d) for j in range(d) if i+j <= d-3]) == ((d-1)*(d-2))//2 for d in range(3, 15)),
      "d-3 次以下の 2 変数単項式の数 = (d-1)(d-2)/2")
u, v = sp.symbols('u v')
z0, z1, z2 = sp.symbols('z0 z1 z2')
for F in [z0**4 + z1**4 + z2**4, z0**3 + z1**3 + z2**3 + 3*z0*z1*z2/7, z0**5 + z1**5 + z2**5 - z0*z1**2*z2**2]:
    dd = sp.Poly(F, z0, z1, z2).total_degree()
    f = F.subs({z0: 1, z1: x, z2: y})
    fy = sp.diff(f, y)
    Gf = F.subs({z0: u, z1: 1, z2: v})
    Gv = sp.diff(Gf, v)
    for P in [sp.Integer(1), x, y, x*y if dd >= 5 else sp.Integer(1)]:
        if sp.Poly(P, x, y).total_degree() > dd-3: continue
        Pt = sp.expand(u**(dd-3)*P.subs({x: 1/u, y: v/u}))
        # ω_P = P dx/f_y、dx = -u^{-2} du
        lhs = (P/fy).subs({x: 1/u, y: v/u}) * (-u**-2)
        rhs = -Pt/Gv
        check(sp.simplify(lhs - rhs) == 0, f"問 C_planeforms(b)：d={dd}, P={P} で ω_P = -P~ du/G_v")

# 問 C_gaps：数値半群 <2, 2g+1> の空隙
for G in range(1, 10):
    reach = {2*a + (2*G+1)*b for a in range(0, 3*G) for b in range(0, 3)}
    gaps = [k for k in range(1, 4*G) if k not in reach]
    check(gaps == list(range(1, 2*G, 2)) and len(gaps) == G, f"g={G}：空隙 = 1,3,...,2g-1（{len(gaps)} 個）") if G <= 4 else None
check(all(sorted(2*(G-1-k) for k in range(G)) == list(range(0, 2*G-1, 2)) for G in range(1, 20)),
      "ord_{p∞}(x^k dx/y) = 2(g-1-k) の値の集合 = {0,2,...,2g-2}")
# 空隙の個数の勘定（(b)）
check(all((2*G-1) - (G-1) == G for G in range(1, 50)), "空隙は (2g-1)-(g-1) = g 個")

# 命題 C:prop:exist(a)(b) の次元
check(all((Nn+1-G) - (Nn-nn+1-G) == nn for G in range(0, 6) for nn in range(1, 6) for Nn in [2*G-1+nn, 2*G+nn+3]),
      "命題 exist(a)：ev の階数 = n")
check(all((Nn-G) - (Nn-1-G) == 1 for G in range(0, 6) for Nn in [2*G+1, 2*G+5]), "命題 exist(b)：ℓ(D-p)-ℓ(D-2p) = 1")
# 命題 C:prop:algrel：(N+1)^2 > N(m+n)+1 （N >= m+n）
check(all((N+1)**2 > N*(m+nn)+1 for m in range(1, 10) for nn in range(1, 10) for N in range(m+nn, m+nn+5)),
      "代数的関係：(N+1)^2 > N(m+n)+1")

# 注意 C:rem:harm：⋆dz = -i dz、⋆dz̄ = i dz̄（基底 (dx,dy)、⋆dx=dy, ⋆dy=-dx）
star = sp.Matrix([[0, -1], [1, 0]])   # 列ベクトル (a,b) = a dx + b dy を ⋆ で写す
dz = sp.Matrix([1, sp.I]); dzb = sp.Matrix([1, -sp.I])
check(star*dz == -sp.I*dz and star*dzb == sp.I*dzb, "⋆dz = -i dz、⋆dz̄ = i dz̄")
# dz∧dz̄ = -2i dx∧dy
check(sp.Matrix([[1, sp.I], [1, -sp.I]]).det() == -2*sp.I, "dz∧dz̄ = -2i dx∧dy")

# 定理 C:thm:hodge1(d)：χ = 2-2g と Gauss–Bonnet
check(all(2-2*G == -(2*G-2) for G in range(0, 30)), "deg T^{1,0} = -deg K = 2-2g = χ")

print("ALL OK" if ok else "SOME CHECK FAILED")
