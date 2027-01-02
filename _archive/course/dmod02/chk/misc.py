import random, mpmath as mp, sympy as sp
# det b-function numerically at rational points
x=sp.symbols('x1:5'); s=sp.Rational(7,3)
f=x[0]*x[3]-x[1]*x[2]
e=sp.diff(f**(s+1),x[0],x[3])-sp.diff(f**(s+1),x[1],x[2])
pt={x[0]:3,x[1]:1,x[2]:2,x[3]:5}
print('det',sp.N(e.subs(pt)-((s+1)*(s+2)*f**s).subs(pt)))
# Bessel integral: int e^{t/2(z-1/z)} z^{-nu-1} dz with integer nu on circle -> 2 pi i J_nu ; check ODE for operator
t=1.7;nu=2
I=lambda t:mp.quad(lambda a:mp.exp(1j*t*mp.sin(a)-1j*nu*a),[0,2*mp.pi])
print('bessel',abs(I(t)-2*mp.pi*mp.besselj(nu,t)), abs(t**2*mp.diff(I,t,2)+t*mp.diff(I,t)+(t**2-nu**2)*I(t)))
# Airy
# x+^s residues etc: |x|^{2s} vs exp(-x^2)
n=3
for s_ in (0.3,-0.4): print('gauss',mp.quad(lambda r:r**(2*s_+n-1)*mp.exp(-r*r),[0,mp.inf])*2*mp.pi**(n/2)/mp.gamma(n/2)-mp.pi**(n/2)*mp.gamma(s_+n/2)/mp.gamma(n/2))
# irregular index: x^2 g' + g = h on C{x}: formal sol of h=x
c=[0]*8
for k in range(1,8): c[k]=(1 if k==1 else 0)-(k-1)*c[k-1]
print('formal',c[1:],[(-1)**k*sp.factorial(k) for k in range(7)])
# q_+ : relations for d_z(z^{k+1} delta(x-z^2)): check via pairing with test function phi(x): <e_k,phi>=int z^k phi(z^2)dz
phi=lambda x:mp.exp(-x)*(1+x)
for k in (0,2,4):
    a=lambda g,k:mp.quad(lambda z:z**k*g(z*z),[-mp.inf,mp.inf])
    print('q+',-a(lambda y:mp.diff(phi,y),k+2)-(k+1)/2*a(phi,k))
# monodromy conj.: phi(t) identity
import numpy as np, scipy.linalg as L
u=np.random.rand(2,3);v=np.random.rand(3,2)*.1
ph=lambda A:sum(((-2j*np.pi)**(k))*np.linalg.matrix_power(A,k-1)/float(sp.factorial(k)) for k in range(1,60))
print('QS',np.abs(np.eye(3)+v@ph(u@v)@u-L.expm(-2j*np.pi*v@u)).max())
