# ゲージ理論 第3巻 担当 A の検算（§1〜§2、解答）。python3 -I check_A.py
import itertools
import numpy as np
import sympy as sp

cnt = 0
def ok(cond, name):
    global cnt
    assert bool(cond), 'NG: ' + name
    cnt += 1
    print(f'[{cnt:2d}] OK  {name}')

I = sp.I
def zero(M): return sp.simplify(sp.expand(M)) == sp.zeros(*M.shape)

# ---------- 行列の模型（本文の q_1,...,q_4） ----------
s1 = sp.Matrix([[0,1],[1,0]]); s2 = sp.Matrix([[0,-I],[I,0]]); s3 = sp.Matrix([[1,0],[0,-1]]); E2 = sp.eye(2)
q = [E2, I*s3, I*s2, -I*s1]
Z2 = sp.zeros(2)
c = [sp.Matrix(sp.BlockMatrix([[Z2, -qq.H],[qq, Z2]])) for qq in q]
ok(all(zero(c[i]*c[j]+c[j]*c[i]+(2 if i==j else 0)*sp.eye(4)) for i in range(4) for j in range(4)), 'Clifford 関係式 c_ic_j+c_jc_i=-2δ')
ok(all(zero(c[i].H+c[i]) for i in range(4)), 'c(v) は歪 Hermite')
G = -c[0]*c[1]*c[2]*c[3]
ok(zero(G-sp.diag(1,1,-1,-1)), 'Γ=-e1e2e3e4 は S^+ で +1、S^- で -1')
ok(all(qq.det()==1 and zero(qq.H*qq-E2) for qq in q), 'q_j は SU(2)')

# Fock 模型 S=Λ_C(C^2)：基底 1, f1^f2 | f1, -f2。e1=f1,e2=if1,e3=f2,e4=if2
# 基底 (1,f1,f2,f12) で ext, ext^*
def ext(a,b):   # v = a f1 + b f2
    M = sp.zeros(4)
    M[1,0]=a; M[2,0]=b; M[3,2]=a; M[3,1]=-b
    return M
fock = []
for (a,b) in [(1,0),(I,0),(0,1),(0,I)]:
    X = ext(a,b); fock.append(X-X.H)
P = sp.zeros(4)  # 新基底 (1,f12,f1,-f2) -> 旧基底
P[0,0]=1; P[3,1]=1; P[1,2]=1; P[2,3]=-1
ok(all(zero(P.inv()*fock[i]*P-c[i]) for i in range(4)), '行列の模型は指数定理1 の Fock 模型（基底 1,f12;f1,-f2）と一致')

# ---------- 2 形式の作用 ----------
def c2(B):  # B: 反対称 4x4 係数、Σ_{i<j}B_ij c_ic_j
    M = sp.zeros(4)
    for i in range(4):
        for j in range(i+1,4): M += B[i,j]*c[i]*c[j]
    return M
def form(d):
    B = sp.zeros(4)
    for (i,j),v in d.items(): B[i-1,j-1]+=v; B[j-1,i-1]-=v
    return B
w = [form({(1,2):1,(3,4):1}), form({(1,3):1,(2,4):-1}), form({(1,4):1,(2,3):1})]
wm = [form({(1,2):1,(3,4):-1}), form({(1,3):1,(2,4):1}), form({(1,4):1,(2,3):-1})]
plus = lambda M: M[:2,:2]
minus = lambda M: M[2:,2:]
ok(all(zero(plus(c2(b))) for b in wm) and all(zero(minus(c2(b))) for b in w), 'Λ^- は S^+ に、Λ^+ は S^- に 0 で作用')
ok(zero(plus(c2(w[0]))+2*I*s3) and zero(plus(c2(w[1]))+2*I*s2) and zero(plus(c2(w[2]))-2*I*s1), 'c(ω1)=-2iσ3, c(ω2)=-2iσ2, c(ω3)=2iσ1 (S^+)')
x = sp.symbols('x1:4', real=True)
T = sum((x[i]*plus(c2(w[i])) for i in range(3)), sp.zeros(2))
ok(sp.simplify((T.H*T).trace()-4*2*sum(t**2 for t in x))==0, '|c(η)|^2=4|η|^2（|ω_i|^2=2）')
ok(zero(T.H*T-4*sum(t**2 for t in x)*E2), '作用素ノルム |c(η)|_op=√2|η|')

