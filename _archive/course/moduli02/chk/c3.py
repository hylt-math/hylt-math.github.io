import sympy as sp, numpy as np, math
from scipy import integrate
ok=lambda n,c:print(('OK ' if c else 'NG '),n)
x,y,t=sp.symbols('x y t',real=True)
def K(g):
    # Gauss curvature (general) via Christoffel
    X=[x,y];gi=g.inv()
    G=[[[sum(gi[k,l]*(sp.diff(g[l,i],X[j])+sp.diff(g[l,j],X[i])-sp.diff(g[i,j],X[l])) for l in range(2))/2 for j in range(2)] for i in range(2)] for k in range(2)]
    R=lambda a,b,c,d: sp.diff(G[a][b][d],X[c])-sp.diff(G[a][b][c],X[d])+sum(G[a][c][e]*G[e][b][d]-G[a][d][e]*G[e][b][c] for e in range(2))
    R1212=sum(g[0,a]*R(a,1,0,1) for a in range(2))
    return R1212/g.det(),G,gi
# 1. lemma dK on random metric conformal e^{2f} plus general, at a numeric point
g=sp.Matrix([[sp.exp(x*y)+1,x/3+y*y/5],[x/3+y*y/5,2+sp.sin(x)]])
h=sp.Matrix([[sp.sin(x+2*y),x*x*y],[x*x*y,sp.cos(x*y)+x]])
pt={x:sp.Rational(3,10),y:sp.Rational(7,10)}
K0,G,gi=K(g)
Kn=lambda e:float(K(g+sp.Rational(1,10**4)*e*h)[0].subs(pt).evalf(40)) if False else K(g+e*h)[0].subs(pt).evalf(40)
eps=sp.Rational(1,10**8); num=(Kn(eps)-Kn(-eps))/(2*eps)
X=[x,y]
def nab1(T): # cov derivative of symmetric 2-tensor: N[k][i][j]
    return [[[sp.diff(T[i,j],X[k])-sum(G[l][k][i]*T[l,j]+G[l][k][j]*T[i,l] for l in range(2)) for j in range(2)] for i in range(2)] for k in range(2)]
N=nab1(h); dh=[sum(gi[i,k]*N[k][i][j] for i in range(2) for k in range(2)) for j in range(2)]
ddh=sum(gi[i,j]*(sp.diff(dh[j],X[i])-sum(G[l][i][j]*dh[l] for l in range(2))) for i in range(2) for j in range(2))
tr=sum(gi[i,j]*h[i,j] for i in range(2) for j in range(2)); sg=sp.sqrt(g.det())
Lap=-sum(sp.diff(sg*gi[i,j]*sp.diff(tr,X[j]),X[i]) for i in range(2) for j in range(2))/sg
rhs=(Lap+ddh-K0*tr)/2; ok('補題 dK %s %s'%(sp.N(num,10),sp.N(rhs.subs(pt),10)),abs(num-rhs.subs(pt).evalf(40))<1e-9)
# 2. moment map on flat torus: w0=dx dy, periodic f,h
f=sp.cos(x)*sp.sin(2*y)+sp.sin(x+y); p=sp.cos(x-y)+sp.sin(2*x)*sp.cos(y); q=sp.sin(x)*sp.sin(y)+sp.cos(2*x+2*y)*0+sp.sin(x+y)
hh=sp.Matrix([[p,q],[q,-p]])
# X_f: iota w0=-df: w0=dx^dy, X=(a,b): a dy - b dx=-df => a=-f_y, b=f_x
Xf=[-sp.diff(f,y),sp.diff(f,x)]
Lg=sp.Matrix(2,2,lambda i,j:sp.diff(Xf[i],X[j])+sp.diff(Xf[j],X[i])) # L_X g, (flow pullback); action velocity -> minus
V=-Lg
Jm=sp.Matrix([[0,-1],[1,0]])
JV=(Jm*V)
# check J: q->-iq with h=2Re(q dz^2): matrix 2[[q1,-q2],[-q2,-q1]], -iq=(q2 - i q1)
q1,q2=sp.symbols('q1 q2'); H=2*sp.Matrix([[q1,-q2],[-q2,-q1]]); H2=2*sp.Matrix([[q2,q1],[q1,-q2]]); ok('j h = (-iq) の行列',sp.simplify(Jm*H-H2)==sp.zeros(2))
inn=sum(JV[i,j]*hh[i,j] for i in range(2) for j in range(2))/4
Om=sp.integrate(sp.integrate(sp.expand(sp.expand_trig(inn)),(x,0,2*sp.pi)),(y,0,2*sp.pi))
dK=(sp.diff(p,x,2)-sp.diff(p,y,2)+2*sp.diff(q,x,y))/2   # 1/2 delta delta h
mu=sp.integrate(sp.integrate(sp.expand(sp.expand_trig(-f*dK)),(x,0,2*sp.pi)),(y,0,2*sp.pi))
ok('曲率のモーメント写像 Om=%s, -dmu=%s'%(sp.simplify(Om),sp.simplify(-mu)),sp.simplify(Om+mu)==0 and sp.simplify(Om)!=0)
# 3. twist / length duality in the collar, q = sum over modes
l=1.7; rng=np.random.default_rng(3); c=[complex(*rng.normal(size=2)) for _ in range(3)]
Q=lambda u,v:c[0]+.1*c[1]*np.exp(2j*np.pi*(u+1j*v)/l)+.01*c[2]*np.exp(-2j*np.pi*(u+1j*v)/l)
cp=lambda v:30*((v-1.2)/.8)**2*(1-(v-1.2)/.8)**2/.8 if 1.2<v<2. else 0. # chi'
def inner(fac): # 1/4 int <h_tau, k'> dA with k'=2Re(fac q dw^2); h_uv=chi'/sin^2
    F=lambda u,v:2*(cp(v)/np.sin(v)**2)*(-2*(fac*Q(u,v)).imag)*np.sin(v)**4/np.sin(v)**2
    return integrate.dblquad(F,1.2,2.,0,l)[0]/4
