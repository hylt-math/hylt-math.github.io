# 指数定理 第6巻 担当 C 検算スクリプト (§4, §6)
import numpy as np, mpmath as mp
from scipy.linalg import expm
rng = np.random.default_rng(1)
def herm(N):
    X = rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)); return (X+X.conj().T)/2

# --- 1. 持ち上げ族の超接続：Grassmann 代数で e^{-B_t^2} を計算し補題 famlift (c)(d) を確認 ---
K, N = 6, 4
ks = np.arange(-K, K+1)
A0, A1 = herm(N), herm(N)
def Aof(r): return A0 + r*A1            # A_r, Adot = A1
I2K = np.eye(len(ks))
def blocks(phi, r):
    A = Aof(r); dl = np.diag(1j*(ks+phi)); Z = np.zeros((len(ks)*N,)*2)
    Dl = np.kron(dl, np.eye(N)); AA = np.kron(I2K, A); Ad = np.kron(I2K, A1)
    # V = F^+ + F^-, D(a,b) = (-δ b + A b, δ a + A a)
    D = np.block([[Z, -Dl+AA],[Dl+AA, Z]])
    sig = np.block([[Z, -np.eye(len(Z))],[np.eye(len(Z)), Z]])
    Dd = np.block([[Z, Ad],[Ad, Z]])
    gr = np.diag(np.r_[np.ones(len(Z)), -np.ones(len(Z))])
    return D, sig, Dd, gr
# Λ(dφ,dr): 基底 [1, dφ, dr, dφ∧dr]
ext_phi = np.zeros((4,4)); ext_phi[1,0]=1; ext_phi[3,2]=1      # dφ∧
ext_r = np.zeros((4,4)); ext_r[2,0]=1; ext_r[3,1]=-1           # dr∧ (dr∧dφ = -dφ∧dr)
eps = np.diag([1,-1,-1,1])
def Bsq(phi, r, t):
    D, sig, Dd, gr = blocks(phi, r)
    return (t*np.kron(np.eye(4), D@D) + 1j*np.sqrt(t)*np.kron(ext_phi@eps, sig)
            + np.sqrt(t)*np.kron(ext_r@eps, Dd)), D, gr
def comp(M, row, dimV):   # 1 -> row 成分
    return M[row*dimV:(row+1)*dimV, 0:dimV]
def Theta(phi,t): return np.sum(np.exp(-t*(ks+phi)**2))
def Thetat(phi,t): return np.sum((ks+phi)*np.exp(-t*(ks+phi)**2))
def G(r,t):
    w,v = np.linalg.eigh(Aof(r)); return np.sum(w*np.exp(-t*w**2))
def H(r,t):
    w,v = np.linalg.eigh(Aof(r)); return np.real(np.sum(np.diag(v.conj().T@A1@v)*np.exp(-t*w**2)))
phi, r, t = 0.31, 0.17, 2.5   # t 大で Θ~ が小さくなりすぎないように
M, D, gr = Bsq(phi, r, t); E = expm(-M); dV = D.shape[0]
ch2 = np.trace(gr@comp(E,3,dV))                 # str の dφ∧dr 係数（φ 正規化前）
print("ch2:", ch2, " 予想 2it Θ H =", 2j*t*Theta(phi,t)*H(r,t))
DE = np.kron(eps, D)/(2*np.sqrt(t)) @ E
eta_phi = np.trace(gr@comp(DE,1,dV)); eta_r = np.trace(gr@comp(DE,2,dV))
print("eta dφ:", eta_phi, " 予想 iΘG =", 1j*Theta(phi,t)*G(r,t))
print("eta dr:", eta_r, " 予想 -iΘ~H =", -1j*Thetat(phi,t)*H(r,t))
# 超越公式 ∂_t ch2 = -(dη)_{φr} を差分で（φ 正規化前の str のまま）
def etas(phi,r,t):
    M,D,gr = Bsq(phi,r,t); E=expm(-M); DE=np.kron(eps,D)/(2*np.sqrt(t))@E; dV=D.shape[0]
    return np.trace(gr@comp(DE,1,dV)), np.trace(gr@comp(DE,2,dV)), np.trace(gr@comp(E,3,dV))
