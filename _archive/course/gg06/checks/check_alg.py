# 一般化幾何 第6巻：点ごとの代数の検算（numpy）。python3 -I check_alg.py
import numpy as np, itertools
rng=np.random.default_rng(1)
m=4;n=m//2;N=2**m
# Clifford 作用（dx^i∧ と ι_i）
def ext(i):
    M=np.zeros((N,N))
    for s in range(N):
        if not s>>i&1: M[s|1<<i,s]=(-1)**bin(s&((1<<i)-1)).count('1')
    return M
EX=[ext(i) for i in range(m)]; IO=[e.T for e in EX]
def cl(v): return sum(v[i]*IO[i]+v[m+i]*EX[i] for i in range(m))
ip=lambda x,y:.5*(x[:m]@y[m:]+x[m:]@y[:m])
g0=rng.normal(size=(m,m)); g=g0@g0.T+np.eye(m)
S=np.linalg.cholesky(g).T # g=S^T S
def rJ(sg):
    J0=np.zeros((m,m));
    for a in range(n): J0[2*a+1,2*a]=1;J0[2*a,2*a+1]=-1
    q=np.linalg.qr(rng.normal(size=(m,m)))[0]
    if np.linalg.det(q)*sg<0:q[:,0]*=-1
    return np.linalg.inv(S)@(q@J0@q.T)@S
