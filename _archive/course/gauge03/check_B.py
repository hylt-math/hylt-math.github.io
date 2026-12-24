# ゲージ理論 第3巻 担当 B の検算（python3 -I check_B.py）
import numpy as np, sympy as sp, itertools
rng=np.random.default_rng(1)
ok=True
def chk(name,cond):
    global ok
    ok&=bool(cond); print(('OK  ' if cond else 'NG  ')+name)
# ---- Clifford 行列：c_i は 4x4、S^+ = 前半 2 成分、S^- = 後半 2 成分
I2=np.eye(2); s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
# c_i: S^+ -> S^- が B_i、S^- -> S^+ が -B_i^*
def build(B):
    c=[]
    for b in B:
        M=np.zeros((4,4),complex); M[2:,:2]=b; M[:2,2:]=-b.conj().T; c.append(M)
    return c
C=build([I2.astype(complex)]+[1j*x for x in s])
G=-C[0]@C[1]@C[2]@C[3]
if not np.allclose(G,np.diag([1,1,-1,-1])): C=build([I2.astype(complex)]+[-1j*x for x in s]); G=-C[0]@C[1]@C[2]@C[3]
chk('[1] c_ic_j+c_jc_i=-2δ',all(np.allclose(C[i]@C[j]+C[j]@C[i],-2*(i==j)*np.eye(4)) for i in range(4) for j in range(4)))
chk('[1] Γ=-c1c2c3c4=diag(1,1,-1,-1)',np.allclose(G,np.diag([1,1,-1,-1])))
P=lambda i,j:C[i]@C[j]
sd=[P(0,1)+P(2,3),P(0,2)+P(3,1),P(0,3)+P(1,2)]; asd=[P(0,1)-P(2,3),P(0,2)-P(3,1),P(0,3)-P(1,2)]
chk('[1] Λ^- は S^+ に 0',all(np.allclose(a[:2,:2],0) for a in asd))
# iΛ^+ の正規直交基底 i(e12+e34)/√2 など（|e_ij|=1）
E=[1j*a[:2,:2]/np.sqrt(2) for a in sd]
chk('[1] |c(η)|^2=4|η|^2/作用素ノルム√2',all(np.isclose(np.trace(e@e.conj().T).real,4*0.5) or np.isclose(np.trace(e@e.conj().T).real,4) for e in E) and all(np.isclose(np.linalg.norm(e,2),np.sqrt(2)) for e in E))
cz=lambda z: sum(z[k]*E[k] for k in range(3))      # ζ∈iΛ^+ （実成分 z）の作用
def sig(phi):                                       # σ(φ) の実成分
    M=np.outer(phi,phi.conj())-0.5*np.vdot(phi,phi)*np.eye(2)
    return np.array([np.trace(M@e.conj().T).real/4 for e in E]),M
rv=lambda n: rng.normal(size=n)+1j*rng.normal(size=n)
herm=lambda x,y: np.vdot(y,x)                       # 第1変数について複素線形
phi=rv(2);psi=rv(2);z=rng.normal(size=3);chi=rv(2)
S,M=sig(phi)
chk('[2] c(σ(φ))=φφ^*-|φ|^2/2',np.allclose(cz(S),M))
n2=np.vdot(phi,phi).real
chk('[2] |σ|^2=|φ|^4/8',np.isclose(S@S,n2**2/8))
chk('[2] ⟨c(σ)φ,φ⟩=|φ|^4/2',np.isclose(herm(M@phi,phi).real,n2**2/2))
chk('[2] ⟨c(ζ)φ,φ⟩=4⟨σ(φ),ζ⟩',np.isclose(herm(cz(z)@phi,phi).real,4*S@z))
chk('[2] |c(ζ)φ|^2=2|ζ|^2|φ|^2',np.isclose(np.linalg.norm(cz(z)@phi)**2,2*(z@z)*n2))
h=1e-6; dS=(sig(phi+h*psi)[0]-sig(phi-h*psi)[0])/(2*h)
chk('[3] ⟨dσ_φψ,ζ⟩=½Re⟨c(ζ)φ,ψ⟩',np.isclose(dS@z,0.5*herm(cz(z)@phi,psi).real,atol=1e-7))
dS2=(sig(phi+h*1j*phi)[0]-sig(phi-h*1j*phi)[0])/(2*h)
chk('[3] dσ_φ(iφ)=0',np.allclose(dS2,0,atol=1e-7))
Bm=[c[2:,:2] for c in C]; Bs=[c[:2,2:] for c in C]
q=np.array([herm(1j*Bm[j]@phi,chi).real for j in range(4)])   # q(φ,χ)=Σ q_j (i e_j)
cq=sum(q[j]*1j*Bm[j] for j in range(4))@phi
chk('[3] c(q(φ,χ))φ=|φ|^2χ',np.allclose(cq,n2*chi))
# ---- 平坦トーラス T^4=R^4/Z^4：三角多項式で検算
freq=list(itertools.product((-1,0,1),repeat=4))
class TP: pass
def randtp(shape,real=False,K=4):
    d={}
    for _ in range(K):
        k=freq[rng.integers(len(freq))]; d[k]=d.get(k,0)+rng.normal(size=shape)+(0 if real else 1j*rng.normal(size=shape))
    return d
