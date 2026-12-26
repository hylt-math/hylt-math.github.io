# P^2, F=x^3+y^3+z^3, Veronese m=2: solve for a quadratic Poisson structure on Sym^2 C^3 by Newton/LM, round, verify exactly, print brackets
import numpy as np, sympy as sp, itertools
x=sp.symbols('x0:3'); F=x[0]**3+x[1]**3+x[2]**3
def xb(f,g):
    fx=[sp.diff(f,t) for t in x]; gx=[sp.diff(g,t) for t in x]; Fx=[sp.diff(F,t) for t in x]
    return sp.expand(sum((fx[i]*gx[j]-fx[j]*gx[i])*Fx[k] for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]))
idx=[(0,0),(1,1),(2,2),(1,2),(0,2),(0,1)]; names=['a1','a2','a3','b1','b2','b3']
Y=sp.symbols(' '.join(names)); mon=[x[i]*x[j] for i,j in idx]
quad=list(itertools.combinations_with_replacement(range(6),2)); K=len(quad)
deg4={}
for k,(i,j) in enumerate(quad): deg4.setdefault(sp.expand(mon[i]*mon[j]),[]).append(k)
I2=[]
for m,ks in deg4.items():
    for k in ks[1:]:
        v=np.zeros(K); v[ks[0]]=-1; v[k]=1; I2.append(v)
I2=np.array(I2); assert len(I2)==6
pairs=list(itertools.combinations(range(6),2))
B0=np.zeros((6,6,K))
for a,b in pairs:
    p=sp.Poly(xb(mon[a],mon[b]),*x)
    for mm,c in p.terms():
        ks=deg4[x[0]**mm[0]*x[1]**mm[1]*x[2]**mm[2]]; B0[a,b,ks]+=float(c)/len(ks)
    B0[b,a]=-B0[a,b]
cub=list(itertools.combinations_with_replacement(range(6),3)); cid={c:i for i,c in enumerate(cub)}
# derivative structure: {y_a, y_c y_d}
M=np.zeros((6,K,K,len(cub))) # a dummy; build G linear in B: G[a,k,t]=sum_{b,kp} B[a,b,kp]*S[b,kp,k,t]
S=np.zeros((6,K,K,len(cub)))
for k,(c,d) in enumerate(quad):
    for kp,q in enumerate(quad):
        S[c,kp,k,cid[tuple(sorted(q+(d,)))]]+=1; S[d,kp,k,cid[tuple(sorted(q+(c,)))]]+=1
def Jac(B):
    G=np.einsum('abq,bqkt->akt',B,S); X=np.einsum('bck,akt->abct',B,G)
    return X+X.transpose(2,0,1,3)+X.transpose(1,2,0,3)
def pol(B,C): return Jac(B+C)-Jac(B)-Jac(C)
basis=[]
for a,b in pairs:
    for v in I2:
        E=np.zeros((6,6,K)); E[a,b]=v; E[b,a]=-v; basis.append(E)
basis=np.array(basis); tr=list(itertools.combinations(range(6),3))
vec=lambda J: np.array([J[t] for t in tr]).ravel()
rng=np.random.default_rng(0)
for trial in range(6):
    e=rng.normal(size=90)*3; lam=1.
    B=B0+np.tensordot(e,basis,1); R=vec(Jac(B))
    for it in range(80):
        Jm=np.array([vec(pol(B,E)) for E in basis]).T
        A=Jm.T@Jm; g=Jm.T@R
        while True:
            s=np.linalg.solve(A+lam*np.eye(90),-g); B2=B0+np.tensordot(e+s,basis,1); R2=vec(Jac(B2))
            if R2@R2<R@R or lam>1e12: break
            lam*=4
        e,B,R=e+s,B2,R2; lam=max(lam/5,1e-12)
        if R@R<1e-24: break
    print(trial,it,np.sqrt(R@R))
    if R@R<1e-20: break
br={}
for a,b in pairs:
    ex=sum(sp.nsimplify(round(B[a,b,k]*12)/12)*Y[quad[k][0]]*Y[quad[k][1]] for k in range(K) if abs(B[a,b,k])>1e-8)
    br[a,b]=ex; print('{%s,%s} ='%(names[a],names[b]),sp.factor(ex))
def yb(f,g): return sum(br[a,b]*(sp.diff(f,Y[a])*sp.diff(g,Y[b])-sp.diff(f,Y[b])*sp.diff(g,Y[a])) for a,b in pairs)
print('exact Jacobi:',all(sp.expand(yb(Y[a],yb(Y[b],Y[c]))+yb(Y[b],yb(Y[c],Y[a]))+yb(Y[c],yb(Y[a],Y[b])))==0 for a,b,c in tr))
sub=dict(zip(Y,mon)); print('restricts:',all(sp.expand(sp.sympify(br[a,b]).subs(sub,simultaneous=True)-xb(mon[a],mon[b]))==0 for a,b in pairs))
