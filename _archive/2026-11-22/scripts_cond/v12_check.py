# v1.2 checks (exact rational arithmetic), independent of earlier scripts
from fractions import Fraction as Fr
import itertools, random
import sympy as sp
def rank(M): return sp.Matrix(M).rank() if M and M[0] else 0
# ---------- toric: weight formula vs reduction theorem ----------
P2=[(1,0),(0,1),(-1,-1)]
rays=[u+(0,0) for u in P2]+[(0,0)+u for u in P2]
cones=[tuple(sorted(a+tuple(3+i for i in b))) for a in [()]+[(i,) for i in range(3)]+[(0,1),(0,2),(1,2)] for b in [()]+[(i,) for i in range(3)]+[(0,1),(0,2),(1,2)]]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def weight(A,a,rho,R=5):
    # sigma^#(xi)=A xi ; Theorem 40
    out=[0]*9
    from math import comb
    for m in itertools.product(range(-R,R+1),repeat=4):
        c=[dot(m,u)+ai for u,ai in zip(rays,a)]
        if min(c)<-1: continue
        C=[i for i in range(6) if c[i]==-1]
        x=[Fr(mi)+r for mi,r in zip(m,rho)]
        v=[sum(A[i][j]*x[j] for j in range(4)) for i in range(4)]
        W=[list(rays[i]) for i in C]; s=rank(W)
        if (rank(W+[v]) if any(v) else s)==s:
            for k in range(5-s): out[s+k]+=comb(4-s,k)
    return out
def skew(d):
    A=[[Fr(0)]*4 for _ in range(4)]
    for (i,j),c in d.items(): A[j][i]+=c; A[i][j]-=c   # sigma^#(e^i)=sigma(e^i,.)
    return A
A=skew({(0,1):Fr(1),(1,2):Fr(1),(1,3):Fr(1),(2,3):Fr(2)})
a=(0,0,0,0,0,1); rho=(Fr(1,2),Fr(1,3),Fr(1,3),Fr(1,2))
print('residues',[str(dot(rho,u)-ai) for u,ai in zip(rays,a)])
print('Example (noninteger residues, P2xP2):',weight(A,a,rho))
A0=skew({(0,1):Fr(1),(2,3):Fr(1)})
print('block sigma, O(1,1), rho=0:',weight(A0,(0,0,1,0,0,1),(Fr(0),)*4))
A1=skew({(0,1):Fr(1),(0,2):Fr(3,7),(0,3):Fr(5,11),(1,2):Fr(7,13),(1,3):Fr(11,17),(2,3):Fr(13,19)})
print('generic sigma, O(1,1), rho=0:',weight(A1,(0,0,1,0,0,1),(Fr(0),)*4))
