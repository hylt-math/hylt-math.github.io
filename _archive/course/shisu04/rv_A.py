import numpy as np
# A_add(b): gamma_t endpoints and det
a,b=1.3-0.4j,-0.7+2j
R=lambda t: np.array([[np.cos(np.pi*t/2),-np.sin(np.pi*t/2)],[np.sin(np.pi*t/2),np.cos(np.pi*t/2)]])
g=lambda t: np.diag([a,1])@R(t)@np.diag([1,b])@np.linalg.inv(R(t))
assert np.allclose(g(0),np.diag([a,b])) and np.allclose(g(1),np.diag([a*b,1]))
assert all(abs(np.linalg.det(g(t))-a*b)<1e-12 for t in np.linspace(0,1,50))
# A_exc: winding of F=exp(2 pi i v), v smooth step -1/2..1/2 ; G(th)=F(-th)
th=np.linspace(-np.pi,np.pi,20001)
v=np.clip(th+0.5,0,1); v=v*v*(3-2*v)
F=np.exp(2j*np.pi*v); G=F[::-1]
w=lambda f: np.round(np.sum(np.angle(f[1:]/f[:-1]))/(2*np.pi))
print("wind F,G:",w(F),w(G))
# A_af(d): rank of (1-Pi+) e_{-1} Pi+ on truncated basis
K=30; idx=np.arange(-K,K+1)
def mult(n):
    M=np.zeros((len(idx),len(idx)))
    for j,k in enumerate(idx):
        if -K<=k+n<=K: M[list(idx).index(k+n),j]=1
    return M
Pp=np.diag((idx>=0).astype(float)); I=np.eye(len(idx))
print("rank e1:",np.linalg.matrix_rank((I-Pp)@mult(1)@Pp),"rank e-1:",np.linalg.matrix_rank((I-Pp)@mult(-1)@Pp))
# wave packet FT scaling: ||v_t||_{H^-1} -> 0 (n=1, chi gaussian-ish)
for t in [10,100,1000]:
    y=np.linspace(-1,1,200001); dy=y[1]-y[0]
    chi=np.where(abs(y*np.sqrt(t))<1,np.exp(-1/(1-(y*np.sqrt(t))**2+1e-300)),0)
    v=t**0.25*chi*np.exp(1j*t*y); v/=np.sqrt(np.sum(abs(v)**2)*dy)
    eta=np.fft.fftfreq(len(y),d=dy)*2*np.pi; vh=np.fft.fft(v)*dy
    print(t, np.sqrt(np.sum(abs(vh)**2/(1+eta**2))/np.sum(abs(vh)**2)))
