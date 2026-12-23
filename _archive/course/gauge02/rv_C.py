import numpy as np
rng=np.random.default_rng(1)
s=[np.array([[1j,0],[0,-1j]]),np.array([[0,1],[-1,0]],dtype=complex),np.array([[0,1j],[1j,0]])]
def rsu2(): c=rng.normal(size=3); return sum(ci*si for ci,si in zip(c,s))
def br(a,b): return a@b-b@a
def nrm2(a): return (-np.trace(a@a)).real
om=[{(0,1):1,(2,3):1},{(0,2):1,(1,3):-1},{(0,3):1,(1,2):1}]
def form(coeffs):  # 2-form components dict (a<b) from sum c_m om_m
    F=np.zeros((4,4,2,2),dtype=complex)
    for c,o in zip(coeffs,om):
        for (a,b),v in o.items(): F[a,b]+=v*c; F[b,a]-=v*c
    return F
def plus_coeffs(F): return [sum(v*F[a,b] for (a,b),v in o.items())/2 for o in om]
eps=np.zeros((3,3,3))
for (l,m,n),sg in {(0,1,2):1,(1,2,0):1,(2,0,1):1,(1,0,2):-1,(2,1,0):-1,(0,2,1):-1}.items(): eps[l,m,n]=sg
worst=0
for trial in range(20):
    A=[rsu2() for _ in range(4)]; xi=[rsu2() for _ in range(3)]
    X=form(xi)
    dstar=[-sum(br(A[a],X[a,b]) for a in range(4)) for b in range(4)]
    dA=np.zeros((4,4,2,2),dtype=complex)
    for a in range(4):
        for b in range(4): dA[a,b]=br(A[a],dstar[b])-br(A[b],dstar[a])
    lhs=[2*c for c in plus_coeffs(dA)]
    lap=[-sum(br(A[a],br(A[a],x)) for a in range(4)) for x in xi]
    F=np.zeros((4,4,2,2),dtype=complex)
    for a in range(4):
        for b in range(4): F[a,b]=br(A[a],A[b])
    Fp=plus_coeffs(F)
    rhs=[2*sum(eps[l,m,n]*br(Fp[l],xi[m]) for l in range(3) for m in range(3)) for n in range(3)]
    for n in range(3):
        worst=max(worst,np.abs(lhs[n]-lap[n]-rhs[n]).max())
print("max |2d+d* - nabla*nabla - {F+,.}| =",worst)
# bound |{F+,xi}| <= 2 sqrt2 |F+||xi|
r=0
for t in range(2000):
    Fp=[rsu2() for _ in range(3)]; xi=[rsu2() for _ in range(3)]
    br_=[2*sum(eps[l,m,n]*br(Fp[l],xi[m]) for l in range(3) for m in range(3)) for n in range(3)]
    nb=np.sqrt(2*sum(nrm2(x) for x in br_)); nF=np.sqrt(2*sum(nrm2(x) for x in Fp)); nx=np.sqrt(2*sum(nrm2(x) for x in xi))
    r=max(r,nb/(nF*nx))
print("max ratio |{F,xi}|/(|F||xi|) =",r," vs 2sqrt2=",2*np.sqrt(2))
