# 一般化幾何 第6巻：例の検算（sympy/numpy）。python3 -I check_ex.py
import sympy as sp, numpy as np
R=sp.Rational
# --- 1. 流れの構成：トーリック。座標 (x1,x2,th1,th2)、z_j=e^{x_j+i th_j}
x1,x2,t1,t2,t,k=sp.symbols('x1 x2 t1 t2 t k',real=True)
co=[x1,x2,t1,t2]
def test(f):
    f1,f2=sp.diff(f,x1),sp.diff(f,x2)
    J=sp.Matrix([[0,0,-1,0],[0,0,0,-1],[1,0,0,0],[0,1,0,0]])
    # σ=iκ z1z2 ∂1∧∂2, P=σ+σ̄: P(dx_j,dth_k)=κ_jk/2
    P=sp.zeros(4,4); P[0,3]=k/2;P[3,0]=-k/2;P[1,2]=-k/2;P[2,1]=k/2
    # P♯ξ=P(ξ,.)  行列 P♯=P^T
    Ps=P.T; df=sp.Matrix([f1,f2,0,0]); X=Ps*df
    # α=dd^c f, d^c f=Σ f_j dθ_j
    b=[0,0,f1,f2]
    al=sp.Matrix(4,4,lambda i,j:sp.diff(b[j],co[i])-sp.diff(b[i],co[j])) # α_ij=α(∂i,∂j)
    fl=al.T   # ♭: X->ι_Xα : (ι_Xα)_j=Σ X_i α_ij
    LXJ=sp.zeros(4,4)
    for i in range(4):
        for j in range(4):
            LXJ[i,j]=sum(X[l]*sp.diff(J[i,j],co[l]) for l in range(4))-sum(sp.diff(X[i],co[l])*J[l,j] for l in range(4))+sum(J[i,l]*sp.diff(X[l],co[j]) for l in range(4))
    assert sp.simplify(LXJ+Ps*fl)==sp.zeros(4,4)
    # J_- = φ_t^*J
    ph=sp.Matrix([x1,x2,t1+t*X[2],t2+t*X[3]]); dph=ph.jacobian(co)
    Jm=sp.simplify(dph.inv()*J*dph)
    # F_t=∫φ_s^*α
    s=sp.symbols('s'); ds=dph.subs(t,s)
    F=(ds.T*al*ds).applyfunc(lambda e:sp.integrate(sp.expand(e),(s,0,t)))
    Fb=F.T
    assert sp.simplify(Jm-J+Ps*Fb)==sp.zeros(4,4)
    assert sp.simplify(Fb*J+Jm.T*Fb)==sp.zeros(4,4)
    g=sp.simplify(-(Fb*(J+Jm))/2)
    S=sp.hessian(f,(x1,x2)); K=sp.Matrix([[0,k],[-k,0]])
    G=sp.BlockMatrix([[S,t/4*S*K*S],[-t/4*S*K*S,S]]).as_explicit()*t
    assert sp.simplify(g-G)==sp.zeros(4,4)
    # F = t[Σ df_j∧dθ_j − (t/2) κ12 df1∧df2]
    F2=sp.zeros(4,4)
    def w(a,b,c): 
        for i in range(4):
            for j in range(4): F2[i,j]+=c*(a[i]*b[j]-a[j]*b[i])
    D1=[sp.diff(f1,c) for c in co];D2=[sp.diff(f2,c) for c in co]
    w(D1,[0,0,1,0],t);w(D2,[0,0,0,1],t);w(D1,D2,-t**2*k/2)
    assert sp.simplify(F-F2)==sp.zeros(4,4)
    return S,g
S,g=test((sp.exp(2*x1)+sp.exp(2*x2))/4)
c=sp.symbols('c',positive=True)
S,g=test(c*sp.log(1+sp.exp(2*x1)+sp.exp(2*x2)))
E=1+sp.exp(2*x1)+sp.exp(2*x2)
assert sp.simplify(S.det()-16*c**2*sp.exp(2*x1+2*x2)/E**3)==0
print('toric ok')
# --- 2. Hopf: H=d^c_+ω_+=-d^c_-ω_-、d^cω(X,Y,Z)=-dω(JX,JY,JZ)
y=sp.symbols('y1:5',real=True); r2=sum(a*a for a in y)
Jp=sp.Matrix([[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]); Jmn=sp.Matrix([[0,-1,0,0],[1,0,0,0],[0,0,0,1],[0,0,-1,0]])
def dc(Jx):
    om=(Jx.T/r2)  # ω_ij=ω(∂i,∂j)=g(J∂i,∂j)=J[j,i]/r2
    d=lambda i,j,l: sp.diff(om[j,l],y[i])+sp.diff(om[l,i],y[j])+sp.diff(om[i,j],y[l])
    T=[[[d(i,j,l) for l in range(4)] for j in range(4)] for i in range(4)]
    return lambda i,j,l: -sum(T[a][b][e]*Jx[a,i]*Jx[b,j]*Jx[e,l] for a in range(4) for b in range(4) for e in range(4) if Jx[a,i]*Jx[b,j]*Jx[e,l]!=0)
A,B=dc(Jp),dc(Jmn)
for i,j,l in [(0,1,2),(0,1,3),(0,2,3),(1,2,3)]:
    assert sp.simplify(A(i,j,l)+B(i,j,l))==0
H=lambda i,j,l:A(i,j,l)
assert sp.simplify(sp.diff(H(1,2,3),y[0])-sp.diff(H(0,2,3),y[1])+sp.diff(H(0,1,3),y[2])-sp.diff(H(0,1,2),y[3]))==0
# 式 H=2 h^2 r1r2(r1 dr2-r2 dr1)dθ1dθ2 : (0,1,2) 成分 …球面座標で点を1つ確かめる
print('Hopf ok', sp.simplify(H(1,2,3).subs({y[0]:1,y[1]:0,y[2]:0,y[3]:0})), [sp.simplify(H(*q)*r2**2) for q in [(0,1,2),(0,1,3),(0,2,3),(1,2,3)]])
# --- 3. 超 Kähler： F=ω_I+ω_J, b=ω_K（J_+=I, J_-=J）
I=sp.Matrix([[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]);JJ=sp.Matrix([[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]]);KK=I*JJ
assert I**2==JJ**2==KK**2==-sp.eye(4)
F=I+JJ
assert -F*(I+JJ)/2==sp.eye(4) and -F*(I-JJ)/2==KK
print('HK ok; [I,J]=2K:', I*JJ-JJ*I==2*KK)
