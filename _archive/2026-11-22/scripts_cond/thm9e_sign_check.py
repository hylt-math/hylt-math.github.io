# CE differential of A=(T*)_sigma (anchor sigma(xi,.), bracket of the paper) against log de Rham, exact arithmetic
import sympy as sp, itertools as it, random
random.seed(1)
def perm_sign(p):
    s=1;p=list(p)
    for i in range(len(p)):
        for j in range(i+1,len(p)):
            if p[i]>p[j]: s=-s
    return s
def run(n,S,z,theta,forms):
    # S[i][j]=sigma(dz_i,dz_j); sharp(dz_i)=sum_j S[i][j] d_j
    sh=lambda i,f: sum(S[i][j]*sp.diff(f,z[j]) for j in range(n))
    # V: nabla_beta e=beta(V)e, nabla^log_{sharp xi}=nabla_xi => V^i=theta(sharp dz_i)
    V=[sum(S[i][j]*theta[j] for j in range(n)) for i in range(n)]
    def val(w,idx):
        if len(set(idx))<len(idx): return 0
        s=tuple(sorted(idx)); return perm_sign(idx)*w.get(s,0)
    def dA(w,b):
        out={}
        for I in it.combinations(range(n),b+1):
            t=0
            for k,i in enumerate(I):
                J=I[:k]+I[k+1:]; c=val(w,J)
                t+=(-1)**k*(sh(i,c)+V[i]*c)
            for k in range(b+1):
                for l in range(k+1,b+1):
                    J=tuple(I[m] for m in range(b+1) if m not in(k,l))
                    # [dz_i,dz_j]=d(S_ij)=sum_m d_m(S_ij) dz_m
                    t+=(-1)**(k+l)*sum(sp.diff(S[I[k]][I[l]],z[m])*val(w,(m,)+J) for m in range(n))
            out[I]=t
        return out
    def dR(a,b):
        out={}
        for I in it.combinations(range(n),b+1):
            out[I]=sum((-1)**k*(sp.diff(val(a,I[:k]+I[k+1:]),z[i])+theta[i]*val(a,I[:k]+I[k+1:])) for k,i in enumerate(I))
        return out
    def Lsh(a,b): # wedge^b sharp: a_J dz_J -> a_J sharp(dz_j1)^...; coefficient on d_I = sum_J a_J det S[J,I]
        return {I:sum(a[J]*sp.Matrix([[S[j][i] for i in I] for j in J]).det() if b else a[J] for J in a) for I in it.combinations(range(n),b)}
    res=[]
    for b,a in forms:
        L=dA(Lsh(a,b),b); R_=Lsh(dR(a,b),b+1)
        pt={z[i]:sp.Rational(random.randint(2,9),random.randint(2,7)) for i in range(n)}
        l={I:sp.nsimplify(L[I].subs(pt)) if hasattr(L[I],'subs') else L[I] for I in L}
        r={I:sp.nsimplify(R_[I].subs(pt)) if hasattr(R_[I],'subs') else R_[I] for I in R_}
        nz=any(v!=0 for v in r.values())
        res.append((b,'unsigned commutes' if all(l[I]==r[I] for I in l) else 'no','anticommutes (so (-1)^b works)' if all(l[I]==-r[I] for I in l) else 'no','nonzero' if nz else 'ZERO'))
    # V vs -sharp theta
    mst=[-sum(theta[i]*S[i][j] for i in range(n)) for j in range(n)]
    res.append(('V==-sharp(theta)',all(sp.simplify(V[i]-mst[i])==0 for i in range(n))))
    return res
def rp(z): 
    return sum(random.randint(-3,3)*sp.prod(v**random.randint(0,2) for v in z) for _ in range(3))+random.randint(1,4)
# n=2: sigma=h d1^d2 with node and smooth D
z=sp.symbols('z1:3')
for h in [z[0]*z[1]*(1+z[0]+3*z[1]), z[0]*(2+z[1]**2+z[0])]:
    S=[[0,h],[-h,0]]
    g=rp(z)
    th=[sp.Rational(1,3)/z[0]+sp.diff(g,z[0]), (sp.Rational(5,2)/z[1] if h.subs(z[1],0)==0 else 0)+sp.diff(g,z[1])]
    F=[(0,{():rp(z)}),(1,{(0,):rp(z)/z[0],(1,):rp(z)})]
    print('n=2',h,run(2,S,z,th,F))
# n=4: omega=const log form + d(beta) closed, sigma=omega^{-1} (nonconstant in log frame)
z=sp.symbols('z1:5')
W=sp.zeros(4,4); c={(0,1):1,(0,2):2,(0,3):-1,(1,2):3,(1,3):2,(2,3):5}
beta=[z[1]*z[2],0,z[3]*z[0],z[1]]
for (i,j),v in c.items():
    W[i,j]=sp.Integer(v)/(z[i]*z[j])+sp.diff(beta[j],z[i])-sp.diff(beta[i],z[j]); W[j,i]=-W[i,j]
# omega_flat(v)=omega(v,.), sharp(xi)=sigma(xi,.); any nonzero multiple is Poisson: use S=W^{-1}
S=W.inv(); S=[[sp.together(S[i,j]) for j in range(4)] for i in range(4)]
jac=[sum(S[l][i]*sp.diff(S[j][k],z[l])+S[l][j]*sp.diff(S[k][i],z[l])+S[l][k]*sp.diff(S[i][j],z[l]) for l in range(4)).subs(dict(zip(z,(2,3,5,7)))) for i,j,k in it.combinations(range(4),3)]
print('Jacobi n=4',jac)
g=z[0]*z[1]+z[3]**2
th=[sp.Rational(k,3)/z[i]+sp.diff(g,z[i]) for i,k in enumerate((1,2,-4,5))]
F=[(b,{J:rp(z)/sp.prod(z[j] for j in J) if b else rp(z) for J in it.combinations(range(4),b)}) for b in range(4)]
print('n=4',run(4,S,z,th,F))
# degree1 local: (3) d(z^-1), H=sharp dlog z
h=z[0]*(1+z[1]); 
dz=[ -(-1/z[0]**2)*h ]  # -sharp(d(z1^-1)) has d_2 component  -( -z^-2 * h)
print('[sigma,z^-1] d2-coeff:',sp.simplify(dz[0]),' z^-1*H d2-coeff:',sp.simplify(1/z[0]*h/z[0]))
