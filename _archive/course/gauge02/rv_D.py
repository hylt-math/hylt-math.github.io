# 査読 R-D の独立検算（python3 -I rv_D.py）
import itertools, numpy as np
from fractions import Fraction as F
ok=True
def chk(c,msg):
    global ok
    print(('OK  ' if c else 'NG  ')+msg); ok=ok and c
# Hodge star on 2-forms for metric G (4x4 SPD), orientation e1..e4
pairs=[(i,j) for i in range(4) for j in range(i+1,4)]
def star(G):
    Gi=np.linalg.inv(G); vol=np.sqrt(np.linalg.det(G))
    S=np.zeros((6,6))
    for a,(i,j) in enumerate(pairs):
        # raise indices: (dx^i∧dx^j)^{kl} = Gi[i,k]Gi[j,l]-Gi[i,l]Gi[j,k]
        for b,(k,l) in enumerate(pairs):
            pass
    # star(alpha)_{mn} = 1/2 * vol * eps_{klmn} alpha^{kl}
    for a,(i,j) in enumerate(pairs):
        up=np.zeros((4,4))
        for k in range(4):
            for l in range(4):
                up[k,l]=Gi[i,k]*Gi[j,l]-Gi[i,l]*Gi[j,k]
        out=np.zeros((4,4))
        for perm in itertools.permutations(range(4)):
            k,l,m,n=perm
            sgn=np.linalg.det(np.eye(4)[list(perm)])
            out[m,n]+=0.5*vol*sgn*up[k,l]
        for b,(m,n) in enumerate(pairs): S[b,a]=out[m,n]
    return S
def inner(G,x,y):
    # <x,y> = 1/2 x_{ij} y^{ij}
    Gi=np.linalg.inv(G)
    X=np.zeros((4,4));Y=np.zeros((4,4))
    for a,(i,j) in enumerate(pairs):
        X[i,j]=x[a];X[j,i]=-x[a];Y[i,j]=y[a];Y[j,i]=-y[a]
    return 0.5*np.einsum('ij,ik,jl,kl',X,Gi,Gi,Y)
def hat(x):
    X=np.zeros((4,4))
    for a,(i,j) in enumerate(pairs): X[i,j]=x[a];X[j,i]=-x[a]
    return -X  # g=delta: hat matrix = -(omega(e_i,e_j))  as in partD
rng=np.random.default_rng(1)
S0=star(np.eye(4))
w,V=np.linalg.eigh(S0)
Pp=V[:,w>0];Pm=V[:,w<0]
for trial in range(5):
    kap=Pp@rng.normal(size=3); eta=Pm@rng.normal(size=3)
    K=hat(kap);E=hat(eta);M=K@E
    c1=np.allclose(K@E,E@K) and np.allclose(M,M.T)
    nk=inner(np.eye(4),kap,kap); ne=inner(np.eye(4),eta,eta)
    c2=np.allclose(K@K,-0.5*nk*np.eye(4))
    h=1e-6
    def G(s):
        A=np.eye(4)+s*M+0.5*s*s*M@M  # e^{sM} to 2nd order
        return A.T@A
    dS=(star(G(h))-star(G(-h)))/(2*h)
    val=inner(np.eye(4),dS@kap,eta)
    chk(c1 and c2 and abs(val+2*nk*ne)<1e-5*max(1,nk*ne), f'[1] 補題 D:lem:conf：<dot*κ,η> = -2|κ|^2|η|^2（{val:.6f} vs {-2*nk*ne:.6f}）')
# D_lattice(d): pairs with e^2=-2 in -I_n
for n in range(2,6):
    cnt=sum(1 for x in itertools.product(range(-2,3),repeat=n) if sum(t*t for t in x)==2)
    chk(cnt//2==n*(n-1), f'[2] -I_{n}: e^2=-2 の組 = {cnt//2} = n(n-1)')
# K3#CP2bar vs 3CP2#20CP2bar
bp,bm=3,19+1; chk((bp+bm,bp-bm)==(23,-17) and (3+20,3-20)==(23,-17),'[3] 階数 23、σ=-17')
# connected sum dimension
for bp1 in range(0,4):
    for bp2 in range(0,4):
        for k1 in range(0,3):
            for k2 in range(0,3):
                d=lambda k,b:8*k-3*(1+b)
                assert d(k1+k2,bp1+bp2)==d(k1,bp1)+d(k2,bp2)+3
chk(True,'[4] d_X(k1+k2)=d1+d2+3')
# p1 form: degree-2 part of det(I+B) for skew B with tr B=0 is -1/2 tr(B^2)
for t in range(3):
    A=rng.normal(size=(4,4));B=A-A.T
    s=sum(np.linalg.det(np.eye(4)+e*B) for e in []) if False else None
    # coefficient of e^2 in det(I+eB): numeric
    es=[0.0,1e-3,-1e-3]
    f=[np.linalg.det(np.eye(4)+e*B) for e in es]
    c=(f[1]+f[2]-2*f[0])/(2*1e-6)
    chk(abs(c-(-0.5*np.trace(B@B)))<1e-4*abs(np.trace(B@B)),'[5] det(I+B) の 2 次 = -1/2 tr(B^2)')
# orientation: (d_t,v1..v4) vs (v1..v4,d_t) same sign
P=np.eye(5)[[4,0,1,2,3]]; chk(round(np.linalg.det(P))==1,'[6] ∂_t を先頭へ移す置換は偶')
print('ALL OK' if ok else 'SOME NG')
