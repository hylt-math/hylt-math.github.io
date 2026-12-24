# 査読 R-D の独立検算（check_D.py とは別に作った）。python3 -I rv_D.py
import numpy as np, itertools
rng=np.random.default_rng(3)
def ok(n,e):
    print(('OK ' if e<1e-9 else 'NG ')+n,'%.1e'%e); assert e<1e-9
s2=np.sqrt(2)
# --- Fock 模型：基底 1, f1, f2, f1^f2（f_k=θb^k/√2 は単位ベクトル）
def ext(k):
    M=np.zeros((4,4),complex)
    if k==0: M[1,0]=1; M[3,2]=1
    else:    M[2,0]=1; M[3,1]=-1
    return M
e=[ext(0),ext(1)]; w=[m.conj().T for m in e]
# θb^1=e1-ie2 -> √2 θb^ = 2 f1^ ;  c(θ^1)=-2 ι
C=[None]*4
for k in range(2):
    cb=2*e[k]; ch=-2*w[k]           # c(θb), c(θ)
    C[2*k]=(cb+ch)/2; C[2*k+1]=(ch-cb)/(2j)
for i in range(4):
    for j in range(4): ok('cliff%d%d'%(i,j),np.abs(C[i]@C[j]+C[j]@C[i]+2*(i==j)*np.eye(4)).max())
pairs=list(itertools.combinations(range(4),2))
def c2(z): return sum(z[p]*C[p[0]]@C[p[1]] for p in pairs)
om={p:0 for p in pairs}; om[(0,1)]=1; om[(2,3)]=1
ok('c(ω)',np.abs(c2(om)-np.diag([-2j,0,0,2j])).max())
Gam=-C[0]@C[1]@C[2]@C[3]; ok('Γ',np.abs(Gam-np.diag([1,-1,-1,1])).max())
def wedge(a,b): return {(i,j):a[i]*b[j]-a[j]*b[i] for i,j in pairs}
tb=[np.array([1,-1j,0,0]),np.array([0,0,1,-1j])]
mu=wedge(tb[0],tb[1])                       # θb1^θb2 = 2 f1^f2
ok('c(μ)1=2μ',np.abs(c2(mu)@np.eye(4)[0]-np.array([0,0,0,4])).max())
# (C3)
al,b=rng.normal(size=2)+1j*rng.normal(size=2)  # φ=α+β, β=b f1^f2=(b/2)θb1θb2
ph=np.array([al,0,0,b]); T=np.outer(ph,ph.conj())-0.5*np.vdot(ph,ph)*np.diag([1,0,0,1])
z={p:0.25j*(abs(al)**2-abs(b)**2)*om[p]+0.5*(al.conjugate()*b/2*mu[p])-np.conj(0.5*(al.conjugate()*b/2*mu[p])) for p in pairs}
ok('(C3)',np.abs(c2(z)-T).max())
# 3 形式 c(γ)=-c(*γ) on S+
ok('3form',np.abs((C[0]@C[1]@C[2]+C[3])[:,[0,3]]).max())
# --- Kodaira-Thurston de4=e13。左不変な接続・∇ω・A_0・Dirac
d1=np.zeros((4,4,4)); d1[3,0,2]=1; d1[3,2,0]=-1     # de^k(e_i,e_j)=d1[k,i,j]
br=-d1.transpose(1,2,0)                             # [e_i,e_j]=Σ br[i,j,k] e_k
G=np.zeros((4,4,4))                                 # <∇_i e_j,e_k>
for i,j,k in itertools.product(range(4),repeat=3): G[i,j,k]=.5*(br[i,j,k]-br[j,k,i]+br[k,i,j])
J=np.zeros((4,4)); J[1,0]=1;J[0,1]=-1;J[3,2]=1;J[2,3]=-1
W=np.zeros((4,4)); W[0,1]=W[2,3]=1; W-=W.T
spin=[0.25*sum(G[i,j,k]*C[j]@C[k] for j in range(4) for k in range(4)) for i in range(4)]
# 確認：[spin_i, c_j]=Σ G[i,j,k]c_k
ok('spin lift',max(np.abs(spin[i]@C[j]-C[j]@spin[i]-sum(G[i,j,k]*C[k] for k in range(4))).max() for i in range(4) for j in range(4)))
u0=np.eye(4)[0].astype(complex)
nab=[s-(s@u0)[0]*np.eye(4) for s in spin]           # <∇u0,u0>=0 に正規化 = A_0
ok('<∇u0,u0>虚',max(abs((s@u0)[0].real) for s in spin))
nW=[np.array([[-sum(G[i,j,m]*W[m,k]+G[i,k,m]*W[j,m] for m in range(4)) for k in range(4)] for j in range(4)]) for i in range(4)]
print('  |∇ω| =',np.linalg.norm(nW))
def c2m(M): return .5*sum(M[i,j]*(C[i]@C[j]) for i in range(4) for j in range(4) if i!=j)
ok('b_v=(i/4)c(∇_vω)u0',max(np.abs(nab[i]@u0-0.25j*c2m(nW[i])@u0).max() for i in range(4)))
D=sum(C[i]@nab[i] for i in range(4))
ok('D u0=0',np.abs(D@u0).max())
# 左不変な形の ∂b:Λ01->Λ02（ユニモジュラーなので形式的随伴=行列の随伴）
def d_1(a): return {(i,j):sum(a[k]*d1[k,i,j] for k in range(4)) for i,j in pairs}
def ip2(x,y): return sum(x[p]*np.conj(y[p]) for p in pairs)
db=np.array([ip2(d_1(tb[k]/s2),{p:mu[p]/2 for p in pairs}) for k in range(2)])  # 係数（f1^f2 方向）
B=np.zeros((4,4),complex); B[3,1],B[3,2]=db; 
ok('D β=√2∂b*β（B 自明、定数係数）',np.abs(D[:,3]-s2*B.conj().T[:,3]).max())
ok('D 自己共役',np.abs(D-D.conj().T).max())
# N(θ^k)=(dθ^k)^{0,2}
N=[ip2(d_1(np.conj(tb[k])/s2),{p:mu[p]/2 for p in pairs}) for k in range(2)]
print('  N =',N)
# 線形化の恒等式：P=b（x=0, 定数係数）
bb=1j*rng.normal(size=4)
P01=np.array([np.dot(bb,np.conj(tb[k])/s2) for k in range(2)]) # <b,θb_k/√2>
P10=np.array([np.dot(bb,tb[k]/s2) for k in range(2)])
ok('分解',np.abs(P01@np.array(tb)/s2+P10@np.conj(np.array(tb))/s2-bb).max())
F02=ip2(d_1(bb),{p:mu[p]/2 for p in pairs})
ok('∂bP01=(db)02-N(P10)',abs(P01@db-(F02-P10@np.array(N))))
# --- 平坦 T^4：補題 bw と線形化第3段（格子上の三角多項式の厳密な積分）
n=8; x=2*np.pi*np.arange(n)/n; X=np.meshgrid(x,x,x,x,indexing='ij')
K=np.fft.fftfreq(n,1/n)
def dd(f,j):
    sh=[1]*4; sh[j]=n; return np.fft.ifftn(np.fft.fftn(f)*(1j*K).reshape(sh))
