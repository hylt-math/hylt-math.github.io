import numpy as np
from fractions import Fraction
# 1. L2 theorem seminorm indices
for n in range(1,30):
    j=0
    while 2**j<=n: j+=1
    k=n+2
    for i in range(j-1,-1,-1):
        k=2*k+4*n+4+2**i
    K=24*n*n+28*n+6
    assert k<12*n*n+12*n and 2*k+4*n+7<K, (n,k)
    # adjoint/comp chain in step 2: index of e^*-ebar term
    kk=k; idx1=2*(kk+n+1)+2*n+2+3  # adj(b) N=1,m=0 at order kk+n+1
    assert idx1==2*kk+4*n+7
print("kappa ok")
# 2. L2half index: |a^*|_{k'+n+1} <= |a|_{2(k'+n+1)+2n+2+ceil|mu|}
# 3. B_norm numeric: Op(a)u with a=g1(xi)+e^{ix}g1(xi+1)
def bump(t,a,b):
    t=np.asarray(t,float); out=np.zeros_like(t); m=(t>a)&(t<b)
    s=(t[m]-a)/(b-a); out[m]=np.exp(-1/(s*(1-s))); return out
xi=np.linspace(-3,3,6001); d=xi[1]-xi[0]
h=bump(xi,0.05,0.45)
uhat=h+bump(xi+1,0.05,0.45)
g1=lambda t: np.clip(bump(t,-0.25,0.75)/bump(np.array([0.25]),-0.25,0.75)[0]*0+ ( (t>=-0.24)&(t<=0.74)),0,1)
x=np.linspace(-40,40,801)
def Op(x0):
    a=g1(xi)+np.exp(1j*x0)*g1(xi+1)
    return np.sum(np.exp(1j*x0*xi)*a*uhat)*d/(2*np.pi)
Ou=np.array([Op(t) for t in x])
Fh=np.array([np.sum(np.exp(1j*t*xi)*h)*d/(2*np.pi) for t in x])
print("Op(a)u vs 2F^-1h max diff", np.max(np.abs(Ou-2*Fh)))
print("ratio norms^2 (Plancherel)", np.sum(np.abs(2*h)**2)/np.sum(np.abs(uhat)**2))
