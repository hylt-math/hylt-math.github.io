# R-A independent checks for front/partA/solA (sympy)
import sympy as sp
from fractions import Fraction
ok=[]
def chk(name,cond):
    ok.append((name,bool(cond)));
    if not cond: print("FAIL",name)
x,y,z,w,u,v,s,t=sp.symbols('x y z w u v s t')
# A_degree (b)
f=z**3-3*z
assert sp.factor(f+2)==(z-1)**2*(z+2); assert sp.factor(f-2)==(z-2)*(z+1)**2
chk("1/f(1/w)", sp.simplify(1/f.subs(z,1/w)-w**3/(1-3*w**2))==0)
chk("RH z^3-3z", (1+1+2)==2*3-2)
# A_rational (c)
p1,p2,p3=sp.symbols('p1 p2 p3')
T=(z-p1)*(p2-p3)/((z-p3)*(p2-p1))
chk("T(p1)=0",sp.simplify(T.subs(z,p1))==0); chk("T(p2)=1",sp.simplify(T.subs(z,p2)-1)==0)
a,b,c,d=p2-p3,-p1*(p2-p3),p2-p1,-p3*(p2-p1)
chk("T coeffs",sp.simplify((a*z+b)/(c*z+d)-T)==0)
chk("ad-bc",sp.expand(a*d-b*c-(p2-p3)*(p2-p1)*(p1-p3))==0)
# A_hypinf: singular at [0:1:0] for n>=4, smooth n=3
X,Y,Z=sp.symbols('X Y Z')
for n in range(3,9):
    cs=sp.symbols('c0:%d'%(n+1))
    F=Y**2*Z**(n-2)-sum(cs[j]*X**j*Z**(n-j) for j in range(n+1))
    grads=[sp.diff(F,q).subs({X:0,Y:1,Z:0}) for q in (X,Y,Z)]
    if n>=4: chk("hypinf sing n=%d"%n, all(sp.simplify(g)==0 for g in grads))
    else: chk("hypinf n=3 dZ=1", sp.simplify(grads[2]-1)==0)
    chk("hypinf Z=0 n=%d"%n, sp.expand(F.subs(Z,0)+cs[n]*X**n)==0)
# Fermat genus via RH and plane formula
for dd in range(1,12):
    gR=Fraction(dd*(-2)+dd*(dd-1)+2,2)
    chk("Fermat d=%d"%dd, gR==Fraction((dd-1)*(dd-2),2))
# hyperelliptic genus via RH, deg(omega0), deg(dx)
for g in range(0,8):
    chk("hyp RH g=%d"%g, 2*(0-2)+(2*g+2)==2*g-2)
    chk("deg dx even",(2*g+2)*1+2*(-2)==2*g-2); chk("deg dx odd",(2*g+1)*1+(-3)==2*g-2)
    for k in range(0,g):
        chk("ord even",2*(g-1-k)>=0)
    chk("deg om0", 2*(g-1)==2*g-2)
# hyperforms (b): omega_k in u,v
k,g=sp.symbols('k g',integer=True)
for gg in range(1,5):
  for kk in range(0,gg+2):
    xx=1/u; yy=v/u**(gg+1)
    dx=sp.diff(xx,u)
    expr=sp.simplify(xx**kk*dx/yy)
    chk("omega_k form g=%d k=%d"%(gg,kk), sp.simplify(expr-(-u**(gg-1-kk)/v))==0)
# h(u) coefficient check: u^1 coeff = leading coeff when n=2g+1
for gg in range(0,4):
    n=2*gg+1; cs=sp.symbols('c0:%d'%(n+1))
    fx=sum(cs[j]*x**j for j in range(n+1))
    h=sp.expand(u**(2*gg+2)*fx.subs(x,1/u))
    chk("h u^1 coeff g=%d"%gg, h.coeff(u,1)==cs[n] and h.coeff(u,0)==0)
# lemma meet: R=prod H(y_i)=resultant-like, homogeneity degree ab, example
G=2*y**2+s*y+t**2-s*t; H=3*y**3+s**2*y+t**3+s*t*y
Rres=sp.resultant(G,H,y)
# det of multiplication matrix by H on C[y]/(G), basis 1,y
def mulmat(Gp,Hp,deg):
    M=[]
    for i in range(deg):
        r=sp.rem(sp.expand(Hp*y**i),Gp,y)
        M.append([sp.expand(r).coeff(y,j) for j in range(deg)])
    return sp.Matrix(M).T
M=mulmat(G,H,2); R=sp.factor(sp.simplify(M.det()))
chk("meet: det = Res/lead^b", sp.simplify(R - Rres/2**3)==0)
lam=sp.symbols('lam')
chk("meet homog ab=6", sp.expand(R.subs({s:lam*s,t:lam*t},simultaneous=True)-lam**6*R)==0)
# torus degree n^2: count of (1/n)Lambda/Lambda
for n in range(1,7):
    pts={(Fraction(a_,n)%1,Fraction(b_,n)%1) for a_ in range(n) for b_ in range(n)}
    chk("torus n=%d"%n,len(pts)==n*n)
# planeconn: root bound |y|<=2rho
import random, cmath
random.seed(1)
for trial in range(200):
    dd=random.randint(1,6); cc=complex(random.uniform(-2,2),random.uniform(-2,2)) or 1
    aj=[complex(random.uniform(-5,5),random.uniform(-5,5)) for _ in range(dd)]
    import numpy as np
    roots=np.roots([cc]+aj)
    rho=max(abs(aj[j-1]/cc)**(1/j) for j in range(1,dd+1))
    chk("rootbound",all(abs(r)<=2*rho+1e-9 for r in roots))
# Newton identity k e_k = sum (-1)^{i-1} e_{k-i} p_i
ys=sp.symbols('y1:6')
for kk in range(1,6):
    ek=lambda m: sp.Add(*[sp.Mul(*cmb) for cmb in __import__('itertools').combinations(ys,m)]) if m>0 else 1
    pk=lambda m: sum(q**m for q in ys)
    chk("Newton k=%d"%kk, sp.expand(kk*ek(kk)-sum((-1)**(i-1)*ek(kk-i)*pk(i) for i in range(1,kk+1)))==0)
# CP1 chi
for kk in range(-6,7):
    h0=kk+1 if kk>=0 else 0; h1=0 if kk>=-1 else -kk-1
    chk("chi O(%d)"%kk,h0-h1==kk+1)
    h0d=(-kk-2)+1 if -kk-2>=0 else 0
    chk("serre cp1 %d"%kk,h1==h0d)
# HRR integral
for gg in range(0,6):
  for dL in range(-5,6):
    chk("HRR",Fraction(dL)+Fraction(1,2)*(2-2*gg)==dL+1-gg)
print(sum(1 for _,c in ok if c),"/",len(ok),"OK")
