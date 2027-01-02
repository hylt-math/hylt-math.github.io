import sympy as S
z,l,t,nu,x,y=S.symbols('z l t nu x y',positive=True)
w=1/S.sqrt(z*(1-z)*(1-l*z))
L=l*(1-l)*S.diff(w,l,2)+(1-2*l)*S.diff(w,l)-w/4
R=S.diff(-S.Rational(1,2)*S.sqrt(z*(1-z))/(1-l*z)**S.Rational(3,2),z)
print('leg',[S.N((L-R).subs({z:S.Rational(a,7),l:S.Rational(b,5)})) for a,b in((1,2),(3,1),(5,4))])
# Bessel
w=S.exp(t/2*(z-1/z))*z**(-nu-1); A=t/2*(z+1/z)
th=lambda f:t*S.diff(f,t)
print('bes',S.simplify((th(th(w))+(t**2-nu**2)*w-S.diff(z*A*w,z)-nu*S.diff(z*w,z))/w))
# n=4: 1/f^2 の S^3 上の積分と、次数-4 の全微分 d_i(g), g の次数 -3 の積分 (Gauss 平均を多項式で)
# S^3 上の単項式の平均
from sympy.abc import a
X=S.symbols('x1:5'); 
def avg(p):
    r=0
    for m,c in S.Poly(S.expand(p),*X).terms():
        if any(k%2 for k in m): continue
        v=S.Integer(1)
        for k in m: v*=S.factorial2(k-1) if k>0 else 1
        N=sum(m); d=S.Integer(1)
        for j in range(N//2): d*=(4+2*j)
        r+=c*v/d
    return r
f=sum(v**2 for v in X)
import itertools
ok=True
for k in (1,2,3,4):
    # g = q/f^k, deg q = 2k-3
    for q in itertools.combinations_with_replacement(X,max(2*k-3,0)) if 2*k-3>=0 else []:
        q=S.prod(q)
        for v in X:
            # d_v(q f^-k)= (q_v f - 2k v q)/f^{k+1}
            if avg(S.diff(q,v)*f-2*k*v*q)!=0: ok=False
print('res',ok)
# b function x(x-1)
s=S.symbols('s');F=x*(x-1)
print('xx1',S.simplify(((2*x-1)*S.diff(F**(s+1),x)-4*(s+1)*F**(s+1))/F**s-(s+1)))
# dims via linear algebra: A1/(d^2-x), A1/x d, A2 wave
import math
C=math.comb
print([ (2*k+1, C(k+2,2)-C(k,2)) for k in range(1,6)])
