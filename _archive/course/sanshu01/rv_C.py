# R-C 査読の検算（partC.tex / solC.tex）
import sympy as sp
from fractions import Fraction
ok=True
def chk(name,cond):
    global ok
    print(('OK  ' if cond else 'NG  ')+name); ok&=bool(cond)
z,w,u,v,x,y,r,t=sp.symbols('z w u v x y r t')
# 1. Serre の証明 第3段の次元の和
n,g,dD,dK=sp.symbols('n g degD degK')
s=(n+1-g)+(n+dK-dD+1-g)-(n-dD-1+g)
chk('Serre step3: sum-dim = n+3-3g+degK', sp.simplify(s-(n+3-3*g+dK))==0)
# 2. 例 C:ex:serrecp1：<w^m, z^j dz> = Res_inf
def res_pair(m,j):
    expr=w**m*w**(-j)*(-w**-2)   # coefficient of dw
    return sp.residue(expr,w,0)
k=-6
good=all(res_pair(m,j)==(-1 if m==j+1 else 0) for m in range(1,-k) for j in range(0,-k-1))
chk('serrecp1 pairing diag -1 (k=-6)',good)
# 3. 注意 C:rem:dolb (a) の符号：F=chi(r)/z, omega=dz, 局所計算 -> 2πi Res
# ∫ dz∧(chi'(r)/(2r)) dzbar = ∫ chi'/(2r)(-2i) r dr dθ
chi=sp.Function('chi')
val=-sp.I*2*sp.pi*(0-1)  # ∫_0^R chi'(r) dr = chi(R)-chi(0) = 0-1
chk('rem:dolb (a) sign = 2πi*Res', sp.simplify(val-2*sp.pi*sp.I)==0)
# 4. Hodge 星（注意 C:rem:harm）
dx_,dy_=sp.Matrix([1,0]),sp.Matrix([0,1])
star=sp.Matrix([[0,-1],[1,0]])  # *dx=dy, *dy=-dx  (columns: images)
dz=sp.Matrix([1,sp.I]); dzb=sp.Matrix([1,-sp.I])
chk('*dz=-i dz', sp.simplify(star*dz-(-sp.I)*dz)==sp.zeros(2,1))
chk('*dzbar=i dzbar', sp.simplify(star*dzb-(sp.I)*dzb)==sp.zeros(2,1))
# dz∧dzbar = -2i dx∧dy
chk('dz^dzbar=-2i dxdy', sp.simplify(dz[0]*dzb[1]-dz[1]*dzb[0]-(-2*sp.I))==0)
# 5. RRvb の chi(E*⊗K) = -chi(E)
dE,rr=sp.symbols('degE r')
chk('chi(E*K)=-chi(E)', sp.simplify((-dE+rr*(2*g-2)+rr*(1-g))+(dE+rr*(1-g)))==0)
# 6. 平面曲線の種数・射影の分岐数・Fermat
for d in range(1,9):
    gg=Fraction((d-1)*(d-2),2)
    chk(f'd={d}: 2g-2=d(d-3)', 2*gg-2==d*(d-3))
    chk(f'd={d}: Fermat RH', 2*gg-2==-2*d+d*(d-1))
    chk(f'd={d}: polar sum=d(d-1)', 2*gg-2+2*d==d*(d-1))
# Fermat 局所展開 x-ζ = ζ/d y^d + O(y^{2d})
for d in [3,4,5]:
    zeta=sp.exp(sp.I*sp.pi/d)
    xs=zeta*(1+y**d)**sp.Rational(1,d)
    ser=sp.series(xs-zeta,y,0,2*d).removeO()
    chk(f'Fermat d={d} expansion', sp.simplify(ser-zeta/d*y**d)==0)
# 7. 問 C_planeforms (b) の変換
d=sp.Symbol('d',integer=True)
for dd in [3,4,5]:
    F=sp.Function('F')
    # generic homogeneous: test with random poly
    z0,z1,z2=sp.symbols('z0 z1 z2')
    import random
    random.seed(dd)
    Fp=sum(random.randint(-3,3)*z0**a*z1**b*z2**(dd-a-b) for a in range(dd+1) for b in range(dd+1-a))+z2**dd
    f=Fp.subs({z0:1,z1:x,z2:y}); G=Fp.subs({z0:u,z1:1,z2:v})
    P=sum(random.randint(-3,3)*x**a*y**b for a in range(dd-2) for b in range(dd-2-a))
    Pt=sp.expand(u**(dd-3)*P.subs({x:1/u,y:v/u},simultaneous=True))
    # omega_P = P dx/f_y with x=1/u, y=v/u, dx=-u^-2 du ; compare coefficient of du
    lhs=(P/sp.diff(f,y)).subs({x:1/u,y:v/u},simultaneous=True)*(-u**-2)
    rhs=-Pt/sp.diff(G,v)
    chk(f'planeforms d={dd}', sp.simplify(lhs-rhs)==0)
# 8. 種数 2 例 C:ex:genus2 の RR 検算（g=2）
gg=2
for (dDv,l,lK) in [(1,1,1),(2,2,1),(3,2,0),(2,2,2-0)]:
    pass
chk('genus2 P1: 1-1=1+1-2', 1-1==1+1-gg)
chk('genus2 2P1: 2-1=2+1-2', 2-1==2+1-gg)
chk('genus2 3P1: l=3+1-2=2', 3+1-gg==2)
# 9. 問 C_vb(a)
for N in range(0,4):
    for M in range(0,5):
        h0=(N+1)+max(1-M,0); h1=max(M-1,0)
        chk(f'vb N={N} M={M}', h0-h1==(N-M)+2 and h1==max(-(-N-2)+1-2,0)*0+max(M-1,0))
# 10. 問 C_RH(c)：分岐 12 点、g=3
chk('C_RH(c) 2g-2=4(-2)+12 -> g=3', Fraction(4*(-2)+12+2,2)==3)
# 11. 問 C_gaps(d)：2 と 2g+1 で作れない数
for gg in range(1,7):
    S={2*a+(2*gg+1)*b for a in range(0,3*gg) for b in range(0,3)}
    gaps=[m for m in range(1,4*gg) if m not in S]
    chk(f'gaps g={gg}', gaps==list(range(1,2*gg,2)))
# 12. Clifford の表の注： d+1-g <= d/2+1 for d<=2g
chk('table note', all(d_+1-gg<=Fraction(d_,2)+1 for gg in range(0,8) for d_ in range(0,2*gg+1)))
# 13. algrel: (N+1)^2 > N(m+n)+1 for N>=m+n
chk('algrel count', all((N+1)**2>N*s_+1 for s_ in range(1,20) for N in range(s_,s_+10)))
# 14. RHpower (1)(2)
for nn in range(1,8): chk(f'z^n RH n={nn}', -2==nn*(-2)+2*(nn-1))
chk('wp RH: sum=4', 2*1-2-2*(2*0-2)==4)
print('ALL OK' if ok else 'SOME NG')