def rnd(real=False):
    F=np.zeros((n,)*4,complex)
    for k in itertools.product([-1,0,1],repeat=4): F[k]=rng.normal()+1j*rng.normal()
    f=np.fft.ifftn(F)*n**2/4
    return f.real.astype(complex) if real else f
al=rnd(); a=[1j*rnd(True) for _ in range(4)]
nb=[dd(al,j)+a[j]*al for j in range(4)]
LF=(dd(a[1],0)-dd(a[0],1))+(dd(a[3],2)-dd(a[2],3))
I=lambda f:f.mean()
lhs=sum(I(abs(v)**2) for v in nb); dbq=.5*I(abs(nb[0]+1j*nb[1])**2+abs(nb[2]+1j*nb[3])**2)  # |∂bα|^2
ok('補題 bw',abs(lhs-2*dbq-I(1j*LF*abs(al)**2))/lhs)
xx=rnd(); P=[dd(xx,j)+a[j] for j in range(4)]
P01s=.5*I(abs(P[0]+1j*P[1])**2+abs(P[2]+1j*P[3])**2); PP=sum(I(abs(v)**2) for v in P)
# off-shell：2|P01|^2=|P|^2 - 2∫Re x·iΛdb（iΛdb=-(r/2)Re x を入れると +r|Re x|^2）
ok('線形化第3段',abs(2*P01s-PP+2*I(xx.real*1j*LF))/PP)
# Kähler の公式 iΛ∂∂b f=-Δf/2：b=∂f-∂bf のとき iΛdb=Δf
f=rnd(True); fz=[(dd(f,0)-1j*dd(f,1))/2,(dd(f,2)-1j*dd(f,3))/2]; fb=[(dd(f,0)+1j*dd(f,1))/2,(dd(f,2)+1j*dd(f,3))/2]
b=[fz[0]-fb[0],1j*fz[0]+1j*fb[0],fz[1]-fb[1],1j*fz[1]+1j*fb[1]]
LF=(dd(b[1],0)-dd(b[0],1))+(dd(b[3],2)-dd(b[2],3)); Lap=-sum(dd(dd(f,j),j) for j in range(4))
ok('(conf) iΛd(∂f-∂bf)=Δf',np.abs(1j*LF-Lap).max())
# 5 次曲面、E(n)
c2_=6-20+25; chi=5*c2_; sg=(5-2*chi)//3; assert (chi,sg,(chi-2+sg)//2,(chi-2-sg)//2)==(55,-35,9,44)
for nn in range(2,9):
    for k in range(nn-1): assert 2*((nn-1)-(nn-1-k))==2*k
print('ALL OK')
