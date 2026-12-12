# Reviewer A numeric checks for partA/solA (numpy, fractions only)
import numpy as np
from fractions import Fraction
from math import factorial
from itertools import product
rng=np.random.default_rng(0)
def jp(x): return np.sqrt(1+np.sum(np.atleast_2d(x)**2,axis=-1))
# 1. A_resolv(a): int e^{-ix xi} e^{-|x|} dx = 2/(1+xi^2)
x=np.linspace(-60,60,600001); dx=x[1]-x[0]
for xi in [0,0.5,2.0]:
    v=np.trapezoid(np.exp(-1j*x*xi)*np.exp(-abs(x)),x)
    assert abs(v-2/(1+xi**2))<1e-6,(xi,v)
# 2. A_sign(a)
eps=0.3
for xi in [0.4,-1.5]:
    v=np.trapezoid(np.exp(-1j*x*xi)*np.exp(-eps*abs(x))*np.sign(x),x)
    assert abs(v-(-2j*xi/(eps**2+xi**2)))<1e-4,(xi,v)
# 3. Gauss lemma n=1
for e in [0.7,2.0]:
    for xi in [0,1.3]:
        v=np.trapezoid(np.exp(-1j*x*xi)*np.exp(-e*x**2/2),x)
        assert abs(v-np.sqrt(2*np.pi/e)*np.exp(-xi**2/(2*e)))<1e-8
# 4. Peetre <xi+eta>^s <= 2^{|s|/2}<xi>^s<eta>^{|s|}, random n=3
for _ in range(20000):
    s=rng.uniform(-5,5); a=rng.normal(size=3)*rng.exponential(5); b=rng.normal(size=3)*rng.exponential(5)
    assert jp(a+b)[0]**s <= 2**(abs(s)/2)*jp(a)[0]**s*jp(b)[0]**abs(s)*(1+1e-12)
# 5. A_peetre(b): sup <xi+eta>^2/(<xi>^2<eta>^2) = 4/3 (n=2 random + aligned)
best=0
for _ in range(200000):
    a=rng.normal(size=2)*rng.exponential(1); b=rng.normal(size=2)*rng.exponential(1)
    best=max(best,(1+np.sum((a+b)**2))/((1+a@a)*(1+b@b)))
assert best<=4/3+1e-12
xi=np.array([np.sqrt(0.5),0]); assert abs((1+4*0.5)/(1.5**2)-4/3)<1e-15
# 6. ||delta||_{-1}^2 = 1/2 (n=1)
t=np.linspace(-2e4,2e4,4000001); assert abs(np.trapezoid(1/(1+t**2),t)/(2*np.pi)-0.5)<1e-4
# 7. A_delta(b): e^{-|x|} in H^s iff s<3/2: integrand 4<xi>^{2s-4}, check exponent
# (analytic; tail ~ |xi|^{2s-4}, integrable iff 2s-4<-1)
# 8. jpint(a): <x>^{2k} = sum c_{k,a} x^{2a}, c = k!/((k-|a|)! a!)
for n in [1,2,3]:
    for k in range(0,5):
        for _ in range(5):
            xs=[Fraction(int(rng.integers(-5,6)),int(rng.integers(1,4))) for _ in range(n)]
            lhs=(1+sum(v*v for v in xs))**k
            rhs=0
            for al in product(range(k+1),repeat=n):
                if sum(al)<=k:
                    c=Fraction(factorial(k),factorial(k-sum(al)))
                    for aj in al: c/=factorial(aj)
                    assert c.denominator==1 and c>=1
                    term=c
                    for v,aj in zip(xs,al): term*=v**(2*aj)
                    rhs+=term
            assert lhs==rhs
# 9. fourierseries: n=1, u bump in (-pi,pi); compare ||u||_s (R) with (2pi)^{1/2}||a_u||_{H^s(T)}
X=np.linspace(-np.pi,np.pi,20001); 
def bump(X): 
    y=np.zeros_like(X); m=abs(X)<2.5; y[m]=np.exp(-1/(1-(X[m]/2.5)**2)); return y*(1+0.3*X)
U=bump(X)
def uhat(xi): return np.array([np.trapezoid(np.exp(-1j*X*z)*U,X) for z in np.atleast_1d(xi)])
xi=np.linspace(-200,200,40001); H=uhat(xi)
m=np.arange(-200,201); a=uhat(m)/(2*np.pi)
for s in [0,0.5,1,2,-1]:
    nR=np.sqrt(np.trapezoid((1+xi**2)**s*abs(H)**2,xi)/(2*np.pi))
    nT=np.sqrt(2*np.pi)*np.sqrt(np.sum((1+m**2.0)**s*abs(a)**2))
    r=nR/nT
    if s in (0,1,2): assert abs(r-1)<1e-6,(s,r)   # equality for integer s>=0
    assert 0.5<r<2,(s,r)
# 10. interpolation sanity
for _ in range(2000):
    r,s=sorted(rng.uniform(-3,3,2)); th=rng.uniform(); tt=th*r+(1-th)*s
    w=rng.exponential(size=50); z=rng.normal(size=50)*5
    N=lambda q: np.sqrt(np.sum((1+z**2)**q*w))
    assert N(tt)<=N(r)**th*N(s)**(1-th)*(1+1e-12)
print("rv_A: all checks passed")
