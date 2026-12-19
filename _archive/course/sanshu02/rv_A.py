# R-A 独立検算（check_A.py とは別実装）：外積代数を実基底 dx^j,dy^j の部分集合で表し、sympy で厳密計算
import itertools, sympy as sp
I=sp.I
def run(n):
    N=2*n; dim=1<<N
    subsets=list(range(dim))
    deg=lambda m: bin(m).count('1')
    def wsign(a,b):  # sign of e_a ∧ e_b (a,b bitmasks, disjoint)
        s=0
        for i in range(N):
            if b>>i&1: s+=bin(a>>(i+1)).count('1')
        return -1 if s%2 else 1
    def wedge(u,v):
        out={}
        for a,ca in u.items():
            for b,cb in v.items():
                if a&b: continue
                c=out.get(a|b,0)+wsign(a,b)*ca*cb
                out[a|b]=c
        return {k:sp.nsimplify(sp.expand(c)) for k,c in out.items() if sp.expand(c)!=0}
    def vec(u): return sp.Matrix([u.get(m,0) for m in subsets])
    def form(vv): return {m:vv[i] for i,m in enumerate(subsets) if vv[i]!=0}
    dx=[{1<<(2*j):1} for j in range(n)]; dy=[{1<<(2*j+1):1} for j in range(n)]
    def add(u,v,c=1):
        out=dict(u)
        for k,x in v.items(): out[k]=sp.expand(out.get(k,0)+c*x)
        return {k:x for k,x in out.items() if x!=0}
    dz=[add(dx[j],dy[j],I) for j in range(n)]; dzb=[add(dx[j],dy[j],-I) for j in range(n)]
    om={}
    for j in range(n): om=add(om,wedge(dx[j],dy[j]))
    one={0:1}
    vol=one
    for j in range(n): vol=wedge(vol,wedge(dx[j],dy[j]))
    def opmat(f): return sp.Matrix.hstack(*[vec(f({m:1})) for m in subsets])
    Lm=opmat(lambda u: wedge(om,u)); Lam=Lm.H
    Hm=sp.diag(*[deg(m)-n for m in subsets])
    assert Lm*Lam-Lam*Lm==Hm and Hm*Lm-Lm*Hm==2*Lm and Hm*Lam-Lam*Hm==-2*Lam
    full=dim-1
    def star_basis(m):
        c=full^m; return {c: wsign(m,c)}   # e_I ∧ ⋆e_I = vol, vol = e_full with sign +1
    # check vol = e_full
    assert vol=={full:1}
    St=opmat(lambda u: {k: v*list(star_basis(m).values())[0] for m,v in u.items() for k in star_basis(m)})
    # star of dz: -i dz
    # 補題 starmono：全単項式 dz^A∧dzbar^B∧ω_T
    omj=[wedge(dx[j],dy[j]) for j in range(n)]
    for lab in itertools.product(range(4),repeat=n):
        A=[j for j in range(n) if lab[j]==1]; B=[j for j in range(n) if lab[j]==2]
        T=[j for j in range(n) if lab[j]==3]; Tp=[j for j in range(n) if lab[j]==0]
        def mono(TT):
            u=one
            for a in A: u=wedge(u,dz[a])
            for b in B: u=wedge(u,dzb[b])
            for t in TT: u=wedge(u,omj[t])
            return u
        k0=len(A)+len(B)
        assert (St*vec(mono(T))).applyfunc(sp.expand)==((-1)**(k0*(k0-1)//2)*I**(len(B)-len(A))*vec(mono(Tp))).applyfunc(sp.expand)
    # Λ = ⋆^{-1} L ⋆
    assert St.inv()*Lm*St==Lam
    # interior products: ι_{∂x_j}, ι_{∂y_j} on basis
    def iota(i):
        def f(u):
            out={}
            for m,c in u.items():
                if m>>i&1:
                    s=bin(m&((1<<i)-1)).count('1')
                    out[m^(1<<i)]=out.get(m^(1<<i),0)+(-1)**s*c
            return out
        return opmat(f)
    ix=[iota(2*j) for j in range(n)]; iy=[iota(2*j+1) for j in range(n)]
    idz=[(ix[j]-I*iy[j])/2 for j in range(n)]; idzb=[(ix[j]+I*iy[j])/2 for j in range(n)]
    ez=[opmat(lambda u,j=j: wedge(dz[j],u)) for j in range(n)]; ezb=[opmat(lambda u,j=j: wedge(dzb[j],u)) for j in range(n)]
    for j in range(n):
        assert ez[j].H==2*idz[j] and ezb[j].H==2*idzb[j]
        assert Lam*ezb[j]-ezb[j]*Lam==2*I*idz[j]
        assert Lam*ez[j]-ez[j]*Lam==-2*I*idzb[j]
    S=sp.zeros(dim,dim)
    for j in range(n): S+=idzb[j]*idz[j]
    assert Lam==-2*I*S
    # (p,q) bases
    def pq_basis(p,q):
        out=[]
        for A in itertools.combinations(range(n),p):
            for B in itertools.combinations(range(n),q):
                u=one
                for a in A: u=wedge(u,dz[a])
                for b in B: u=wedge(u,dzb[b])
                out.append(vec(u))
        return sp.Matrix.hstack(*out)
    nres=0
    for p in range(n+1):
        for q in range(n+1-p):
            k=p+q; Bm=pq_basis(p,q)
            ker=(Lam*Bm).nullspace()
            expdim=sp.binomial(n,p)*sp.binomial(n,q)-(sp.binomial(n,p-1) if p>=1 else 0)*(sp.binomial(n,q-1) if q>=1 else 0)
            assert len(ker)==expdim,(n,p,q)
            # also Ker L^{n-k+1}
            ker2=((Lm**(n-k+1))*Bm).nullspace()
            assert len(ker2)==expdim
            for kv in ker:
                a=Bm*kv
                assert (Lm**(n-k+1))*a==sp.zeros(dim,1)
                for r in range(n-k+1):
                    lhs=(St*(Lm**r)*a).applyfunc(sp.expand)
                    rhs=((-1)**(k*(k+1)//2)*I**(p-q)*sp.factorial(r)/sp.factorial(n-k-r)*(Lm**(n-k-r))*a).applyfunc(sp.expand)
                    assert lhs==rhs,(n,p,q,r)
                    nn=((Lm**r*a).H*(Lm**r*a))[0]
                    assert sp.simplify(nn-sp.factorial(r)*sp.factorial(n-k)/sp.factorial(n-k-r)*(a.H*a)[0])==0
                # HR
                af=form(a); abar=form(a.applyfunc(sp.conjugate))
                w=wedge(af,abar)
                for _ in range(n-k): w=wedge(w,om)
                lhs=sp.expand(I**(p-q)*(-1)**(k*(k-1)//2)*w.get(full,0))
                rhs=sp.expand(sp.factorial(n-k)*(a.H*a)[0])
                assert sp.simplify(lhs-rhs)==0,(n,p,q)
                nres+=1
    # w = e^L e^{-Λ} e^L and ⋆ = w Φ
    def expm_nil(M):
        R=sp.eye(dim); T=sp.eye(dim)
        for kk in range(1,N+2):
            T=T*M/kk; R+=T
        return R
    W=expm_nil(Lm)*expm_nil(-Lam)*expm_nil(Lm)
    for p in range(n+1):
        for q in range(n+1):
            Bm=pq_basis(p,q); k=p+q
            assert (W*Bm*(-1)**(k*(k-1)//2)*I**(q-p)).applyfunc(sp.expand)==(St*Bm).applyfunc(sp.expand)
    print(f"n={n}: sl2, star, coordLam(a)-(c), Lam=-2i sum, Prim dims, Ker L^(n-k+1), Weil(all r), norms, HR({nres} vectors), star=wPhi : OK")
for n in (1,2,3): run(n)

# 命題 curvepos 第4段：共形計量 μ(dx^2+dy^2) で i∂∂̄φ = -1/2 Δ_d φ ω_X
x,y=sp.symbols('x y',real=True); phi=sp.Function('phi')(x,y); mu=sp.Function('mu',positive=True)(x,y)
lap_d=-(sp.diff(phi,x,2)+sp.diff(phi,y,2))/mu
coef_iddbar=sp.Rational(1,2)*(sp.diff(phi,x,2)+sp.diff(phi,y,2))  # i φ_{z zbar} dz∧dzbar = coef dx∧dy
assert sp.simplify(coef_iddbar-(-sp.Rational(1,2)*lap_d*mu))==0
print("curvepos (A:eq:ddbarLap): OK")
# 問 A_lefdec (b)
c,b1,b2,b3=sp.symbols('c b1 b2 b3')
sol=sp.solve([2*c+b1+b2-1,2*c+b1+b3,2*c+b2+b3,b1+b2+b3],[c,b1,b2,b3]); print("A_lefdec(b):",sol)
assert sol=={c:sp.Rational(1,6),b1:sp.Rational(1,3),b2:sp.Rational(1,3),b3:-sp.Rational(2,3)}
# 問 A_curve (c)：g=2,d=1 の h^0(L^m) の上界
g=2
for m in range(1,6):
    dK=2*g-2-m; ellK = 0 if dK<0 else dK+1  # 命題3.13 の上界
    print(f"m={m}: h0(L^m) <= {m+1-g+ellK}")
