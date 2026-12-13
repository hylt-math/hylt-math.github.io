import numpy as np
rng=np.random.default_rng(0)
ok=True
def chk(name,c):
    global ok; ok&=bool(c); print(("OK " if c else "NG ")+name)
def kron(a,b): return np.kron(a,b)
def mu(s,t):
    p,q=s.shape[1],s.shape[0]; r,ss=t.shape[1],t.shape[0]
    top=np.hstack([kron(s,np.eye(r)), -kron(np.eye(q),t.conj().T)])
    bot=np.hstack([kron(np.eye(p),t), kron(s.conj().T,np.eye(ss))])
    return np.vstack([top,bot])
def nullity(M,tol=1e-9):
    sv=np.linalg.svd(M,compute_uv=False); return M.shape[1]-np.sum(sv>tol)
# B_cross with low-rank A,Q
for trial in range(5):
    p,q,r,s=rng.integers(1,5,4)
    A=rng.normal(size=(q,p))@np.diag(rng.integers(0,2,p)).astype(float)
    Q=rng.normal(size=(s,r))@np.diag(rng.integers(0,2,r)).astype(float)
    D=mu(A,Q)
    DD=D.conj().T@D
    n1=p*r
    chk("cross terms vanish",np.allclose(DD[:n1,n1:],0) and np.allclose(DD[n1:,:n1],0))
    kA,kQ,kAs,kQs=nullity(A),nullity(Q),nullity(A.T),nullity(Q.T)
    chk("ker dim",nullity(D)==kA*kQ+kAs*kQs)
    chk("coker dim",nullity(D.T)==kAs*kQ+kA*kQs)
    chk("index",D.shape[1]-D.shape[0]==(p-q)*(r-s))
# twistprod (ii): unitary phi conjugates mu; nonunitary generally not of that form
p=q=2; r=s=2
s0=rng.normal(size=(q,p))+1j*rng.normal(size=(q,p)); t0=rng.normal(size=(s,r))+1j*rng.normal(size=(s,r))
def unit(n):
    m=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); u,_=np.linalg.qr(m); return u
u0,u1=unit(p),unit(q)
Phi0=np.block([[kron(u0,np.eye(r)),np.zeros((p*r,q*s))],[np.zeros((q*s,p*r)),kron(u1,np.eye(s))]])
Phi1=np.block([[kron(u1,np.eye(r)),np.zeros((q*r,p*s))],[np.zeros((p*s,q*r)),kron(u0,np.eye(s))]])
chk("unitary phi transports mu",np.allclose(Phi1@mu(s0,t0)@np.linalg.inv(Phi0),mu(u1@s0@np.linalg.inv(u0),t0)))
f0=np.diag([2.0,1.0]); 
Phi0n=np.block([[kron(f0,np.eye(r)),np.zeros((p*r,q*s))],[np.zeros((q*s,p*r)),kron(np.eye(q),np.eye(s))]])
Phi1n=np.block([[kron(np.eye(q),np.eye(r)),np.zeros((q*r,p*s))],[np.zeros((p*s,q*r)),kron(f0,np.eye(s))]])
chk("nonunitary phi: naive transport fails",not np.allclose(Phi1n@mu(s0,t0)@np.linalg.inv(Phi0n),mu(s0@np.linalg.inv(f0),t0)))
# B_T2 truncated: modes -N..N
N=30; idx=list(range(-N,N+1)); n=len(idx)
A=np.zeros((n+1,n))  # target modes -N..N+1
for j,m in enumerate(idx):
    w=np.sqrt(1+m*m)
    if m>=0: A[j+1,j]=w
    else: A[j,j]=w
chk("T2 ker A=0",nullity(A)==0)
At=A.T; kers=np.linalg.svd(At)[2][-1]  # null vector of A^*
chk("T2 ker A* = e0 (target index of mode 0 is N)",nullity(At)==1 and abs(abs(kers[N])-1)<1e-9)
# B_Z2: characters of coker span{e0,e1}
chk("Z2 char at g",-((-1)**0+(-1)**1)==0)
# B_klein section s(t)=[t,e^{it/2}]: s(t+2pi) rep (t+2pi, -e^{it/2}) ~ (t, e^{it/2})
t=0.7; z=np.exp(1j*(t+2*np.pi)/2)
chk("klein section",np.isclose(-z,np.exp(1j*t/2)))
print("ALL OK" if ok else "SOME NG")
