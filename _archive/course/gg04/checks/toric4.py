# HH of toric log symplectic, any residues: Cech weight computation vs stratum formula
import itertools,random,sys,numpy as np
from fractions import Fraction as F
from linalg import rank,P
import sympy as sp
def md(x): x=F(x); return x.numerator*pow(x.denominator,P-2,P)%P
def fan_proj(n):
    r=[tuple(int(i==j) for j in range(n)) for i in range(n)]+[tuple([-1]*n)]
    cones=[tuple(i for i in range(n+1) if i!=k) for k in range(n+1)]
    return r,cones
def product(fs):
    N=sum(len(f[0][0]) for f in fs); rays=[];cov=[];off=0;o=0
    for r,c in fs:
        n=len(r[0]); rays+= [tuple([0]*off+list(v)+[0]*(N-off-n)) for v in r]
        cov.append([tuple(i+o for i in cc) for cc in c]); off+=n;o+=len(r)
    return rays,cov
def subs(n): return [s for b in range(n+1) for s in itertools.combinations(range(n),b)]
def wedge_mat(v,n):
    S=subs(n);ix={s:i for i,s in enumerate(S)};M=np.zeros((len(S),len(S)),dtype=np.int64)
    for s in S:
        for i in range(n):
            if v[i] and i not in s:
                t=tuple(sorted(s+(i,)));M[ix[t],ix[s]]=(M[ix[t],ix[s]]+(-1)**t.index(i)*v[i])%P
    return M
def solve_lin(rows,rhs):
    A=sp.Matrix(rows);b=sp.Matrix(rhs)
    try: s=A.gauss_jordan_solve(b)
    except Exception: return None
    return s
