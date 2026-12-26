# HH(P^2,sigma_F;O(m)) with residues r_i along F_i (F=prod F_i), m=-sum r_i d_i >= -2, via global sections on C^3 mod Euler
import itertools,sys,random
import numpy as np
from fractions import Fraction as Q
from linalg import rank,P
def md(x): x=Q(x); return x.numerator*pow(x.denominator,P-2,P)%P
def mons(d): return [(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)] if d>=0 else []
def add(p,q,c=1):
    r=dict(p)
    for k,v in q.items(): r[k]=(r.get(k,0)+c*v)%P
    return r
def mul(p,q):
    r={}
    for a,x in p.items():
        for b,y in q.items():
            k=(a[0]+b[0],a[1]+b[1],a[2]+b[2]); r[k]=(r.get(k,0)+x*y)%P
    return r
def D(p,i):
    r={}
    for a,x in p.items():
        if a[i]:
            b=list(a);b[i]-=1; r[tuple(b)]=x*a[i]%P
    return r
X=[{(1,0,0):1},{(0,1,0):1},{(0,0,1):1}]
def grad(p): return [D(p,i) for i in range(3)]
def cross(u,v): return [add(mul(u[(i+1)%3],v[(i+2)%3]),mul(u[(i+2)%3],v[(i+1)%3]),-1) for i in range(3)]
def smul(c,v): return [{k:c*x%P for k,x in p.items()} for p in v]
def vadd(u,v): return [add(a,b) for a,b in zip(u,v)]
# conventions: {x_i,x_j}=eps_ijk F_k ; {f,g}=dF.(df x dg). X_f=-sigma#df: component i = {f... } sign fixed by d_E f=-sigma#(df)
# -sigma#(df)(g)= -{f,g}= {g,f} = dg.(df x dF)... => vector grad f x grad F  (dF.(dg x df)=dg.(df x dF))
def HH(Fs,rs):
    F=Fs[0]
    for G in Fs[1:]: F=mul(F,G)
    deg=lambda p: sum(next(iter(p)))
    m=-sum(Q(r)*deg(f) for r,f in zip(rs,Fs)); assert m.denominator==1; m=int(m); assert m>=-2
    dF=grad(F)
    # V=-sigma#(sum r_i dlog F_i)= sum r_i (dF_i x dF)/F_i = sum r_i dF_i x d(F/F_i)
    V=[{},{},{}]
    for i,f in enumerate(Fs):
        G={(0,0,0):1}
        for j,g in enumerate(Fs):
            if j!=i: G=mul(G,g)
        V=vadd(V,smul(md(rs[i]),cross(grad(f),grad(G))))
    def d0(f): return vadd(cross(grad(f),dF),[mul(f,v) for v in V])
    Pi=dF  # bivector B <-> vector B~ with B(dx_i,dx_j)=eps_ijk B~_k ; Pi~=dF
    def d1(Y):
        # [sigma,Y]=-L_Y sigma ; (L_Y B)~ = Y(B~)-(B~.grad)Y... for bivector as 2-vector: B=i_{B~}: use formula L_Y(Pi)(df,dg)=Y{f,g}-{Yf,g}-{f,Yg}
        out=[{},{},{}]
        for k in range(3):
            i,j=(k+1)%3,(k+2)%3
            t={}
            for l in range(3): t=add(t,mul(Y[l],D(dF[k],l)))
            br=lambda f,g:(lambda c:add(add(mul(dF[0],c[0]),mul(dF[1],c[1])),mul(dF[2],c[2])))(cross(grad(f),grad(g)))
            t=add(t,br(Y[i],X[j]),-1);t=add(t,br(X[i],Y[j]),-1)
            out[k]={a:(-x)%P for a,x in t.items()}
        W=cross(V,Y)
        out=vadd(out,W)
        r={}
        for k in range(3): r=add(r,mul(X[k],out[k]))
        return r
    S0=mons(m);S1=mons(m+1);S2=mons(m+3)
    i1={(k,a):n for n,(k,a) in enumerate((k,a) for k in range(3) for a in S1)};i2={a:n for n,a in enumerate(S2)}
    def vec1(v):
        r=np.zeros(len(i1),dtype=np.int64)
        for k in range(3):
            for a,x in v[k].items(): r[i1[(k,a)]]=x%P
        return r
    Eu=np.array([vec1([mul(X[k],{a:1}) for k in range(3)]) for a in S0]).reshape(len(S0),len(i1))
    M0=np.array([vec1(d0({a:1})) for a in S0]).reshape(len(S0),len(i1))
    M1=np.zeros((len(i1),len(S2)),dtype=np.int64)
    for (k,a),n in i1.items():
        Y=[{},{},{}];Y[k]={a:1}
        for b,x in d1(Y).items(): M1[n,i2[b]]=x%P
    assert not (Eu@M1%P).any() and not (M0@M1%P).any()
    e=rank(Eu);r0=rank(np.vstack([Eu,M0]))-e;r1=rank(M1)
    return m,[len(S0)-r0,len(i1)-e-r0-r1,len(S2)-r1]
def p(s):
    r={}
    for c,a in s: r[a]=c%P
    return r
x,y,z=(1,0,0),(0,1,0),(0,0,1)
fermat=p([(1,(3,0,0)),(1,(0,3,0)),(1,(0,0,3))])
cusp=p([(1,(0,2,1)),(-1,(3,0,0))])
node=p([(1,(0,2,1)),(-1,(3,0,0)),(-1,(2,0,1))])
conic=p([(1,(0,1,1)),(-1,(2,0,0))]) # yz=x^2, tangent line y=0 at (0:0:1)
if __name__=='__main__':
    print('smooth',[HH([fermat],[Q(-m,3)]) for m in range(-2,5)])
    print('node',[HH([node],[Q(-m,3)]) for m in range(-2,5)])
    print('cusp',[HH([cusp],[Q(-m,3)]) for m in range(-2,8)])
    print('conic+tangent r1,r2')
    for r1,r2 in [(0,0),(-1,0),(-1,2),(0,-1),(Q(-1,2),0),(Q(-1,2),-1),(Q(-1,2),2),(Q(1,2),-1),(Q(1,2),0),(Q(1,2),1),(Q(1,3),Q(-2,3)),(Q(1,3),Q(1,3)),(Q(-1,3),Q(-1,3)),(Q(5,2),-3),(Q(5,2),-4),(Q(3,2),-1),(Q(3,2),0-2),(2,-2),(2,-3),(3,-4),(3,-5),(4,-6),(-1,3),(-1,4),(-2,4),(-2,5),(-2,6),(Q(-3,2),4),(Q(-3,2),5),(Q(-3,2),3)]:
        print((str(r1),str(r2)),'sum',r1+r2,HH([conic,{y:1}],[r1,r2]))
    L=[{x:1},{y:1},p([(1,x),(-1,y)])]
    print('three concurrent')
    for r in [(0,0,0),(-1,0,0),(Q(-1,3),)*3,(Q(1,3),)*3,(Q(2,3),)*3,(Q(1,2),Q(1,2),0),(Q(1,2),Q(1,2),-1),(Q(1,2),Q(1,2),-2),(Q(1,2),-1,Q(3,2)),(2,-1,-1),(2,0,-2),(2,-1,-2),(2,2,-3),(2,2,-4),(2,-3,-1),(3,-1,-2),(2,2,-2),(Q(1,3),Q(1,3),Q(-5,3)),(Q(4,3),Q(1,3),Q(1,3))]:
        print([str(q) for q in r],'sum',sum(r),HH(L,r))