# ---------- σ(φ) ----------
a1,a2,b1,b2,p1_,p2_,r1,r2 = sp.symbols('a1 a2 b1 b2 p1 p2 r1 r2', real=True)
al=a1+I*a2; be=b1+I*b2
phi=sp.Matrix([al,be]); n2=sp.expand((phi.H*phi)[0])
def S(ph): return sp.expand(ph*ph.H-sp.Rational(1,2)*(ph.H*ph)[0]*E2)
# σ(φ)=i(t1ω1+t2ω2+t3ω3)
ab=sp.expand(al*sp.conjugate(be))
t1=(al*sp.conjugate(al)-be*sp.conjugate(be))/4; t2=-sp.im(ab)/2; t3=-sp.re(ab)/2
Tm=I*(t1*plus(c2(w[0]))+t2*plus(c2(w[1]))+t3*plus(c2(w[2])))
ok(zero(Tm-S(phi)), 'σ(φ)=(i/4)(|α|^2-|β|^2)ω1-(i/2)Im(α\\bar β)ω2-(i/2)Re(α\\bar β)ω3')
ok(sp.simplify(2*(t1**2+t2**2+t3**2)-n2**2/8)==0, '|σ(φ)|^2=|φ|^4/8')
ok(sp.simplify((phi.H*S(phi)*phi)[0]-n2**2/2)==0, '<c(σ(φ))φ,φ>=|φ|^4/2')
psi=sp.Matrix([p1_+I*p2_, r1+I*r2])
dS=sp.expand(psi*phi.H+phi*psi.H-sp.re(sp.expand((phi.H*psi)[0]))*E2)
ok(zero(S(phi+psi)-S(phi)-dS-S(psi)), 'σ(φ+ψ)=σ(φ)+dσ_φ(ψ)+σ(ψ)')
# <c(ζ)φ,φ>=4<ζ,σ(φ)>、随伴 dσ_φ^*(ζ)=c(ζ)φ/2
z=sp.symbols('z1:4', real=True)
Cz=I*sum((z[i]*plus(c2(w[i])) for i in range(3)), sp.zeros(2))
ok(sp.simplify((phi.H*Cz*phi)[0]-4*2*(z[0]*t1+z[1]*t2+z[2]*t3))==0, '<c(ζ)φ,φ>=4<ζ,σ(φ)>')
def coef(M): # Hermite トレース 0 → (t1,t2,t3)
    return [sp.simplify((M*I*plus(c2(wi))).trace()/8) for wi in w]
cd=coef(dS)
ok(sp.simplify(2*sum(cd[i]*z[i] for i in range(3))-sp.re(sp.expand((psi.H*(Cz*phi)/2)[0])))==0, 'dσ_φ の随伴は ζ↦c(ζ)φ/2')
J=sp.Matrix(cd).jacobian([p1_,p2_,r1,r2])
ok(zero(J*J.T-n2/4*sp.eye(3)), 'dσ_φ dσ_φ^*=|φ|^2/2（|ω_i|^2=2 の基底の係数では |φ|^2/4）。φ≠0 で dσ_φ は全射')
ok(sp.simplify(J*sp.Matrix([-a2,a1,-b2,b1]))==sp.zeros(3,1), 'dσ_φ(iφ)=0')
# σ のファイバーは U(1) 軌道：問題の Hopf 写像
# ---------- R^4 の方程式 ----------
f=dict(zip([(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)], sp.symbols('F12 F13 F14 F23 F24 F34', real=True)))
FB=form({k:I*v for k,v in f.items()})
eq=plus(c2(FB))-S(phi)
F=f
e1=I*(F[1,2]+F[3,4])-sp.Rational(1,2)*I*(a1**2+a2**2-b1**2-b2**2)
sol={F[1,2]:(a1**2+a2**2-b1**2-b2**2)/2-F[3,4], F[1,3]:-sp.im(ab)+F[2,4], F[1,4]:-sp.re(ab)-F[2,3]}
ok(zero(eq.subs(sol)), 'F12+F34=(|α|^2-|β|^2)/2, F13-F24=-Im(α\\barβ), F14+F23=-Re(α\\barβ)（F=iΣF_jk）')
D=sp.symbols('D1:5', commutative=True)
row=sum((D[i]*q[i]*sp.Matrix(sp.symbols('A B')) for i in range(4)), sp.zeros(2,1))
A_,B_=sp.symbols('A B')
ok(sp.expand(row[0]-((D[0]+I*D[1])*A_+(D[2]-I*D[3])*B_))==0 and sp.expand(row[1]-(-(D[2]+I*D[3])*A_+(D[0]-I*D[1])*B_))==0, 'Dirac 作用素の成分')