class T:
    def __init__(s,fs):
        s.fs=fs;s.rays,s.cov=product(fs);s.n=len(s.rays[0])
        s.maxc=[tuple(sorted(sum(c,()))) for c in itertools.product(*s.cov)]
        s.cones=sorted({t for m in s.maxc for k in range(len(m)+1) for t in itertools.combinations(m,k)},key=lambda t:(len(t),t))
        s.S=subs(s.n)
        # open sets: product of nonempty subsets of each cover
        s.opens=[]
        for I in itertools.product(*[[J for k in range(1,len(c)+1) for J in itertools.combinations(range(len(c)),k)] for c in s.cov]):
            cone=[]
            for J,c in zip(I,s.cov): cone+=list(set.intersection(*[set(c[j]) for j in J]))
            s.opens.append((I,tuple(sorted(cone))))
        s.oix={o[0]:k for k,o in enumerate(s.opens)}
        s.um=[wedge_mat([x%P for x in u],s.n) for u in s.rays]
        s.cache={}
    def basis(s,rs):  # basis of omega_W ^ Lambda N, columns
        if rs not in s.cache:
            M=np.eye(len(s.S),dtype=np.int64)
            for i in rs: M=s.um[i]@M%P
            # independent columns
            cols=[];cur=np.zeros((len(s.S),0),dtype=np.int64)
            for j in range(M.shape[1]):
                if M[:,j].any():
                    t=np.hstack([cur,M[:,j:j+1]])
                    if rank(t)>cur.shape[1]: cur=t
            s.cache[rs]=cur
        return s.cache[rs]
    def weight(s,chi,a,v):
        c=[sum(x*y for x,y in zip(chi,u))+ai for u,ai in zip(s.rays,a)]
        # generators: (open, basis vec); graded by cech deg + b
        blocks=[]
        for I,cone in s.opens:
            if any(c[i]<-1 for i in cone): blocks.append(None);continue
            blocks.append(s.basis(tuple(i for i in cone if c[i]==-1)))
        L=len(s.S);deg=np.array([len(x) for x in s.S])
        # embed in full space opens x Lambda ; compute rank of D restricted, graded
        vm=wedge_mat(v,s.n)
        g={} 
        for k,(I,cone) in enumerate(s.opens):
            B=blocks[k]
            if B is None: continue
            p=sum(len(J)-1 for J in I)
            for j in range(B.shape[1]):
                b=deg[np.nonzero(B[:,j])[0][0]]; g.setdefault(p+b,[]).append((k,p,B[:,j]))
        dims={d:len(x) for d,x in g.items()};rk={}
        for d,gens in g.items():
            rows={}
            M=[]
            for (k,p,vec) in gens:
                out={k:((-1)**p*(vm@vec))%P}
                I=s.opens[k][0];sg=1
                for a_,J in enumerate(I):
                    for j in range(len(s.cov[a_])):
                        if j in J: continue
                        J2=tuple(sorted(J+(j,)));I2=I[:a_]+(J2,)+I[a_+1:]
                        k2=s.oix[I2]; out[k2]=(out.get(k2,0)+sg*(-1)**J2.index(j)*vec)%P
                    sg*=(-1)**(len(J)-1)
                M.append(out)
            keys=sorted({k for o in M for k in o});kp={k:i for i,k in enumerate(keys)}
            X=np.zeros((len(M),len(keys)*L),dtype=np.int64)
            for i,o in enumerate(M):
                for k,w in o.items(): X[i,kp[k]*L:(kp[k]+1)*L]=w
            X=X[:,X.any(axis=0)]
            rk[d]=rank(X)
        N=2*s.n+1
        return [dims.get(d,0)-rk.get(d,0)-rk.get(d-1,0) for d in range(N)]
    def direct(s,A,a,rho,box):
        n=s.n;tot=[0]*(2*n+1);As=sp.Matrix(A)
        rho=[F(x) for x in rho]
        for chi in itertools.product(range(-box,box+1),repeat=n):
            x=[F(c)+r for c,r in zip(chi,rho)]
            v=[sum(A[i][j]*x[j] for j in range(n)) for i in range(n)]
            c=[sum(p*q for p,q in zip(chi,u))+ai for u,ai in zip(s.rays,a)]
            Z=[i for i in range(len(c)) if c[i]==-1]
            ok=False
            for t in s.cones:
                if set(t)<=set(Z):
                    if not any(v): ok=True;break
                    if t:
                        U=[s.rays[i] for i in t]
                        M=np.array([[md(y) for y in u] for u in U]+[[md(y) for y in v]])
                        if rank(M)==len(t): ok=True;break
            if not ok: continue
            h=s.weight(chi,a,[md(y) for y in v]); tot=[p+q for p,q in zip(tot,h)]
        return tot
    def formula(s,A,a,rho):
        n=s.n;W=sp.Matrix(A).inv()  # omega, x with Ax=sum y u  -> x=W u y
        rho=[F(x) for x in rho];r=[sum(p*q for p,q in zip(rho,u))-ai for u,ai in zip(s.rays,a)]
        tot=[0]*(2*n+1);N=True;info=[]
        for t in s.cones:
            k=len(t);U=[sp.Matrix(s.rays[i]) for i in t]
            b=sp.Matrix(k,k,lambda i,j:(U[j].T*W*U[i])[0]) # <W u_i,u_j>
            rr=sp.Matrix([sp.Rational(r[i].numerator,r[i].denominator)-1 for i in t]) if k else None
            if k and b.det()==0:
                ns=b.T.nullspace()
                # x=sum y_i W u_i , <x,u_j>=sum y_i b_ij = r_j-1 solvable?
                if all((v.T*rr)[0]==0 for v in b.nullspace()): N=False
                continue
            if k:
                y=(rr.T*b.inv());x=sum((y[i]*(W*U[i]) for i in range(k)),sp.zeros(n,1));x=[F(int(z.p),int(z.q)) for z in x]
            else: x=[F(0)]*n
            chi=[p-q for p,q in zip(x,rho)]
            link=[j for j in range(len(s.rays)) if j not in t and tuple(sorted(t+(j,))) in s.cones]
            rt={j:r[j]-sum(p*q for p,q in zip(x,s.rays[j])) for j in link}
            if any(z.denominator!=1 for z in chi): 
                continue
            pos={j for j in link if rt[j]>0}
            h=s.redcoh([c for c in s.cones if set(t)<=set(c)],t,pos)
            from math import comb
            for q,hq in h.items():
                for i in range(n-k+1): tot[k+q+1+i]+=hq*comb(n-k,i)
            info.append((t,sorted(pos)))
        return tot,N,info
    def redcoh(s,star,t,pos):
        sx=[tuple(j for j in c if j not in t) for c in star]; sx=[c for c in sx if set(c)<=pos]
        by={}
        for c in sx: by.setdefault(len(c)-1,[]).append(c)
        rk={}
        for q in by:
            if q+1 in by:
                ix={c:i for i,c in enumerate(by[q])};M=np.zeros((len(by[q+1]),len(by[q])),dtype=np.int64)
                for i,c in enumerate(by[q+1]):
                    for j in range(len(c)): M[i,ix[c[:j]+c[j+1:]]]=(-1)**j
                rk[q]=rank(M)
        out={}
        for q in by:
            h=len(by[q])-rk.get(q,0)-rk.get(q-1,0)
            if h: out[q]=h
        return out
def direct2(s,A,a,rho):
    """exact: only weights chi for which v_chi in W_t with c_i=-1 on t (some cone t) can contribute. Assumes (N)."""
    n=s.n;W=sp.Matrix(A).inv();rho=[F(x) for x in rho]
    r=[sum(p*q for p,q in zip(rho,u))-ai for u,ai in zip(s.rays,a)];cand=set()
    for t in s.cones:
        k=len(t)
        if k:
            U=[sp.Matrix(s.rays[i]) for i in t]
            b=sp.Matrix(k,k,lambda i,j:(U[j].T*W*U[i])[0])
            if b.det()==0: continue
            rr=sp.Matrix([sp.Rational(r[i].numerator,r[i].denominator)-1 for i in t])
            y=(rr.T*b.inv());x=sum((y[i]*(W*U[i]) for i in range(k)),sp.zeros(n,1));x=[F(int(z.p),int(z.q)) for z in x]
        else: x=[F(0)]*n
        chi=[p-q for p,q in zip(x,rho)]
        if all(z.denominator==1 for z in chi): cand.add(tuple(int(z) for z in chi))
    tot=[0]*(2*n+1)
    for chi in cand:
        x=[c+q for c,q in zip(chi,rho)];v=[md(sum(A[i][j]*x[j] for j in range(n))) for i in range(n)]
        tot=[p+q for p,q in zip(tot,s.weight(chi,a,v))]
    return tot
T.direct2=direct2
