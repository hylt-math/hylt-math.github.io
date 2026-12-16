# R-C 査読の検算（numpy と math のみ）
import numpy as np, math
rng=np.random.default_rng(1)
ok=True
def chk(name,a,b,tol=1e-8):
    global ok
    good=abs(a-b)<=tol*(1+abs(b)); ok&=good
    print(f"{'OK ' if good else 'NG '}{name}: {a:.12g} vs {b:.12g}")
def expm(M):
    w,V=np.linalg.eig(M); return V@np.diag(np.exp(w))@np.linalg.inv(V)
def expm_taylor(M,terms=60):
    # scaling and squaring
    s=max(0,int(np.ceil(np.log2(max(1e-300,np.linalg.norm(M,1)))))+1)
    X=M/2**s; R=np.eye(len(M),dtype=complex); T=np.eye(len(M),dtype=complex)
    for k in range(1,terms):
        T=T@X/k; R=R+T
    for _ in range(s): R=R@R
    return R
# ---- 1. 補題 C:lem:famlift (c)(d)：有限次元化（Fourier モード |k|<=K、Y 側は N 次 Hermite 行列）で Grassmann 代数を直接計算
import os
N=2; K=6; t=float(os.environ.get("RVT","0.37")); phi=0.23
def herm(n):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); return (X+X.conj().T)/2
A0=herm(N); A1=herm(N); r=0.4
A=A0+r*A1; Ad=A1
ks=np.arange(-K,K+1); M=len(ks)
I_N=np.eye(N); I_M=np.eye(M)
delta=np.kron(np.diag(1j*(ks+phi)),I_N)   # δ_φ on L^2(S^1)⊗C^N
AA=np.kron(I_M,A); AD=np.kron(I_M,Ad)
d=M*N; Z=np.zeros((d,d))
D=np.block([[Z,-delta+AA],[delta+AA,Z]])         # D(a,b)=(-δb+Ab, δa+Aa)
sig=np.block([[Z,-np.eye(d)],[np.eye(d),Z]])     # σ̂(a,b)=(-b,a)
Dd=np.block([[Z,AD],[AD,Z]])                      # Ḋ(a,b)=(Ȧb,Ȧa)
eps=np.diag(np.r_[np.ones(d),-np.ones(d)])        # grading
V=2*d
# exterior algebra basis: 1, dphi, dr, dphi^dr  (index 0..3), degree
deg=[0,1,1,2]
def Lform(which):  # left mult by dphi(which=1) or dr(which=2) on Λ⊗V
    Mx=np.zeros((4*V,4*V),dtype=complex)
    tab={1:{0:(1,1),2:(3,1)},2:{0:(2,1),1:(3,-1)}}
    for src,(dst,sgn) in tab[which].items():
        Mx[dst*V:(dst+1)*V,src*V:(src+1)*V]=sgn*np.eye(V)
    return Mx
def Lop(T,odd):  # endomorphism of V acting on ω⊗v : (-1)^{|T||ω|} ω⊗Tv
    Mx=np.zeros((4*V,4*V),dtype=complex)
    for i in range(4):
        s=(-1)**deg[i] if odd else 1
        Mx[i*V:(i+1)*V,i*V:(i+1)*V]=s*T
    return Mx
Lphi=Lform(1); Lr=Lform(2)
Bsq=t*Lop(D@D,False)+np.sqrt(t)*(1j*Lphi@Lop(sig,True)+Lr@Lop(Dd,True))
E=expm_taylor(-Bsq)
def comp(Op,idx):  # coefficient (End V) of basis form idx in Op applied to 1⊗v
    return Op[idx*V:(idx+1)*V,0:V]