# ---------- cliffiso ----------
v=sp.symbols('v1:5', real=True)
cv=sum((v[i]*q[i] for i in range(4)), sp.zeros(2))*phi
ok(sp.simplify(sp.expand((cv.H*cv)[0])-sum(t**2 for t in v)*n2)==0, '|c(a)φ|=|a||φ|')

# ---------- 概複素 ----------
def dform(d): # 複素係数
    return form(d)
dz1b=[1,-I,0,0]; dz2b=[0,0,1,-I]
def wedge(u,v_): 
    B=sp.zeros(4)
    for i in range(4):
        for j in range(4): B[i,j]=u[i]*v_[j]-u[j]*v_[i]
    return B
mu=wedge(dz1b,dz2b)
one=sp.Matrix([1,0,0,0])
c1=lambda u: sum((u[i]*c[i] for i in range(4)), sp.zeros(4))
# (0,1) 形式 θ=dz1b: c(θ)1 = √2 θ、|dz1b|=√2。f1=φ(e1)=√2(e^1)^{0,1}=dz1b/√2
ok(c1(dz1b)*one==2*sp.Matrix([0,0,1,0]), 'c(d\\bar z1)1=2f1=√2 d\\bar z1（f1=d\\bar z1/√2）')
ok(c1(dz2b)*one==-2*sp.Matrix([0,0,0,1]), 'c(d\\bar z2)1=2f2=√2 d\\bar z2')
ok(c2(mu)*one==4*sp.Matrix([0,1,0,0]), 'c(μ)1=2μ（μ=d\\bar z1∧d\\bar z2=2f12）')
ok(zero(mu-(w[1]-I*w[2])), 'd\\bar z1∧d\\bar z2=ω2-iω3')
ok(zero(c2(mu).H+c2(mu.conjugate())), 'c(μ)^*=-c(\\bar μ)')
# σ(φ) の (0,2) 部分：φ=α·1+β f12, β 形式 = β f12 = (β/2) d\bar z1 d\bar z2。σ^{0,2}=½\barα·(β/2) d\bar z...
al_=al; mu02=sp.conjugate(al)*be/4*mu
Sg=I*(t1*w[0]+t2*w[1]+t3*w[2])
ok(zero(Sg-(I*t1*w[0]+mu02-mu02.conjugate())), 'σ(φ)=(i/4)(|α|^2-|β|^2)ω+½(\\barαβ-α\\barβ)')
ok(sp.simplify(sum(sp.expand(sp.Abs(1)*mu02[i,j]*sp.conjugate(mu02[i,j])) for i in range(4) for j in range(i+1,4))-sp.expand(al*sp.conjugate(al)*be*sp.conjugate(be))/4)==0, '|σ^{0,2}|^2=|α|^2|β|^2/4')
# (1,0) は 1 を消す、c(\barθ)c(θ)
ok(c1([1,I,0,0])*one==sp.zeros(4,1), 'c(dz1)1=0')

# ---------- 電荷共役 J ----------
Jm=sp.Matrix([[0,-1],[1,0]])   # J(φ)=Jm·conj(φ)
ok(all(zero(Jm*qq.conjugate()-qq*Jm) for qq in q) and Jm*Jm==-E2, 'J=(conj のあと Jm) は q_j と可換、J^2=-1')
Jphi=Jm*phi.conjugate()
ok(zero(S(Jphi)+S(phi)), 'σ(Jφ)=-σ(φ)')