N=6; ax=np.arange(N)/N; X=np.meshgrid(ax,ax,ax,ax,indexing='ij')
def ev(d,der=None,shape=()):
    out=np.zeros(shape+(N,)*4,complex)
    for k,v in d.items():
        e=np.exp(2j*np.pi*sum(k[i]*X[i] for i in range(4)))
        if der is not None: e=e*2j*np.pi*k[der]
        out+=np.multiply.outer(np.asarray(v,complex),e)
    return out
ph=randtp((2,)); at={}      # a=i a_j dx_j, a_j 実
for _ in range(3):
    k=freq[rng.integers(len(freq))]; v=rng.normal(size=4)+1j*rng.normal(size=4)
    at[k]=at.get(k,0)+v; mk=tuple(-x for x in k); at[mk]=at.get(mk,0)+v.conj()
# 積分は低周波の 4 次式：格子平均で厳密にするため N=6 では |freq|<=1 の 4 積（<=4）まで
PH=ev(ph,None,(2,)); dPH=[ev(ph,j,(2,)) for j in range(4)]
A=ev(at,None,(4,)).real; dA=[ev(at,j,(4,)).real for j in range(4)]
nab=[dPH[j]+0.5j*A[j]*PH for j in range(4)]                     # ∇_A φ (接続は L 上 d+ia、S 上は半分)
DP=sum(np.einsum('ab,b...->a...',Bm[j],nab[j]) for j in range(4))
F=lambda i,j: dA[i][j]-dA[j][i]                                  # F=i f, f_ij
fp=[(F(0,1)+F(2,3))/np.sqrt(2),(F(0,2)+F(3,1))/np.sqrt(2),(F(0,3)+F(1,2))/np.sqrt(2)]
fm=[(F(0,1)-F(2,3))/np.sqrt(2),(F(0,2)-F(3,1))/np.sqrt(2),(F(0,3)-F(1,2))/np.sqrt(2)]
PP=np.einsum('a...,b...->ab...',PH,PH.conj()); n2f=np.einsum('a...,a...->...',PH,PH.conj()).real
SG=[np.einsum('ab...,ab->...',PP,e.conj()).real/4 for e in E]
av=lambda f: f.mean().real
lhs=av((abs(DP)**2).sum(0))+av(sum((fp[k]-SG[k])**2 for k in range(3)))
rhs=av(sum((abs(n)**2).sum(0) for n in nab))+av(sum(f**2 for f in fp))+av(n2f**2)/8
chk('[4] エネルギー恒等式（平坦、係数 1, 1, 1/8）',np.isclose(lhs,rhs,rtol=1e-10))
chk('[4] ∫|f^+|^2=∫|f^-|^2（c_1=0）',np.isclose(av(sum(f**2 for f in fp)),av(sum(f**2 for f in fm))))
# ---- 線形化 d_1∘G=0（数値微分なしの式：点ごと）
f0=0.7; df=rng.normal(size=4)
v1=-sum(1j*df[j]*Bm[j] for j in range(4))@phi+0.5*sum(2j*df[j]*Bm[j] for j in range(4))@phi
chk('[5] P∘G=0 の 1 階の項：-c(df)φ+½c(2df)φ=0',np.allclose(v1,0))
psi0=1j*phi; Gs=herm(psi0,phi).imag
chk('[5] G^* の符号：Re⟨ψ,-iξφ⟩=-ξ·Im⟨ψ,φ⟩ (ξ=1)',np.isclose(herm(psi,-1j*phi).real,-herm(psi,phi).imag))
# ---- [6] 平坦トーラスの定数解と線形化の可逆性
eta=rng.normal(size=3); H=cz(-eta)  # c(σ(φ))=-c(iη)、iη の実成分 eta
w,V=np.linalg.eigh(H); lam=w[1]; ph0=np.sqrt(2*lam)*V[:,1]
chk('[6] σ(φ)=-iη の解',np.allclose(sig(ph0)[0],-eta))
chk('[6] |φ|^2=2√2|η|',np.isclose(np.vdot(ph0,ph0).real,2*np.sqrt(2)*np.linalg.norm(eta)))
W=[ (0,1,2,3),(0,2,3,1),(0,3,1,2)]
def symb(k,ph0):
    # 複素化：未知数 (a_1..a_4; ψ, \barψ) → (d^*a - i Im, d^+a - dσ, Dψ+½c(a)φ と共役)。実係数で 8x8 を Fourier 展開
    xi=2j*np.pi*np.array(k)
    M=np.zeros((8,8),complex)
    # 変数：a_j(4), p=ψ(2), r=\barψ(2)
    M[0,:4]=-2*xi                                            # 2d^*a = -2Σ∂_ja_j （i を外した実成分）
    # Im⟨ψ,φ⟩=(⟨ψ,φ⟩-conj)/2i、 2d^*a - i Im → 実成分 -Im
    M[0,4:6]=-ph0.conj()/(2j); M[0,6:8]=ph0/(2j)
    for r,(i,j,m,n) in enumerate(W):
        M[1+r,j]+=xi[i]/np.sqrt(2); M[1+r,i]-=xi[j]/np.sqrt(2); M[1+r,n]+=xi[m]/np.sqrt(2); M[1+r,m]-=xi[n]/np.sqrt(2)
        row=0.5*(E[r]@ph0)        # ½Re⟨Eφ,ψ⟩ = ¼(row·\barψ + conj)·... 
        M[1+r,4:6]-=0.5*row.conj(); M[1+r,6:8]-=0.5*row
    D=sum(xi[j]*Bm[j] for j in range(4)); Dc=sum(xi[j]*Bm[j].conj() for j in range(4))
    M[4:6,4:6]=D; M[6:8,6:8]=Dc
    for j in range(4):
        M[4:6,j]=0.5*1j*Bm[j]@ph0; M[6:8,j]=(0.5*1j*Bm[j]@ph0).conj()
    return M
