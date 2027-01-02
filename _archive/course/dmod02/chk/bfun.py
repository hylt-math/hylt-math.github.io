# b 関数の恒等式を、f^{s+1} に直接ほどこして確かめる
import sympy as S
s=S.symbols('s'); x,y,z,w=S.symbols('x y z w',positive=True)
def D(e,*v):
    for a in v: e=S.diff(e,a)
    return e
def chk(name,f,P,b):
    r=S.simplify(S.expand(S.simplify(P(f**(s+1))/f**s*f**0))-b)
    r=S.simplify(S.together(P(f**(s+1))/f**s-b)); print(name,r==0,r if r!=0 else '')
f=x**2+y**3
R=S.Rational
P=lambda u:R(1,27)*D(u,y,y,y)+R(1,6)*y*D(u,x,x,y)+R(1,8)*x*D(u,x,x,x)+R(3,8)*D(u,x,x)
chk('cusp',f,P,(s+1)*(s+R(5,6))*(s+R(7,6)))
chk('quad2',x**2+y**2,lambda u:(D(u,x,x)+D(u,y,y))/4,(s+1)*(s+1))
chk('quad3',x**2+y**2+z**2,lambda u:(D(u,x,x)+D(u,y,y)+D(u,z,z))/4,(s+1)*(s+R(3,2)))
chk('det',x*w-y*z,lambda u:D(u,x,w)-D(u,y,z),(s+1)*(s+2))
chk('xy',x*y,lambda u:D(u,x,y),(s+1)**2)
chk('x^3',x**3,lambda u:D(u,x,x,x)/27,(s+1)*(s+R(1,3))*(s+R(2,3)))
chk('x^2y',x**2*y,lambda u:D(u,x,x,y)/4,(s+1)**2*(s+R(1,2)))
