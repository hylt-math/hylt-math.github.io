# 一般化幾何 第5巻 の例の検算（sympy）。python3 -I check.py
import sympy as sp, itertools, random
from sympy import Rational as Q
random.seed(1)
# ---------- Dorfman 括弧（座標ベクトル (X; xi)、H は 3 形式の成分関数）
def dorf(x,y,co,H=None):
    n=len(co);X,xi=x[:n],x[n:];Y,et=y[:n],y[n:]
    V=[sum(X[j]*sp.diff(Y[i],co[j])-Y[j]*sp.diff(X[i],co[j]) for j in range(n)) for i in range(n)]
    W=[]
    for i in range(n):
        lie=sum(X[j]*sp.diff(et[i],co[j])+et[j]*sp.diff(X[j],co[i]) for j in range(n))
        idxi=sum(Y[j]*(sp.diff(xi[i],co[j])-sp.diff(xi[j],co[i])) for j in range(n))
        h=0
        if H: h=sum(-H(j,k,i)*X[j]*Y[k] for j in range(n) for k in range(n)) # i_X i_Y H=-H(X,Y,.)
        W.append(lie-idxi+h)
    return [sp.expand(a) for a in V+W]
def ip2(x,y):
    n=len(x)//2; return sum(x[i]*y[n+i]+x[n+i]*y[i] for i in range(n))
# ---------- 1. 定理 B:thm:MC：T(x_e,y_e,z_e)=(d_L e+1/2[e,e])(x,y,z)。L=Γ_σ, L'=T, ε=τ と、L=T, L'=Γ_σ, ε=ω
def rnd(co): return sum(random.randint(-2,2)*m for m in [1]+list(co)+[a*b for a in co for b in co])
co=sp.symbols('x1:4'); n=3
def bs(P,xi): return [sum(xi[i]*P[i][j] for i in range(n)) for j in range(n)]
def skew(f):
    M=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1,n): M[i][j]=f(i,j);M[j][i]=-M[i][j]
    return M
def jac(P,i,j,k): return sum(P[a][l]*sp.diff(P[b][c],co[l])*1 for a,b,c in((i,j,k),(j,k,i),(k,i,j)) for l in range(n))
F=rnd(co)*1+co[0]**3
# σ=ι_dF Θ は Poisson
s=[[0,sp.diff(F,co[2]),-sp.diff(F,co[1])],[-sp.diff(F,co[2]),0,sp.diff(F,co[0])],[sp.diff(F,co[1]),-sp.diff(F,co[0]),0]]
assert sp.expand(jac(s,0,1,2))==0
tau=skew(lambda i,j:rnd(co))
tot=[[s[i][j]+tau[i][j] for j in range(n)] for i in range(n)]
e=lambda i:[1 if a==i else 0 for a in range(n)]
G=[bs(tot,e(i))+e(i) for i in range(n)]
assert sp.expand(ip2(dorf(G[0],G[1],co),G[2])-jac(tot,0,1,2))==0
# L=T, L'=Γ_σ: 左辺は T テンソル、右辺は 3 形式 dω+1/2[ω,ω]_σ（分解式 [a∧b,c∧d] で計算）
om=skew(lambda i,j:rnd(co))
Lw=[]
for i in range(n):
    iw=[om[i][j] for j in range(n)]; v=bs(s,iw); Lw.append([v[a]+e(i)[a] for a in range(n)]+iw)
lhs=sp.expand(ip2(dorf(Lw[0],Lw[1],co),Lw[2]))
dom=sp.diff(om[1][2],co[0])+sp.diff(om[2][0],co[1])+sp.diff(om[0][1],co[2])
def cot(a,b): # [a,b]_σ
    r=dorf(bs(s,a)+list(a),bs(s,b)+list(b),co); return r[n:]
def wedge3(a,b,c): return sp.expand(sp.Matrix([a,b,c]).det())
terms=[([om[i][j]*t for t in e(i)],e(j)) for i in range(n) for j in range(i+1,n)]
br=0
for a1,a2 in terms:
    for b1,b2 in terms:
        A=[a1,a2];B=[b1,b2]
        for i in range(2):
            for j in range(2): br+=(-1)**(i+j)*wedge3(cot(A[i],B[j]),A[1-i],B[1-j])
assert sp.expand(lhs-dom-Q(1,2)*br)==0
print('MC 方程式 (符号込み): ok')
# ---------- 2. CP^2：余核の次元と三角形
z=sp.symbols('z0:3')
mons=[z[0]**a*z[1]**b*z[2]**(3-a-b) for a in range(4) for b in range(4-a)]
def cok(F):
    rows=[]
    for i in range(3):
        for j in range(3):
            g=sp.expand(z[i]*sp.diff(F,z[j])-(F if i==j else 0))
            p=sp.Poly(g,*z); rows.append([p.coeff_monomial(m) for m in mons])
    return 10-sp.Matrix(rows).rank()
