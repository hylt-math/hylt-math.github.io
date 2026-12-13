import numpy as np, itertools
from fractions import Fraction
rng=np.random.default_rng(1); ok=True
def chk(n,c):
    global ok; ok&=bool(c); print(("OK " if c else "NG ")+n)
def perm_sign(p):
    p=list(p); s=1
    for i in range(len(p)):
        while p[i]!=i:
            j=p[i]; p[i],p[j]=p[j],p[i]; s=-s
    return s
# 1. RR orientation: coords order (x1,y1,...,xm,ym ; a1,b1,...) ; Omega_X = prod dx_j da_j dy_j db_j
for m in (1,2,3):
    # index: x_j=4j, y_j=4j+1, a_j=4j+2, b_j=4j+3 ; reference order prod(dx dy) prod(da db)
    ref=[v for j in range(m) for v in (4*j,4*j+1)]+[v for j in range(m) for v in (4*j+2,4*j+3)]
    om=[v for j in range(m) for v in (4*j,4*j+2,4*j+1,4*j+3)]
    pos={v:i for i,v in enumerate(ref)}
    chk(f"RR orientation m={m}", perm_sign([pos[v] for v in om])==(-1)**m)
# J: u=(-b+ia)/2 -> (Re u, Im u) = (-b/2, a/2): det wrt (a,b)
M=np.array([[0,-0.5],[0.5,0]]); chk("dRe u ^ dIm u = 1/4 da^db", abs(np.linalg.det(M)-0.25)<1e-12)
# 2. Todd identity
for x in (0.3,-0.7,1.9):
    lhs=(x/(1-np.exp(-x)))*(-x/(1-np.exp(x)))*np.exp(x)*((1-np.exp(-x))/x)
    chk(f"Td identity x={x}", abs(lhs-x/(1-np.exp(-x)))<1e-12)
    chk(f"(1-e^x)/x=-e^x/Td x={x}", abs((1-np.exp(x))/x + np.exp(x)*(1-np.exp(-x))/x)<1e-12)
# 3. Toeplitz ch integral, orientation dtheta^dxi
th=np.linspace(0,2*np.pi,4001)[:-1]; dth=2*np.pi/4000
xi=np.linspace(-1,1,4001); dxi=xi[1]-xi[0]
def chi_p(x): # derivative of smooth step: use normalized bump
    b=np.where(np.abs(x)<1,np.exp(-1/(1-x**2+1e-300)),0.0); return b
cp=chi_p(xi); cp/=cp.sum()*dxi
for a,b in ((1,0),(2,-1),(-3,2)):
    fl=1j*a*np.ones_like(th); gl=1j*b*np.ones_like(th)  # f'/f, g'/g
    val=-(1j/(2*np.pi))*(cp.sum()*dxi)*((fl-gl).sum()*dth)
    chk(f"Toeplitz int ch a={a} b={b}", abs(val-(a-b))<1e-9)
# 4. thomch matrices
def mu(s,t):
    p,q=s.shape[1],s.shape[0]; r,ss=t.shape[1],t.shape[0]
    top=np.hstack([np.kron(s,np.eye(r)),-np.kron(np.eye(q),t.conj().T)])
    bot=np.hstack([np.kron(np.eye(p),t),np.kron(s.conj().T,np.eye(ss))])
    return np.vstack([top,bot])
def unit(n):
    Q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))); return Q
for n1,n2 in ((2,3),(3,2)):
    s=rng.normal(size=(n1,n1))+1j*rng.normal(size=(n1,n1)); t=rng.normal(size=(n2,n2))+1j*rng.normal(size=(n2,n2))
    A=mu(s,0*t); B=mu(0*s,t); H=lambda M:M.conj().T
    chk("cross A*B+B*A=0",np.allclose(H(A)@B+H(B)@A,0)); chk("cross AB*+BA*=0",np.allclose(A@H(B)+B@H(A),0))
    chk("A+B=mu",np.allclose(A+B,mu(s,t)))
    J=B@H(A); chk("J*=-J",np.allclose(H(J),-J))
    su,tu=unit(n1),unit(n2); A=mu(su,0*tu); B=mu(0*su,tu); J=B@H(A)
    for c in (0.2,1.1):
        mp=np.cos(c)*A+np.sin(c)*B
        chk(f"J mu' c={c}",np.allclose(J@mp,np.cos(c)*B-np.sin(c)*A))
# 5. TV jacobian: coords (x,y,eta,xi)->(x,y,eta,xi'), xi'=xi+L(x,y)eta ; check det=1 numerically
n,k=2,3
def Phi(z):
    x,y,eta,xi=z[:n],z[n:n+k],z[n+k:n+2*k],z[n+2*k:]
    L=np.array([[np.sin(x[0]+y[a])*(j+1)+y[a]**2 for a in range(k)] for j in range(n)])
    return np.concatenate([x,y,eta,xi+L@eta])
z0=rng.normal(size=2*n+2*k); h=1e-6
Jm=np.array([(Phi(z0+h*e)-Phi(z0-h*e))/(2*h) for e in np.eye(2*n+2*k)]).T
chk("TV Jacobian det 1",abs(np.linalg.det(Jm)-1)<1e-6)
# 6. sign bookkeeping
for nn in range(0,5):
    for N in range(max(nn,1),9):
        q=N-nn; chk(f"(-1)^(N+q)=(-1)^n n={nn},N={N}",(-1)**(N+q)==(-1)**nn) if (nn,N) in ((0,1),(1,2),(2,5),(3,7),(4,8)) else None
print("ALL OK" if ok else "SOME NG")
