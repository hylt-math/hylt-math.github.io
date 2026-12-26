# stalk of C at D4: h=zw(z-w), V from theta=sum s_i dlog h_i ; weight by weight (homogeneous degree)
from fractions import Fraction as Fr
import sympy as sp, itertools, random
z,w=sp.symbols('z w'); hs=[z,w,z-w]; h=sp.expand(z*w*(z-w))
def basis(k): return [z**i*w**(k-i) for i in range(k+1)] if k>=0 else []
def coords(p,k):
    p=sp.Poly(sp.expand(p),z,w); return [p.coeff_monomial(m) for m in basis(k)]
def stalk(s,K=9):
    # sigma=h dz^dw : sigma^#(dz)=h d_w, sigma^#(dw)=-h d_z ; V=-sigma^# theta=(a d_z + b d_w)
    a=sum(si*sp.cancel(h/hi)*sp.diff(hi,w) for si,hi in zip(s,hs)); b=-sum(si*sp.cancel(h/hi)*sp.diff(hi,z) for si,hi in zip(s,hs))
    H=[0,0,0]
    for k in range(-4,K):   # f in O_k -> P in O_{k+2} -> O_{k+4-... }
        # deg f=k ; vector comps deg k+2 ; 2-vector coeff deg k+4
        B0,B1,B2=basis(k),basis(k+2),basis(k+4)
        d0=[]
        for f in B0:
            # -X_f+fV ; X_f=h f_z d_w - h f_w d_z
            p=h*sp.diff(f,w)+f*a; q=-h*sp.diff(f,z)+f*b
            d0.append(coords(p,k+2)+coords(q,k+2))
        d1=[]
        for (p,q) in [(m,0) for m in B1]+[(0,m) for m in B1]:
            v=h*(sp.diff(p,z)+sp.diff(q,w))-sp.diff(h,z)*p-sp.diff(h,w)*q+q*a-p*b
            d1.append(coords(v,k+4))
        r0=sp.Matrix(d0).rank() if d0 else 0; r1=sp.Matrix(d1).rank() if d1 else 0
        H[0]+=len(B0)-r0; H[1]+=2*len(B1)-r0-r1; H[2]+=len(B2)-r1
    # weights with 2-vector degree <0.. handled: k from -4
    return tuple(H)
def pred(s):
    n=sum(s); e=int(all(x.denominator==1 and x<=0 for x in s))
    c=0
    if n.denominator==1:
        k0=-n; dim=lambda k:int(k+1) if k>=0 else 0
        c=e+dim(k0+1)-dim(k0)
    return (e,e+c,4+c)
random.seed(3); bad=0;n=0
L=[(2,-1,0),(2,-1,-1),(3,-1,-1),(3,-2,0),(2,2,-3),(2,0,0),(2,-2,-2),(0,0,0),(-1,0,0)]
L=[tuple(Fr(x) for x in t) for t in L]
vals=[Fr(k,6) for k in range(-9,13) if k!=6]
L+= [tuple(random.choice(vals) for _ in range(3)) for _ in range(40)]
L+= [(x,y,Fr(random.randint(-2,2))-x-y) for x,y in [(random.choice(vals),random.choice(vals)) for _ in range(30)]]
for s in L:
    if any(x==1 for x in s): continue
    g=stalk(s); n+=1
    if all(x.denominator==1 for x in s): print('int',[str(x) for x in s],g,pred(s))
    if g!=pred(s): bad+=1; print('BAD',[str(x) for x in s],g,pred(s))
print('tested',n,'bad',bad)
