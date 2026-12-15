import numpy as np
from fractions import Fraction as F
ok=True
# <k-1>^2 <= 3<k>^2
for k in range(-200,201):
    ok&= 1+(k-1)**2 <= 3*(1+k*k)
# |a|<=1/2, k!=0: <k>^2/(k+a)^2 <= 8 ; |a|<=1: <k>^2 <= 3((k+a)^2+1)
for a in np.linspace(-0.5,0.5,1001):
    for k in range(-50,51):
        if k: ok&= (1+k*k) <= 8*(k+a)**2+1e-12
for a in np.linspace(-1,1,1001):
    for k in range(-50,51):
        ok&= (1+k*k) <= 3*((k+a)**2+1)+1e-12
# Toeplitz division: g with g(w)=0 -> u, (z-w)u=g
rng=np.random.default_rng(0); w=0.3+0.4j; M=400
g=rng.normal(size=M)+1j*rng.normal(size=M); g*=0.8**np.arange(M)
g[0]-= np.sum(g*w**np.arange(M))  # make g(w)=0
u=np.array([sum(g[j]*w**(j-k-1) for j in range(k+1,M)) for k in range(M)])
gg=np.concatenate([[0],u[:-1]])-w*u
ok&= np.allclose(gg,g)
# rotation: sup_k |e^{ikb}-1| >= sqrt2 for 0<b<=pi
for b in np.linspace(1e-3,np.pi,2000):
    K=int(np.ceil(np.pi/b))+2
    ok&= max(abs(np.exp(1j*k*b)-1) for k in range(1,K+1))>=np.sqrt(2)-1e-12
# torus: e_{-m,-n} dbar_b e_{mn} = dbar_{b+(m,n)} eigenvalue check
for m in range(-3,4):
  for n in range(-3,4):
    s,t=0.2,-0.7
    lam=lambda M,N,s,t: np.pi*1j*((M+s)+1j*(N+t))
    ok&= np.isclose(lam(m+1,n+2,s,t), lam(1,2,s+m,t+n))
print("ALL OK" if ok else "FAIL")