def strV(T): return np.trace(eps@T)
# η̃ = φ str( (1/2√t) D e^{-B^2} )
X=Lop(D,True)@E/(2*np.sqrt(t))
eta_phi=strV(comp(X,1))/(2j*np.pi); eta_r=strV(comp(X,2))/(2j*np.pi)
w,U=np.linalg.eigh(A)
G=np.sum(w*np.exp(-t*w**2)); H=np.real(np.trace(Ad@U@np.diag(np.exp(-t*w**2))@U.conj().T))
Th=np.sum(np.exp(-t*(ks+phi)**2)); Tht=np.sum((ks+phi)*np.exp(-t*(ks+phi)**2))
chk("famlift(c) dphi",eta_phi.real,Th*G/(2*np.pi)); chk("famlift(c) dphi imag",eta_phi.imag,0)
chk("famlift(c) dr",eta_r.real,-Tht*H/(2*np.pi))
ch2=strV(comp(E,3))/(2j*np.pi)
chk("famlift(d) dphi^dr",ch2.real,t/np.pi*Th*H); chk("famlift(d) imag",ch2.imag,0)
# ---- 2. 定理 C:thm:BF(c)：∂_r G = (1+2t∂_t) H（有限差分）
def GH(rr,tt):
    w,U=np.linalg.eigh(A0+rr*A1)
    return np.sum(w*np.exp(-tt*w**2)), np.real(np.trace(A1@U@np.diag(np.exp(-tt*w**2))@U.conj().T))
h=1e-5
dG=(GH(r+h,t)[0]-GH(r-h,t)[0])/(2*h); dH=(GH(r,t+h)[1]-GH(r,t-h)[1])/(2*h)
chk("BF(c) finite-dim",dG,GH(r,t)[1]+2*t*dH,1e-6)
# ---- 3. Θ_0(t) >= (√π-1) t^{-1/2}
for tt in [1e-3,0.01,0.1,0.5,1.0]:
    th=1+2*sum(math.exp(-tt*k*k) for k in range(1,4000))
    good=th>=(math.sqrt(math.pi)-1)/math.sqrt(tt); ok&=good
print("OK  Theta lower bound" if good else "NG Theta lower bound")
# ---- 4. Poisson と η_{A_a}(0)=1-2a（問 C_erfc(2) の T=1 の式で）
def Tht_poisson(a,tt):
    return 2*math.pi**1.5/tt**1.5*sum(l*math.sin(2*math.pi*l*a)*math.exp(-math.pi**2*l*l/tt) for l in range(1,60))
for a in [0.13,0.5,0.77]:
    tt=0.7
    direct=sum((k+a)*math.exp(-tt*(k+a)**2) for k in range(-200,201))
    chk(f"Poisson a={a}",direct,Tht_poisson(a,tt),1e-10)
    # ∫_0^1 t^{-1/2} Θ̃ dt：t=x^2 で 2∫_0^1 Θ̃(x^2)dx
    n=4000; xs=(np.arange(n)+0.5)/n
    integ=2*np.sum([Tht_poisson(a,x*x) if x>0.05 else 0.0 for x in xs])/n
    tail=sum(math.copysign(1,k+a)*math.erfc(abs(k+a)) for k in range(-200,201) if k+a!=0)
    chk(f"eta(0) a={a}",integ/math.sqrt(math.pi)+tail,1-2*a,1e-6)
# ---- 5. c(0) と鋸歯状波
chk("c(0)*pi(1-2a)/2 at a=0.3",2*math.pi**1.5*math.pi**-2/math.sqrt(math.pi)*(math.pi-2*math.pi*0.3)/2,1-0.6)
# ---- 6. S^1 の τ：str_{E/S}((i/2π)ω̇) with Γ=ε
gam=-1j; sigh=np.array([[0,-1],[1,0]]); ctheta=np.array([[0,gam],[gam,0]])
Gamma=1j*(-sigh)@ctheta   # Γ=i c(e1)c(e2), e1=-∂_u（外向き）, e2=∂_θ
chk("Gamma=eps (++)",Gamma[0,0].real,1); chk("Gamma=eps (--)",Gamma[1,1].real,-1)
epsE=np.diag([1,-1]); omdot=1j*np.eye(2)
tau=0.5*np.trace(epsE@Gamma@(1j/(2*np.pi)*omdot))*2*np.pi
chk("int_S1 tau",tau.real,-1)
# ---- 7. 変分公式 ξ_r：有限次元 ξ=#{λ>=0}-N/2 と sf
print("ALL OK" if ok else "SOME NG")
