# R-A 検算：partA・solA の計算
import sympy as sp
x,h,k,z,a,y=sp.symbols('x h k zeta a y')
ok=[]
def chk(name,cond):
    ok.append((name,bool(cond))); 
    if not cond: print("NG",name)
Q=sp.series(x/(1-sp.exp(-x)),x,0,8).removeO()
chk("Q coeffs", [Q.coeff(x,i) for i in range(6)]==[1,sp.Rational(1,2),sp.Rational(1,12),0,sp.Rational(-1,720),0])
for n in range(1,8):
    Td=sp.expand(sp.series(Q.subs(x,h)**(n+1),h,0,n+1).removeO())
    val=sp.expand(sp.series(sp.exp(k*h)*Td,h,0,n+1).removeO()).coeff(h,n)
    chk(f"HRR CP^{n}",sp.simplify(val-sp.binomial(n+k,n).expand(func=True))==0)
    if n<=3:
        c1=(n+1)*h; c2=sp.binomial(n+1,2)*h**2
        T=1+c1/2+(c1**2+c2)/12+c1*c2/24
        T=sum(sp.expand(T).coeff(h,i)*h**i for i in range(n+1))
        chk(f"table Td CP^{n}",sp.expand(T-Td)==0)
# P_n symmetry
for n in range(1,7):
    P=lambda t: sp.prod([(t+i) for i in range(1,n+1)])/sp.factorial(n)
    chk(f"P sym {n}",sp.expand(P(-n-1-k)-(-1)**n*P(k))==0)
# A_todd (c)
a1,a2,a3=sp.Rational(1,2),sp.Rational(1,12),sp.Symbol('a3')
QQ=1+a1*x+a2*x**2+a3*x**3
chk("A_todd c",sp.expand(sp.expand(QQ**4).coeff(x,3)-(4*a3+1))==0)
# surface expansion (A:eq:surfexp)
l,c1,c2,K=sp.symbols('l c1 c2 K')
lhs=sp.expand((1+l+l**2/2)*(1+c1/2+(c1**2+c2)/12))
deg2=sum(t for t in lhs.as_ordered_terms() if sp.Poly(t,l,c1,c2).total_degree()==2 and not t.has(c2)) + lhs.coeff(c2,1)*c2
deg2=sp.expand(sp.expand(lhs).coeff(c2,0)); 
# take total-degree-2 part with weight c2=2
w=sp.Symbol('w'); L2=sp.expand(lhs.subs({l:w*l,c1:w*c1,c2:w**2*c2})).coeff(w,2)
chk("surfexp",sp.expand(L2.subs(c1,-K)-(l*(l-K)/2+(K**2+c2)/12))==0)
# Hirzebruch surface X_a: H^*=R[h,z]/(h^2, z^2+a h z), int hz=1
def integ(expr):
    e=sp.expand(expr)
    e=sp.expand(e.subs(h**2,0))
    # reduce z^2 -> -a h z, z^3 etc
    for _ in range(4):
        e=sp.expand(e.subs(z**3,-a*h*z**2).subs(z**2,-a*h*z).subs(h**2,0))
    return e.coeff(h,1).coeff(z,1)
chk("X_a z^2",integ(z**2)==-a)
# blowup a=-1 Chern numbers
cT=sp.expand((1+2*h)*((1+z)**2+(-a*0 -1*h*0)))  # placeholder
cE1=a*h  # c1(E)=a h
ctot=sp.expand((1+2*h)*((1+z)**2+cE1*(1+z)))
C1=sum(t for t in ctot.as_ordered_terms() if sp.Poly(t,h,z).total_degree()==1)
C2=sum(t for t in ctot.as_ordered_terms() if sp.Poly(t,h,z).total_degree()==2)
chk("X_a c1^2=8",sp.simplify(integ(C1**2)-8)==0)
chk("X_a c2=4",sp.simplify(integ(C2)-4)==0)
chk("blowup e^2",integ(((z-h)**2)).subs(a,-1)==-1)
chk("blowup e.z",integ((z-h)*z).subs(a,-1)==0)
# Segre recursion vs c^{-1}: generic rank 3, check pushforward via relation
c=sp.symbols('c1:4'); t=sp.Symbol('t')
# work in H(X)[z]/(z^3+c1 z^2+c2 z+c3), coefficient of z^2 of z^{2+j}
P=z**3+c[0]*z**2+c[1]*z+c[2]
sinv=sp.series(1/(1+c[0]*t+c[1]*t**2+c[2]*t**3),t,0,6).removeO()
for j in range(5):
    rem=sp.rem(z**(2+j),P,z)
    chk(f"push s_{j}",sp.expand(sp.Poly(rem,z).coeff_monomial(z**2)-sinv.coeff(t,j))==0)
# A_tensor
x1,x2,ll=sp.symbols('x1 x2 ll')
C1,C2=x1+x2,x1*x2
cs=sp.expand((1+2*x1)*(1+2*x2)*(1+x1+x2))
chk("Sym2",sp.expand(cs-(1+3*C1+2*C1**2+4*C2+4*C1*C2))==0)
cend=sp.expand((1+x1-x2)*(1+x2-x1))
chk("End",sp.expand(cend-(1+4*C2-C1**2))==0)
chk("TCP2 End c2",4*3-9==3); chk("TCP2 Sym2 c2",2*9+4*3==30)
# c_k(E⊗L) formula rank 3
xs=sp.symbols('u1:4')
lhs=sp.expand(sp.prod([1+xi+ll for xi in xs]))
e=[1,sum(xs),xs[0]*xs[1]+xs[0]*xs[2]+xs[1]*xs[2],xs[0]*xs[1]*xs[2]]
rhs=sp.expand(sum(e[j]*(1+ll)**(3-j) for j in range(4)))
chk("c(E⊗L)",sp.expand(lhs-rhs)==0)
print(f"{sum(o for _,o in ok)}/{len(ok)} OK")