for sg in (1,-1):
    Jp,Jm=rJ(1),rJ(sg)
    assert np.allclose(Jp.T@g@Jp,g)
    gi=np.linalg.inv(g)
    wp,wm=g@Jp,g@Jm   # ω^♭(X)=ι_Xω, ω(X,Y)=g(JX,Y) → 行列 gJ
    J1=.5*np.block([[-(Jp+Jm),np.linalg.inv(wp)-np.linalg.inv(wm)],[-(wp-wm),Jp.T+Jm.T]])
    J2=.5*np.block([[Jp-Jm,-(np.linalg.inv(wp)+np.linalg.inv(wm))],[wp+wm,-(Jp.T-Jm.T)]])
    G=np.block([[np.zeros((m,m)),gi],[g,np.zeros((m,m))]])
    I=np.eye(2*m)
    assert np.allclose(J1@J1,-I) and np.allclose(J2@J2,-I) and np.allclose(J1@J2,J2@J1) and np.allclose(J1@J2,G)
    # 型
    P=np.hstack
    # スピン作用 𝒥
    Pair=.5*np.block([[np.zeros((m,m)),np.eye(m)],[np.eye(m),np.zeros((m,m))]])
    basis=list(np.eye(2*m))
    def spin(R): # [S,cl(x)]=cl(Rx), S=1/4 Σ cl(R e_a) cl(e^a)  (e^a は <,> の双対), 半トレース 0
        dual=np.linalg.inv(Pair)
        T=sum(cl(R@basis[a])@cl(dual[:,a]) for a in range(2*m))/4
        for b in basis: assert np.allclose(T@cl(b)-cl(b)@T,cl(R@b))
        return T
    s1,s2=spin(J1),spin(J2)
    assert np.allclose(s1@s2,s2@s1)
    e1=np.linalg.eigvals(s1); e2=np.linalg.eigvals(s2)
    # 射影 U^{r,s}: 𝒥1=i(n-r-s), 𝒥2=i(n-(n-r+s))=i(r-s)
    def proj(A,vals,v):
        Q=np.eye(N,dtype=complex)
        for w in vals:
            if w!=v: Q=Q@(A-1j*w*np.eye(N))/(1j*(v-w))
        return Q
    V=range(-n,n+1)
    U={}
    for r in range(n+1):
        for s in range(n+1):
            U[r,s]=proj(s1,V,n-r-s)@proj(s2,V,r-s)
            from math import comb
            assert round(np.trace(U[r,s]).real)==comb(n,r)*comb(n,s)
    # ⋆ と内積
    f=[np.concatenate([np.linalg.inv(S)[:,i],-g@np.linalg.inv(S)[:,i]]) for i in range(m)]
    assert np.allclose([ip(a,b) for a in f for b in f],-np.eye(m).ravel())
    st=np.eye(N)
    for a in f: st=st@cl(a)
    ks=[(np.linalg.norm(st@U[k]-c*U[k])) for k in U for c in (0,)]
    c0=None
    for (r,s),Q in U.items():
        v=(st@Q); c=np.trace(v)/np.trace(Q); assert np.allclose(v,c*Q)
        k=c*(-1)**s
        c0=c0 or k; assert np.isclose(k,c0)
    assert np.isclose(c0**2,(-1)**n)
    # Mukai 対、h
    Mk=np.zeros((N,N))
    for s in range(N):
        t=N-1-s;p=bin(s).count('1')
        v=np.zeros(N);v[t]=1
        w=v
        for i in reversed([i for i in range(m) if s>>i&1]): w=EX[i]@w
        Mk[s,t]=(-1)**(p*(p-1)//2)*w[N-1]
    h=Mk@st  # h(φ,ψ)=φ^T Mk ⋆ conj ψ
    h=h*np.sign(h[0,0])
    assert np.allclose(h,h.T) and np.linalg.eigvalsh(h).min()>0
    adj=lambda A: np.linalg.inv(h.T)@A.conj().T@h.T  # h(Aφ,ψ)=h(φ,A*ψ): φ^T A^T h ψ̄ = φ^T h conj(A*) ψ̄
    for b in basis: assert np.allclose(adj(cl(b)),cl(G@b))
    # δ のシンボル：cl(ξ) の成分
    xi=np.concatenate([np.zeros(m),rng.normal(size=m)])
    def comp(A,dr,ds): return sum(U[r+dr,s+ds]@A@U[r,s] for (r,s) in U if (r+dr,s+ds) in U)
    D=cl(xi); dbp,dbm,dp,dm=comp(D,1,0),comp(D,0,1),comp(D,-1,0),comp(D,0,-1)
    assert np.allclose(D,dbp+dbm+dp+dm)
    # d の形式的随伴のシンボルは i ξ ↔ −(iξ の随伴) を考えて：σ(d)=iD, σ(d*)=−i adj(D)。恒等式 δ̄+*=−δ+ ⇒ (i dbp)^*= -i adj(dbp) = −i dp
    assert np.allclose(adj(dbp),dp) and np.allclose(adj(dbm),-dm)
    # 正則 Poisson: D = {X+ξ-η: X+ξ∈L1, X+η∈L2bar} = L_σ+,  σ+#ζ=-1/8 [J+,J-]g^{-1}ζ
    PL1=(I-1j*J1)/2; PL2b=(I+1j*J2)/2
    B1=np.linalg.svd(PL1)[0][:,:m]; B2=np.linalg.svd(PL2b)[0][:,:m]
    A=np.hstack([B1[:m],-B2[:m]]); ns=np.linalg.svd(A)[2].conj().T[:,np.linalg.matrix_rank(A,1e-9):]
    x=B1@ns[:m];y=B2@ns[m:]
    Dg=np.vstack([x[:m],x[m:]-y[m:]]); assert np.linalg.matrix_rank(Dg,1e-9)==m
    Q=-(Jp@Jm-Jm@Jp)@gi/8
    P01=(np.eye(m)+1j*Jp)/2;P10=(np.eye(m)-1j*Jp)/2
    ze=Dg[m:]; assert np.allclose(P01.T@ze,0) # ζ は (1,0)
    assert np.allclose(P10@Dg[:m],P10@Q@ze) and np.allclose(P10@Q@ze,Q@ze)
    print('alg ok',sg,[int(m-np.linalg.matrix_rank(Jp-Jm,1e-9))//2,int(m-np.linalg.matrix_rank(Jp+Jm,1e-9))//2])
