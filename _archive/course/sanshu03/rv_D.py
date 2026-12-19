# R-D 独立検算（sympy）
import sympy as sp
from itertools import product
h,y,t,z=sp.symbols('h y t z')
ok=[]
def chk(name,cond):
    ok.append((name,bool(cond))); print(name,bool(cond))
# 1. 曲面の Td 2 次、chi_y の 4 次の部分
x1,x2=sp.symbols('x1 x2')
def Q(u,N=6): return sp.series(u/(1-sp.exp(-u)),u,0,N).removeO()
def Qy(u,N=6): return sp.series((1+y*sp.exp(-u))*u/(1-sp.exp(-u)),u,0,N).removeO()
s=sp.symbols('s')
def deg(expr,d):  # homogeneous degree d part in x1,x2
    e=sp.expand(expr.subs({x1:s*x1,x2:s*x2}))
    return sp.expand(e.coeff(s,d))
c1=x1+x2;c2=x1*x2
td2=deg(Q(x1)*Q(x2),2)
chk('Td2=(c1^2+c2)/12',sp.simplify(td2-(c1**2+c2)/12)==0)
cy2=deg(Qy(x1)*Qy(x2),2)
chk('chiy surf',sp.simplify(cy2-((c1**2+c2)/12*(1+y**2)+(c1**2-5*c2)/6*y))==0)
# 2. 超曲面 chi_y
def chiy_hyp(n,d):
    N=n+3
    Qh=sp.series((1+y*sp.exp(-h))*h/(1-sp.exp(-h)),h,0,N).removeO()
    Qd=sp.series((1+y*sp.exp(-d*h))*d*h/(1-sp.exp(-d*h)),h,0,N).removeO()
    e=sp.series(Qh**(n+2)/((1+y)*Qd),h,0,n+1).removeO()
    return sp.expand(sp.simplify(d*e.coeff(h,n)))
tab={(2,3):1-7*y+y**2,(2,4):2-20*y+2*y**2,(2,5):5-45*y+5*y**2,(3,3):1+4*y-4*y**2-y**3,(3,4):1+29*y-29*y**2-y**3,(3,5):100*y-100*y**2}
for (n,d),v in tab.items():
    chk(f'chiy n={n} d={d}',sp.expand(chiy_hyp(n,d)-v)==0)
for n in range(1,5):
    chk(f'chiy CP^{n}',sp.expand(chiy_hyp(n,1)-sum((-y)**p for p in range(n+1)))==0)
# 3. d 次曲面
for d in range(1,9):
    K2=d*(d-4)**2; e=d*(d*d-4*d+6); chi=1-sp.binomial(3-d,3) if d<=3 else 1+sp.binomial(d-1,3)
    chi2=1+sp.Rational((d-1)*(d-2)*(d-3),6)
    chk(f'noether d={d}',sp.Rational(K2+e,12)==chi2)
# 4. GRR(c): pi_* via remainder mod prod(T+t_i), r=2,3（全次数 N まで）
uu=sp.symbols('uu')
def Qpoly(N): return sp.series(uu/(1-sp.exp(-uu)),uu,0,N+1).removeO()
def grr_lhs(r,k,N):
    ts=sp.symbols('t1:%d'%(r+1)); T=sp.symbols('T')
    M=N+r
    qp=Qpoly(M); ep=sp.series(sp.exp(k*uu),uu,0,M+1).removeO()
    F=ep.subs(uu,s*T)
    for ti in ts: F*=qp.subs(uu,s*(T+ti))
    F=sp.expand(F); F=sum(F.coeff(s,j)*s**j for j in range(M+1))
    P=sp.prod([T+ti for ti in ts]); rem=sp.rem(sp.expand(F),sp.expand(P),T)
    lhs=sp.expand(sp.Poly(rem,T).coeff_monomial(T**(r-1)))
    return ts,lhs
def pistar_check(r,k,N):
    ts,lhs=grr_lhs(r,k,N)
    rhs=0
    for a in product(range(k+1),repeat=r):
        if sum(a)==k: rhs+=sp.series(sp.exp(-s*sum(ai*ti for ai,ti in zip(a,ts))),s,0,N+1).removeO()
    rhs=sp.expand(rhs)
    # lhs の s 次数 j+(r-1) が rhs の s^j に対応
    return all(sp.expand(lhs.coeff(s,j+r-1)-rhs.coeff(s,j))==0 for j in range(N+1))
for r,k in [(2,0),(2,1),(2,3),(3,0),(3,2)]:
    chk(f'GRR r={r} k={k}',pistar_check(r,k,3))
def neg_check(r,k,N):
    ts,lhs=grr_lhs(r,k,N)
    return all(lhs.coeff(s,j+r-1)==0 for j in range(N+1))
chk('GRR r=3 k=-1 zero',neg_check(3,-1,3)); chk('GRR r=3 k=-2 zero',neg_check(3,-2,3))
# 5. 線織面 (d), D_ruled
g,d,k,l=sp.symbols('g d k l')
L2=-d*k**2+2*k*l; LK=k*(d+2*g-2)-2*l
chk('ruled(d)',sp.expand((1-g)+(L2-LK)/2-((k+1)*(1-g+l)-d*k*(k+1)/2))==0)
chk('hirz',sp.expand(sp.summation(sp.Symbol('j')*sp.Symbol('a')+l+1,(sp.Symbol('j'),0,k))-((k+1)*(l+1)+sp.Symbol('a')*k*(k+1)/2))==0)
chiL=1+((k+l)**2-l**2+3*k+2*l)/2
chk('D_ruled', sp.expand(chiL-((k+l+2)*(k+l+1)/2-(l+1)*l/2))==0)
# 6. altchi
chk('altchi T',sp.simplify((1-sp.exp(x1))*x1/(1-sp.exp(-x1))+sp.exp(x1)*x1)==0)
# 7. quintic P_m
for m in range(2,9):
    chk(f'P_{m}',5+sp.Rational(5*m*(m-1),2)==sp.binomial(m+3,3)-(sp.binomial(m-2,3) if m>=5 else 0))
# 8. D_ci
for d1,d2,K2,e,chi in [(2,2,4,8,1),(2,3,0,24,2)]:
    cc=sp.series((1+h)**5/((1+d1*h)*(1+d2*h)),h,0,3).removeO()
    chk(f'ci {d1},{d2}',(d1+d2-5)**2*d1*d2==K2 and d1*d2*cc.coeff(h,2)==e and sp.Rational(K2+e,12)==chi)
# 9. y=1 top degree = L class
cy1=deg(Qy(x1)*Qy(x2),2).subs(y,1)
chk('chi_1 = p1/3',sp.simplify(cy1-(c1**2-2*c2)/3)==0)
print('ALL',all(v for _,v in ok),len(ok))