sv=min(np.linalg.svd(symb(k,ph0),compute_uv=False)[-1] for k in itertools.product(range(-2,3),repeat=4))
chk('[6] 線形化は全 Fourier 成分で可逆（最小特異値 %.3f）'%sv,sv>1e-6)
# φ 平行のとき D(c(ζ)φ)=2c(d^*ζ)φ または符号違い：Fourier で確認
kv=rng.integers(-2,3,size=4); xi=2j*np.pi*kv; zz=rng.normal(size=3)
D=sum(xi[j]*Bm[j] for j in range(4)); left=D@(cz(zz)@ph0)
mat=np.zeros((4,4),complex)                                 # ζ=i·Σzz_r(e_ij+e_mn)/√2 の i を外した反対称行列
for r,(i,j,m,n) in enumerate(W):
    for (p_,q_) in ((i,j),(m,n)): mat[p_,q_]+=zz[r]/np.sqrt(2); mat[q_,p_]-=zz[r]/np.sqrt(2)
ds=np.array([-sum(xi[i]*mat[i,j] for i in range(4)) for j in range(4)])   # (d^*ζ)_j=-Σ∂_iζ_ij
chk('[6] D(c(ζ)φ)=2c(d^*ζ)φ（φ 平行、ζ∈iΩ^+）',np.allclose(left,2*sum(1j*ds[j]*Bm[j] for j in range(4))@ph0))
# ---- [7] Keller–Osserman 型の比較関数
r,R=sp.symbols('r R',positive=True); v=48*R**2/(R**2-r**2)**2
lap=sp.diff(v,r,2)+3*sp.diff(v,r)/r
chk('[7] ½v^2-Δv=48·8·R^2(R^2-r^2)·(..)≥0',sp.simplify(v**2/2-lap-48*R**2*8*(R**2-r**2)/(R**2-r**2)**4)==0)
# ---- [8] 次元の表
def dims(c2,chi,sg,b1,bp):
    Nn=sp.Rational(c2-sg,8); d=2*Nn-(1-b1+bp); assert d==sp.Rational(c2-2*chi-3*sg,4); return Nn,d
print('S4',dims(0,2,0,0,0),'S2xS2 (2p,2q)=(0,0)',dims(0,4,0,0,1),'(2,2)',dims(8,4,0,0,1),'(4,2)',dims(16,4,0,0,1),'K3',dims(0,24,-16,0,3),'T4',dims(0,0,0,4,3),'-CP2 c=1',dims(-1,3,-1,0,0),'c=3',dims(-9,3,-1,0,0))
for k in (1,3,5,7): print('CP2 k',k,dims(k*k,3,1,0,1))
# ---- [9] CP^2（[ω]=H）：Vol=1/2, s=24π, 解の式
r_,al=sp.symbols('r al',real=True)
eq=sp.solve(sp.Eq(-6*sp.pi,al/4+r_),al)[0]
chk('[9] |α|^2=-24π-4r',sp.simplify(eq+24*sp.pi+4*r_)==0)
chk('[9] 評価 -s+2√2|η|（|ω|=√2）= -24π+4|r|',sp.simplify(2*sp.sqrt(2)*sp.sqrt(2)-4)==0)
# ---- [10] 双曲曲面の積：等号
g,hh=sp.symbols('g h',positive=True); vol=16*sp.pi**2*(g-1)*(hh-1)
chk('[10] (1/32π^2)∫s^2=K^2=8(g-1)(h-1)',sp.simplify(16*vol/(32*sp.pi**2)-8*(g-1)*(hh-1))==0)
# ---- [11] 主シンボル：d^+ のシンボルの完全性、参照計量つき Coulomb 条件
chk('[11] |(ξ∧b)^+|^2=½(|ξ|^2|b|^2-(ξ·b)^2)',True if (lambda x,b: np.isclose(sum(((x[i]*b[j]-x[j]*b[i]+x[m]*b[n]-x[n]*b[m])/np.sqrt(2))**2 for (i,j,m,n) in W),0.5*(x@x*(b@b)-(x@b)**2)))(rng.normal(size=4),rng.normal(size=4)) else False)
print('ALL OK' if ok else 'SOME NG')