# ---------- Spin^c(4)：A_- q A_+^{-1} が SO(4) を与える ----------
rng=np.random.default_rng(0)
def rU():
    M=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); Q,_=np.linalg.qr(M); return Q
qn=[np.array(m.tolist(),dtype=complex) for m in q]
Ap=rU(); Am=rU(); Am=Am*np.sqrt(np.linalg.det(Ap)/np.linalg.det(Am))
R=np.zeros((4,4))
okk=True
for j in range(4):
    M=Am@qn[j]@np.linalg.inv(Ap)
    co=[np.trace(qn[i].conj().T@M)/2 for i in range(4)]
    okk&=max(abs(np.imag(co)))<1e-12
    R[:,j]=np.real(co)
ok(okk and np.allclose(R@R.T,np.eye(4)) and abs(np.linalg.det(R)-1)<1e-12, 'det A_+=det A_- なら SO(4) の元を与える')

# ---------- 数値：N, d ----------
def N(c2_,sg): return sp.Rational(c2_-sg,8)
def d(c2_,chi,sg): return sp.Rational(c2_-2*chi-3*sg,4)
k=sp.symbols('k')
ok(sp.expand(((2*k+1)**2-1)/8-k*(k+1)/2)==0 and sp.expand(((2*k+1)**2-9)/4-(k-1)*(k+2))==0, 'CP^2, c1=(2k+1)h: N=k(k+1)/2, d=(k-1)(k+2)')
data=[('S4',0,2,0,1,0,0),('CP2 k=0',1,3,1,1,0,1),('CP2 k=1',9,3,1,1,0,1),('CP2 k=2',25,3,1,1,0,1),('S2xS2 (2,2)',8,4,0,1,0,1),('K3 0',0,24,-16,1,0,3),('T4 0',0,0,0,1,4,3),('3CP2 (3,3,1)',19,5,3,1,0,3),('K3#CPb',-1,25,-17,1,0,3)]
for nm,cc,chi,sg,b0,bb1,bp in data:
    n_=N(cc,sg); dd=d(cc,chi,sg)
    ok(n_.is_integer and dd==2*n_-(1-bb1+bp), f'{nm}: N={n_}, d={dd}')
a,b=sp.symbols('a b')
ok(sp.expand((8*a*b-8)/4-(2*a*b-2))==0, 'S2xS2, c1=(2a,2b): N=ab, d=2ab-2')
# 3CP^2 の特性元で d>=0 の最小のもの、d=0 の数
cnt0=[v for v in itertools.product(range(-7,8,2),repeat=3) if sum(t*t for t in v)==19]
ok(len(cnt0)==24, '3CP^2: c^2=19 の特性元は 24 個（(±3,±3,±1) の並べ替え）')
# 概複素：c1=2E-K、K^2=2χ+3σ で d=E^2-KE、N=(E^2-KE)/2+(χ+σ)/4
EE,KE,chi,sg=sp.symbols('EE KE chi sg')
cc=4*EE-4*KE+2*chi+3*sg
ok(sp.expand((cc-2*chi-3*sg)/4-(EE-KE))==0 and sp.expand((cc-sg)/8-((EE-KE)/2+(chi+sg)/4))==0, 'd(s_E)=E^2-KE, N=(E^2-KE)/2+(χ+σ)/4')
ok(sp.expand((4*EE-4*KE+2*chi+3*sg).subs({EE:EE-2*KE+2*chi+3*sg,KE:2*chi+3*sg-KE},simultaneous=True)-cc)==0, 'E↔K-E で c1^2 は不変')
Tn=np.array((plus(c2(w[0]))).tolist(),dtype=complex)
ok(abs(np.linalg.norm(Tn,2)-np.sqrt(2)*np.sqrt(2))<1e-12, '|c(ω1)|_op=2=√2|ω1|')
print(f'{cnt} 項目、すべて OK')