h=1e-5
dtch = (etas(phi,r,t+h)[2]-etas(phi,r,t-h)[2])/(2*h)
# η = f dφ + g dr,  dη = (∂_φ g - ∂_r f) dφ∧dr
dg = (etas(phi+h,r,t)[1]-etas(phi-h,r,t)[1])/(2*h); df=(etas(phi,r+h,t)[0]-etas(phi,r-h,t)[0])/(2*h)
print("transgression: ∂_t ch2 =", dtch, "  -(dη) =", -(dg-df))

# --- 2. 有限次元で ∂_r G = (1+2t∂_t) H ---
dG = (G(r+h,t)-G(r-h,t))/(2*h); dH=(H(r,t+h)-H(r,t-h))/(2*h)
print("∂rG =", dG, " (1+2t∂t)H =", H(r,t)+2*t*dH)

# --- 3. Θ_0(t) >= (sqrt(pi)-1) t^{-1/2} (0<t<=1) ---
ok=all(float(mp.jtheta(3,0,mp.e**(-tt)))>=(np.sqrt(np.pi)-1)/np.sqrt(tt) for tt in np.linspace(1e-3,1,400))
print("Θ下界:", ok)

# --- 4. 円周：Poisson、η(0)=1-2a、ξ=1/2-{a} ---
mp.mp.dps=30
def GS1(a,t): return mp.nsum(lambda k:(k+a)*mp.e**(-t*(k+a)**2),[-mp.inf,mp.inf])
def GS1p(a,t): return 2*mp.pi**1.5/t**1.5*mp.nsum(lambda l:l*mp.sin(2*mp.pi*l*a)*mp.e**(-mp.pi**2*l**2/t),[1,mp.inf])
print("Poisson:", GS1(0.3,0.7), GS1p(0.3,0.7))
for a in [0.1,0.3,0.75]:
    I = mp.quad(lambda t: t**-0.5*(GS1p(a,t) if t<1 else GS1(a,t)),[0,1,mp.inf])/mp.sqrt(mp.pi)
    hz = mp.zeta(0,a)-mp.zeta(0,1-a)
    print(f"a={a}: η(0) Mellin={mp.nstr(I,12)}  Hurwitz={mp.nstr(hz,12)}  1-2a={1-2*a}")
x=1.3; print("鋸歯:", mp.nsum(lambda l: mp.sin(l*x)/l,[1,mp.inf]), (mp.pi-x)/2)
# 小さい t での G = O(t^{1/2})：S^1 では指数的に小さい
print("G(a=0.3,t=0.05) =", GS1p(0.3,0.05))

# --- 5. 円周：erfc 表示（問 C_erfc）と ξ の傾き -1、sf = floor(a1)-floor(a0) ---
def eta0_erfc(a, T, K=4000):
    lam = np.arange(-K, K+1) + a; lam = lam[lam != 0]
    from scipy.special import erfc
    loc = float(mp.quad(lambda t: t**-0.5*GS1p(a,t), [0,T]))/np.sqrt(np.pi)
    return loc + np.sum(np.sign(lam)*erfc(np.sqrt(T)*np.abs(lam)))
for T in [0.05, 0.5, 2.0]:
    print(f"erfc 表示 a=0.3 T={T}:", eta0_erfc(0.3, T), " (1-2a=0.4)")
def xi(a): return 0.5 - (a - np.floor(a))
for a0, a1 in [(-0.7, 2.2), (0.0, 1.0), (0.3, 0.9), (-1.0, 0.0)]:
    sf_direct = sum(1 for k in range(-50, 50) if k + a0 < 0 <= k + a1)
    print(f"sf[{a0},{a1}] 直接={sf_direct}  ξ差+∫1={xi(a1)-xi(a0)+(a1-a0):.6f}")

# --- 6. 有限次元：ξ = #{λ>=0} - N/2、η = π^{-1/2}∫ t^{-1/2} G ---
B = herm(5); w = np.linalg.eigvalsh(B)
Gf = lambda t: np.sum(w*np.exp(-t*w**2))
I = float(mp.quad(lambda t: t**-0.5*Gf(float(t)), [0,1,mp.inf]))/np.sqrt(np.pi)
print("有限次元 η:", I, np.sum(np.sign(w)))

# --- 7. Kato の例：S(r)=Σ λ^2 の微分 ---
for Adot in [np.diag([1.,-1.]), np.array([[0.,1.],[1.,0.]])]:
    r=0.3; w,v=np.linalg.eigh(r*Adot)
    print("Kato:", sum(2*w[i]*(v[:,i]@Adot@v[:,i]) for i in range(2)), 4*r)