om=-inner(-1j)   # omega(d_tau,k)=g(J d_tau,k)=-g(d_tau,Jk), Jk ~ -iq
dl=.5*integrate.quad(lambda u:2*Q(u,np.pi/2).real,0,l)[0]  # k_uu=2 q1; unit-speed since sin v=1
ok('双対 omega(d_tau,k)=%.8f, -dl(k)=%.8f'%(om,-dl),abs(om+dl)<1e-7)
# sign of h_tau: crossing geodesic going up, tilted right: dl_beta = 1/2 int h(b',b') >0 = cos(theta)
for th in(.5,1.2,2.4):
    # geodesic through (0,pi/2) with angle th from +u : v(s),u(s) solve  cos(angle)/sin v conserved: u'/sin^2 v = cos th
    s=np.linspace(-3,3,60001);  # v: cot v = - sinh(s) sin th  (dist r from gamma: sinh r= sinh s sin th)
    v=np.pi/2+np.arctan(np.sinh(s)*np.sin(th)); up=np.cos(th)*np.sin(v)**2; vp=np.gradient(v,s)
    val=.5*np.trapezoid(2*np.array([cp(a) for a in v])/np.sin(v)**2*up*vp,s)
    print('    ひねりの 1 次変化 %.5f  cos %.5f'%(val,np.cos(th)))
# 4. end of moduli: |dl|^2 ~ l/pi
v=sp.symbols('v'); print('   int sin^2 =',sp.integrate(sp.sin(v)**2,(v,0,sp.pi)))
# 5. annulus metric curvature -1 and core length
L,s=sp.symbols('L s',positive=True); rho=(sp.pi/L)**2/sp.sin(sp.pi*s/L)**2; u=sp.log(rho)/2
ok('円環の計量 K=-1',sp.simplify(-sp.diff(u,s,2)/rho+1)==0); ok('長さ 2pi^2/L',sp.simplify(2*sp.pi*sp.sqrt(rho.subs(s,L/2))-2*sp.pi**2/L)==0)
print('   尖点の極限',sp.limit(rho,L,sp.oo))
e=sp.symbols('e',positive=True);print('   sigma->',sp.limit(2*sp.pi/e*sp.asin(sp.tanh(e/2)),e,0))
# 6. schiffer
a,b=sp.symbols('a b')
# 7. pencil of cubics: number of singular members over GF(p)
import random; random.seed(5); P=32003; X1,Y1,S1=sp.symbols('X Y S')
mon=[(i,j) for i in range(4) for j in range(4-i)]
F=sum((random.randrange(P)+S1*random.randrange(P))*X1**i*Y1**j for i,j in mon)
Gb=sp.groebner([F,sp.diff(F,X1),sp.diff(F,Y1)],X1,Y1,S1,modulus=P,order='lex'); last=sp.Poly(Gb.exprs[-1],S1,modulus=P)
ok('一般の 3 次曲線の族の特異な曲線 %d 本'%last.degree(),last.degree()==12 and sp.gcd(last,last.diff()).degree()==0)
