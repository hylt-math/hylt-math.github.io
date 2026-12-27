# (A) Pichereau (HP of C^3, F weight homogeneous isolated) => HP(P^2,O(m)) for smooth cubic, via HP(C^3)_m = P_m(1+t)
# F cubic, mu=8, u_j degrees 0,1,1,1,2,2,2,3. polyvector degree: coeff degree minus b
from collections import Counter
U=[0,1,1,1,2,2,2,3]
def HP3(m):
    P=[0]*4
    for k in range(0,40):
        if 3*k==m: P[0]+=1; P[1]+=1          # F^k, F^k e
        for u in U[1:]:
            if 3*k+u-1-2==m: P[2]+=1          # F^k grad u  (Cas free, degree cond. u!=0)
        if 3*k+2-2==m: P[2]+=1                # F^k grad F (= u_0 grad F)
        for u in U:
            if 3*k+u-3==m: P[3]+=1
    return P
def thm(m):  # Ex.37 smooth cubic  r=-m/3 , D smooth, U=P2\E : H*(U)=1+2t^2 if trivial L_U ; else chi t^2=3t^2
    return [1,0,2] if (m%3==0) else [0,0,3]
for m in range(0,30):
    a,b,c=thm(m); rhs=[a,a+b,b+c,c]
    assert HP3(m)==rhs,(m,HP3(m),rhs)
print("A: Pichereau => Ex37 smooth cubic, m=0..29 OK")
# (B) Monnier/Launois-Richard/MPS2025 weight formula on C^{n+1}, log-canonical, => toric weight formula on P^n with O(m)
import random, itertools
from fractions import Fraction as Q
from math import comb
def rank(M):
    M=[r[:] for r in M]; r=0
    if not M: return 0
    for c in range(len(M[0])):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]/M[r][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        r+=1
    return r
def inspan(v,B): return rank(B+[v])==rank(B)
def comps(total,parts,lo=-1):
    if parts==1:
        if total>=lo: yield (total,)
        return
    for x in range(lo,total-lo*(parts-1)+1):
        for r in comps(total-x,parts-1,lo): yield (x,)+r
def test(n,m,lam):
    N=n+1
    # cone: weights w>=-1, |w|=m, J={w=-1}; admissible iff lam w in C^J ; contributes t^|J|(1+t)^(N-|J|)
    L=[0]*(N+1)
    for w in comps(m,N):
        J=[i for i in range(N) if w[i]==-1]
        v=[sum(lam[i][j]*w[j] for j in range(N)) for i in range(N)]
        if all(v[i]==0 for i in range(N) if i not in J):
            for k in range(N-len(J)+1): L[k+len(J)]+=comb(N-len(J),k)
    # P^n: N=C^{N}/(1..1); A = image of lam ; L=O(m) with Poisson module v0= from lam ; chi<->w
    e=[1]*N
    R=[0]*(n+1)
    for w in comps(m,N):
        J=[i for i in range(N) if w[i]==-1]
        if len(J)==N: continue
        v=[Q(sum(lam[i][j]*w[j] for j in range(N))) for i in range(N)]
        W=[[Q(int(i==j)) for i in range(N)] for j in J]+[[Q(1)]*N]
        s=len(J)
        if inspan(v,W):
            for k in range(n-s+1): R[k+s]+=comb(n-s,k)
    R1=[(R[k] if k<=n else 0)+(R[k-1] if k>0 else 0) for k in range(N+1)]
    return L,R1
bad=ok=0
for n in (2,4):
    for _ in range(150 if n==2 else 25):
        N=n+1
        lam=[[Q(0)]*N for _ in range(N)]
        for i in range(N):
            for j in range(i): lam[i][j]=Q(random.randint(-3,3)); lam[j][i]=-lam[i][j]
        # unimodular (divergence free) lift: rows sum zero not automatic -> project
        c=[sum(lam[i]) for i in range(N)]
        for i in range(N):
            for j in range(N): lam[i][j]-= (c[i]-c[j])/Q(N)
        assert all(sum(r)==0 for r in lam)
        for m in range(0,5 if n==2 else 3):
            a,b=test(n,m,lam)
            if a==b: ok+=1
            else: bad+=1
print("B: cone formula = (1+t) * P^n weight formula:",ok,"ok",bad,"bad")
# (C) thm 47 from Brieskorn module: H''_f free over C{t} with basis degrees alpha in Sp, t has degree 1; H^1 (kernel) = C{f} df degree 1,2,..
#     Bath-Saito cone: H^1log = H1_{d}+H2_{d}, H^2log=H2_d , H^0log=H1_d , with d = 1-s
def sp(a,b,N):  # Sp from quotient Hilbert series
    s=Counter()
    num=Counter({0:1,N-a:-1}); num2=Counter()
    for k,v in num.items(): num2[k]+=v; num2[k+N-b]-=v
    mx=2*N
    ser=[0]*(mx+1)
    for k,v in num2.items():
        for i in range(0,mx+1):
            for j in range(0,mx+1):
                d=k+a*i+b*j
                if d>mx: break
                ser[d]+=v
    return [Q(d+a+b,N) for d in range(mx+1) for _ in range(ser[d])]
cases=[(1,1,2),(3,2,6),(2,1,4),(5,2,10),(1,1,3),(3,2,8),(4,3,12),(1,1,4),(5,4,20),(3,2,18)][:9]
nn=0
for a,b,N in cases:
    S=sp(a,b,N)
    for num in range(-3*N,3*N+1):
        s=Q(num,N)
        if s==1: continue
        d=1-s
        h2=sum(1 for al in S for k in range(0,8) if al+k==d)
        h1=sum(1 for k in range(1,8) if k==d)
        bs=(h1,h1+h2,h2)
        K=int(s.denominator==1 and s<=0); C=sum(1 for al in S if (s+al).denominator==1 and s+al<=1)
        assert bs==(K,K+C,C); nn+=1
print("C: Bath-Saito cone + Brieskorn lattice = log part of Thm 47:",nn,"cases OK")