print('dim H^2:',[cok(F) for F in (z[0]**3+z[1]**3+z[2]**3, z[0]*z[2]**2-z[1]**2*(z[1]+z[0]), z[0]*(z[1]*z[2]-z[0]**2), z[0]*z[1]*z[2])],'（表は 2,2,3,4）')
# ---------- 3. β_F は Poisson で p_*β_F=σ_F
c=sp.symbols('c0:10');F=sum(a*m for a,m in zip(c,mons));Fi=[sp.diff(F,t) for t in z]
B=[[0,Fi[2],-Fi[1]],[-Fi[2],0,Fi[0]],[Fi[1],-Fi[0],0]]
co=z; assert sp.expand(jac(B,0,1,2))==0
pb=lambda f,g:sum(Q(1,3)*B[i][j]*sp.diff(f,z[i])*sp.diff(g,z[j]) for i in range(3) for j in range(3))
assert sp.simplify(pb(z[1]/z[0],z[2]/z[0])-F/z[0]**3)==0
print('β_F: ok')
# トーリック
la=skew(lambda i,j:sp.Symbol('l%d%d'%(i,j)))
pbt=lambda f,g:sum(la[i][j]*z[i]*z[j]*sp.diff(f,z[i])*sp.diff(g,z[j]) for i in range(3) for j in range(3))
assert sp.simplify(pbt(z[1]/z[0],z[2]/z[0])-(la[1][2]-la[1][0]-la[0][2])*z[1]*z[2]/z[0]**2)==0
print('トーリックの式: ok')
# ---------- 4. 数値：J_β の簡約（C^3→CP^2, S^5 の点）で L_red=L_σ
import numpy as np
rng=np.random.default_rng(0)
def Jgc(J,P): # [[-J,P#],[0,J^*]]
    n=J.shape[0]; return np.block([[-J,P],[np.zeros((n,n)),J.T]])
cf=rng.normal(size=10)+1j*rng.normal(size=10)
Fn=sum(a*m for a,m in zip([sp.sympify(complex(v)) for v in cf],mons))
gr=[sp.lambdify(z,sp.diff(Fn,t)) for t in z]; Fl=sp.lambdify(z,Fn)
for _ in range(3):
    p=rng.normal(size=3)+1j*rng.normal(size=3); p/=np.linalg.norm(p)
    g=[f(*p) for f in gr]
    b=np.array([[0,g[2],-g[1]],[-g[2],0,g[0]],[g[1],-g[0],0]])/3
    # 複素化接空間の基底 (∂z,∂zb)、余接 (dz,dzb)。L_β: ∂zb_j と b#dz_i+dz_i
    Lb=[]
    for j in range(3): v=np.zeros(12,complex); v[3+j]=1; Lb.append(v)
    for i in range(3): v=np.zeros(12,complex); v[:3]=b[i]; v[6+i]=1; Lb.append(v)
    Lb=np.array(Lb)
    X=np.concatenate([-1j*p,1j*p.conj(),np.zeros(6)]) ; dm=np.concatenate([np.zeros(6),-p.conj()/2,-p/2])
    pair=lambda a,bb:a[:6]@bb[6:]+a[6:]@bb[:6]
    C=np.array([[pair(l,X),pair(l,dm)] for l in Lb])
    _,sv,Vh=np.linalg.svd(C.T); N=Vh[2:].conj()@Lb  # L∩K^⊥（4 次元）
    # アフィン座標 x=z1/z0,y=z2/z0 への射影
    D=np.array([[-p[1]/p[0]**2,1/p[0],0],[-p[2]/p[0]**2,0,1/p[0]]])
    x,y=p[1]/p[0],p[2]/p[0]; f=Fl(1,x,y)
    # 期待する L_σ と比べる：各元の (dp(Y); ζ) が σ#ζ+T^{0,1} に入るか。ζ は 1 形式を p^*ζ+K で表す
    for v in N:
        Yh=D@v[:3]; Pb=np.zeros((6,6),complex)
        # v の 1 形式部分 = D^T ζ' (dz)+ conj + a dm ; X 成分も引く
        A=np.zeros((6,5),complex);A[:3,:2]=D.T;A[3:,2:4]=D.conj().T;A[:,4]=dm[6:]
        sol,res,rk,_=np.linalg.lstsq(A,v[6:],rcond=None)
        assert np.linalg.norm(A@sol-v[6:])<1e-9
        ze=sol[:2]; assert np.linalg.norm(sol[2:4])<1e-9
        assert np.linalg.norm(Yh-np.array([-f*ze[1],f*ze[0]]))<1e-8
print('S^5/S^1 の簡約 L_red=L_σ（数値）: ok')
# ---------- 5. T^4→T^2
lam,nu=0.7,-1.3
W=np.zeros((4,4));W[0,2]=1;W[2,0]=-1;W[1,3]=1;W[3,1]=-1 # i_Yω=Y@W
Lw=np.array([np.concatenate([np.eye(4)[i],-1j*W[i]]) for i in range(4)])
xk=np.array([1,0,0,0, 0,0,nu,lam]);dx2=np.array([0]*4+[0,1,0,0])
pr=lambda a,b:a[:4]@b[4:]+a[4:]@b[:4]
C=np.array([[pr(l,xk),pr(l,dx2)] for l in Lw]);_,_,Vh=np.linalg.svd(C.T);N=Vh[2:].conj()@Lw
V=N[:,2:4]; print('T^4: rank π(L_red)=',np.linalg.matrix_rank(V,1e-9),' 比 Y3/Y4=',[v[0]/v[1] for v in V if abs(v[1])>1e-9][:1],'式:',-lam/(nu+1j))
# ---------- 6. Hopf の商の括弧
x1,y1,x2,y2=sp.symbols('x1 y1 x2 y2',real=True);cc=(x1,y1,x2,y2)
pbs=lambda f,g:sp.expand(sum(sp.diff(f,a)*sp.diff(g,b)-sp.diff(f,b)*sp.diff(g,a) for a,b in((x1,y1),(x2,y2))))
w=sp.expand((x1-sp.I*y1)*(x2+sp.I*y2));u1,u2=sp.expand(sp.re(w)),sp.expand(sp.im(w));u3=(x1**2+y1**2-x2**2-y2**2)/2
assert pbs(u1,u2)==sp.expand(2*u3) and pbs(u2,u3)==sp.expand(2*u1) and pbs(u3,u1)==sp.expand(2*u2)
print('Hopf: ok')
