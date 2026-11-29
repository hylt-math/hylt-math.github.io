import numpy as np, itertools
v=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/np.sqrt(3)
N=1200
th=np.linspace(1e-4,np.pi-1e-4,N); ph=np.linspace(0,2*np.pi,2*N,endpoint=False)
T,P=np.meshgrid(th,ph,indexing='ij')
X=np.stack([np.sin(T)*np.cos(P),np.sin(T)*np.sin(P),np.cos(T)],-1)
t=X@v.T
def bump(s):
    out=np.zeros_like(s); m=s>0.05; out[m]=np.exp(-1/(s[m]-0.05)); return out
phi=bump(t); rho=phi/phi.sum(-1,keepdims=True)
dth=th[1]-th[0]; dph=ph[1]-ph[0]
gT=np.gradient(rho,dth,axis=0); gP=(np.roll(rho,-1,1)-np.roll(rho,1,1))/(2*dph)
def alt(c,idx):
    # alternating extension of c on sorted triples
    if len(set(idx))<3: return 0
    s=sorted(idx); perm=[idx.index(x) for x in s]
    sign=np.linalg.det(np.eye(3)[perm])
    return sign*c.get(tuple(s),0)
for c in [{(1,2,3):1},{(0,1,2):1}]:
    I=np.argmax(t,-1)
    form=np.zeros(T.shape)
    for i in range(4):
        mask=I==i
        f=np.zeros(T.shape)
        for l in range(4):
            for m in range(4):
                a=alt(c,(l,m,i))
                if a: f+=a*(gT[...,l]*gP[...,m]-gP[...,l]*gT[...,m])
        form[mask]=f[mask]
    print(c, form.sum()*dth*dph)
