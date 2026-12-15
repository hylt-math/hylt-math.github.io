import numpy as np
rng=np.random.default_rng(1)
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Zm=np.array([[1,0],[0,-1]],complex);I=np.eye(2)
k=lambda *a: (lambda r: r)(np.kron(np.kron(a[0],a[1]),a[2]) if len(a)==3 else np.kron(a[0],a[1]))
g=[np.kron(X,I),np.kron(Y,I),np.kron(Zm,X),np.kron(Zm,Y)]
c=[1j*m for m in g]; n=4
for a in range(n):
    for b in range(n):
        assert np.allclose(c[a]@c[b]+c[b]@c[a],-2*(a==b)*np.eye(4))
cv=lambda v: sum(v[a]*c[a] for a in range(n))
sig=rng.normal(size=(n,n,n)); sig=(sig+sig.transpose(0,2,1))/2   # sigma_{abc} sym in b,c
L1=sum(sig[b,a,cc]*c[a]@c[b]@c[cc] for a in range(n) for b in range(n) for cc in range(n))
gk=np.array([sum(sig[b,a,a] for a in range(n)) for b in range(n)])  # = 2 grad k
dS=np.array([sum(sig[a,a,cc] for a in range(n)) for cc in range(n)])
assert np.allclose(L1, cv(gk)-2*cv(dS))
L2=sum(sig[cc,a,b]*c[a]@c[b]@c[cc] for a in range(n) for b in range(n) for cc in range(n))
assert np.allclose(L2,-cv(gk))
S1=rng.normal(size=(n,n));S1=S1+S1.T;S2=rng.normal(size=(n,n));S2=S2+S2.T
lhs=sum(cv(S1[:,a])@cv(S2[:,a]) for a in range(n)); P=S1@S2
assert np.allclose(lhs,sum(P[b,cc]*c[b]@c[cc] for b in range(n) for cc in range(n)))
assert np.allclose(sum(c[a]@cv(S1[:,a]) for a in range(n)),-np.trace(S1)*np.eye(4))
# rho(A)=1/4 sum <Ae_a,e_b> c_a c_b satisfies [rho(A),c(v)]=c(Av)
A=rng.normal(size=(n,n));A=A-A.T
rho=0.25*sum(A[b,a]*c[a]@c[b] for a in range(n) for b in range(n))
v=rng.normal(size=n); assert np.allclose(rho@cv(v)-cv(v)@rho, cv(A@v))
# Riesz identity check (scalar): (z-a)^{-1}=1/z+a/z^2+a^2/(z^2(z-a))
z,a_=1.3+0.2j,0.7; assert abs(1/(z-a_)-(1/z+a_/z**2+a_**2/(z**2*(z-a_))))<1e-12
# kappa
kap=-1j/(2*np.pi); assert abs((-2j)/(4*np.pi)-kap)<1e-15 and abs(1/(2j*np.pi)-kap)<1e-15
print("rv_D ALL OK")
