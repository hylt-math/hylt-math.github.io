# Prop 55(b): leading pole part of d_L on z^{-T}E_T^w against [sigma_T,.]+nu_T^, exact arithmetic
import sympy as sp, itertools as it
def psign(p):
    s=1
    for i in range(len(p)):
        for j in range(i+1,len(p)):
            if p[i]>p[j]: s=-s
    return s
def val(w,idx):
    if len(set(idx))<len(idx): return 0
    return psign(idx)*w.get(tuple(sorted(idx)),0)
def dA(S,z,V,w,b):  # Chevalley-Eilenberg differential of (T*)_sigma, anchor sigma(xi,.), nabla_beta e=beta(V)e
    n=len(z); out={}
    for I in it.combinations(range(n),b+1):
        t=0
        for k,i in enumerate(I):
            c=val(w,I[:k]+I[k+1:]); t+=(-1)**k*(sum(S[i][j]*sp.diff(c,z[j]) for j in range(n))+V[i]*c)
        for k in range(b+1):
            for l in range(k+1,b+1):
                J=tuple(I[m] for m in range(b+1) if m not in(k,l))
                t+=(-1)**(k+l)*sum(sp.diff(S[I[k]][I[l]],z[m])*val(w,(m,)+J) for m in range(n))
        out[I]=t
    return out
z=sp.symbols('z1:5'); r=[sp.Rational(1,3),sp.Rational(5,2),sp.Rational(-4,3),sp.Rational(2,7)]
W=sp.zeros(4,4); c={(0,1):1,(0,2):2,(0,3):-1,(1,2):3,(1,3):2,(2,3):5}
beta=[z[1]*z[2],0,z[3]*z[0],z[1]]
for (i,j),v in c.items():
    W[i,j]=sp.Integer(v)/(z[i]*z[j])+sp.diff(beta[j],z[i])-sp.diff(beta[i],z[j]); W[j,i]=-W[i,j]
Si=W.inv(); S=[[sp.cancel(Si[i,j]) for j in range(4)] for i in range(4)]
th=[r[i]/z[i] for i in range(4)]
V=[sp.cancel(-sum(th[i]*S[i][j] for i in range(4))) for j in range(4)]   # V=-sharp(theta)
def test(T,sgn):
    R=[j for j in range(4) if j not in T]; zR=[z[j] for j in R]; at={z[i]:0 for i in T}
    ST=[[sp.cancel(S[i][j]).subs(at) for j in R] for i in R]
    H={i:[sp.cancel(sgn*S[i][j]/z[i]).subs(at) for j in R] for i in T}      # H_i=sgn*sharp(dlog z_i)
    nu=[sum((r[i]-1)*H[i][k] for i in T) for k in range(len(R))]
    # module structure of L|_{D_T}: V_T=-sharp_T(sum_{j not in T} r_j dlog z_j)
    VT=[sp.cancel(-sum(r[R[a]]/zR[a]*ST[a][k] for a in range(len(R)))) for k in range(len(R))]
    tot=[sp.cancel(nu[k]+VT[k]) for k in range(len(R))]
    ok=[]
    f=1+zR[0]*2+zR[-1]**2*3; g=zR[0]*(1+zR[-1]); h=zR[-1]*(2-zR[0])
    for b,w in ((0,{():f}),(1,{(0,):g,(len(R)-1,):h})):
        big={tuple(sorted(T+tuple(R[k] for k in J))):psign(T+tuple(R[k] for k in J))*v for J,v in w.items()}
        L=dA(S,z,V,big,b+len(T))
        # [sigma_T,w]+nu^w  : same CE formula on D_T with V=nu
        M=dA(ST,zR,tot,w,b)
        for J in it.combinations(range(len(R)),b+1):
            idx=T+tuple(R[k] for k in J)
            lhs=sp.cancel(psign(idx)*L[tuple(sorted(idx))]).subs(at)
            ok.append(sp.simplify(lhs-(-1)**len(T)*M[J])==0)
    return all(ok),len(ok)
for T in ((0,),(2,),(0,1),(1,3),(0,2,3)):
    try: print('T',T,'H=-sharp:',test(T,-1),' H=+sharp (v1):',test(T,1))
    except Exception as e: print(T,repr(e))
# (a): d_L(Q^{n-1}) vanishes at the 4-fold point
for m in range(4):
    I=tuple(i for i in range(4) if i!=m)
    L=dA(S,z,V,{I:1+z[0]+z[1]*2+z[2]-z[3]},3)[(0,1,2,3)]
    print('(a)',m,sp.cancel(L).subs({v:0 for v in z}))
# symbol: d(fe) has component -sharp(df); n=1 frame check of 10.4
x,k,rr=sp.symbols('x k r')
print('10.4 (z d/dz + r) z^k / z^k =',sp.simplify((x*sp.diff(x**k,x)+rr*x**k)/x**k))
