# independent check: A_1/A_1 P near weights via truncated linear algebra on explicit models
import itertools, sympy as sp
from fractions import Fraction
# Weyl algebra elements: dict{(a,b):c} = x^a d^b
from math import comb,factorial
def mul(p,q):
    r={}
    for (a,b),c in p.items():
        for (e,f),d in q.items():
            for k in range(min(b,e)+1):
                key=(a+e-k,b+f-k); r[key]=r.get(key,0)+c*d*comb(b,k)*(factorial(e)//factorial(e-k))
    return {k:v for k,v in r.items() if v!=0}
def add(p,q,s=1):
    r=dict(p)
    for k,v in q.items(): r[k]=r.get(k,0)+s*v
    return {k:v for k,v in r.items() if v!=0}
X={(1,0):1};D={(0,1):1};one={(0,0):1}
def word(w):
    r=one
    for ch in w: r=mul(r,X if ch=='x' else D)
    return r
def sc(p,c): return {k:v*c for k,v in p.items()}
th=mul(X,D)
def rank(vs):
    keys=sorted({k for v in vs for k in v})
    if not vs or not keys: return 0
    M=sp.Matrix([[sp.Rational(v.get(k,0)) for k in keys] for v in vs]); return M.rank()
# Hom(A/Aw, A/Aw') = {m in A/Aw' : w m =0}; graded by weight: degree d part, A_d=C[th]x^d or C[th]D^-d
def homog(d,n):
    base={(d,0):1} if d>=0 else {(0,-d):1}
    out=[];c=base
    for i in range(n): out.append(c); c=mul(th,c)
    return out
def homdim(w,wp,N=7):
    tot=0
    ww,wwp=word(w),word(wp)
    wd=lambda w: w.count('x')-w.count('d')
    for d in range(-4,5):
        A=homog(d,N)
        L1=[mul(a,wwp) for a in homog(d-wd(wp),N+6)]
        # restrict to low theta-degree: quotient finite-dim
        r1=rank(L1); q=rank(L1+A)-r1          # dim of image of A_d in quotient
        e=d+wd(w)
        L2=[mul(a,wwp) for a in homog(e-wd(wp),N+8)]
        WA=[mul(ww,a) for a in A]
        r2=rank(L2+WA)-rank(L2)
        tot+=q-r2
    return tot
ws=['x','d','xd','dx','xdx']
print([[homdim(a,b) for b in ws] for a in ws])
# E,F,u,v of A/AP for homogeneous P: dims of weight pieces as functions -> generalized weights of theta
def gens(P,wt,N=8):
    # A/AP graded by ad-degree d; theta acts on right degree... compute charpoly of theta on each degree-d quotient
    res={}
    for d in range(-3,4):
        L=[mul(a,P) for a in homog(d-wt,N+4)]
        A=homog(d,N)
        r=rank(L); q=rank(L+A)-r
        # theta action matrix: find basis
        basis=[];cur=r
        for a in A:
            if rank(L+basis+[a])>cur: basis.append(a);cur+=1
        keys=sorted({k for v in L+basis+[mul(th,b) for b in basis] for k in v})
        M=sp.Matrix([[sp.Rational(v.get(k,0)) for v in basis+L] for k in keys])
        T=sp.zeros(len(basis))
        for j,b in enumerate(basis):
            tb=mul(th,b); rhs=sp.Matrix([sp.Rational(tb.get(k,0)) for k in keys])
            sol=M.gauss_jordan_solve(rhs)[0]; sol=sol.subs({s:0 for s in sol.free_symbols})
            for i in range(len(basis)): T[i,j]=sol[i]
        t=sp.symbols('t'); res[d]=sp.factor(T.charpoly(t).as_expr()) if basis else 1
    return res
x2=mul(X,X);d2=mul(D,D)
for nm,P,wt in [('x d^2',mul(X,d2),-1),('x^2 d^2',mul(x2,d2),0),('x^2 d',mul(x2,D),1),('(th-1/2)th',mul(add(th,sc(one,Fraction(-1,2))),th),0),('(xd)^2',mul(th,th),0)]:
    print(nm,gens(P,wt))
# sl2
e=mul(x2,D);h=sc(th,2);f=sc(D,-1)
br=lambda a,b:add(mul(a,b),mul(b,a),-1)
print(add(br(h,e),sc(e,2),-1),add(br(h,f),sc(f,2)),add(br(e,f),h,-1),add(add(mul(e,f),mul(f,e)),sc(mul(h,h),Fraction(1,2))))
