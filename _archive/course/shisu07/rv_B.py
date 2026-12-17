# R-B 査読の検算（numpy・fractions・標準ライブラリのみ）。python3 rv_B.py で ALL OK
import numpy as np, math, cmath
from fractions import Fraction as Fr
ok=True
def chk(name,c,info=""):
    global ok
    print(("OK  " if c else "NG  ")+name+("  "+info if info else "")); ok&=bool(c)
trapz=getattr(np,"trapezoid",None) or np.trapz
# 複素ガンマ（Lanczos, g=7）
_p=[0.99999999999980993,676.5203681218851,-1259.1392167224028,771.32342877765313,
    -176.61502916214059,12.507343278686905,-0.13857109526572012,9.9843695780195716e-6,1.5056327351493116e-7]
def cgamma(z):
    z=complex(z)
    if z.real<0.5: return math.pi/(cmath.sin(math.pi*z)*cgamma(1-z))
    z-=1; s=_p[0]
    for i in range(1,9): s+=_p[i]/(z+i)
    t=z+7.5
    return math.sqrt(2*math.pi)*t**(z+0.5)*cmath.exp(-t)*s
# B_gamma (a): ||x^{-al}e^{-x}||^2 = 2^{2al} Gamma(-2al)（al<0）
for al in [-0.75,-0.3]:
    s=np.linspace(-40,8,400001); xx=np.exp(s)   # dx/x = ds
    v=trapz(xx**(-2*al)*np.exp(-2*xx),s)
    chk(f"B_gamma(a) norm al={al}",abs(v-2**(2*al)*math.gamma(-2*al))<1e-6)
# Mellin of e^{-x} at lambda = xi + i eta equals Gamma(-i lambda)
for lamb in [0.7+1.3j,-2+0.4j]:
    s=np.linspace(-40,6,400001); xx=np.exp(s)
    M=trapz(xx**(-1j*lamb)*np.exp(-xx),s)
    chk(f"B_gamma(a) Mellin lam={lamb}",abs(M-cgamma(-1j*lamb))<1e-6)
# (b) residues at lam=-in: i(-1)^n/n!, Taylor term
for n in range(5):
    h=1e-6; l0=-1j*n
    r=h*cgamma(-1j*(l0+h))
    chk(f"B_gamma(b) residue n={n}",abs(r-1j*(-1)**n/math.factorial(n))<1e-4)
    chk(f"B_gamma(b) term n={n}",abs((-1j)*(1j*(-1)**n/math.factorial(n))-(-1)**n/math.factorial(n))<1e-15)
# (c) int |Gamma(a+i xi)|^2 = 2pi 2^{-2a} Gamma(2a)
for a in [0.5,1.0,1.7]:
    xs=np.linspace(-60,60,240001)
    I=trapz(np.array([abs(cgamma(a+1j*q))**2 for q in xs]),xs)
    chk(f"B_gamma(c) a={a}",abs(I-2*math.pi*2**(-2*a)*math.gamma(2*a))<1e-6,f"{I:.10f}")
chk("B_gamma(c) |G(1/2+i xi)|^2 = pi/cosh",all(abs(abs(cgamma(0.5+1j*q))**2-math.pi/math.cosh(math.pi*q))<1e-10 for q in [0,0.3,1.1,2.5]))
# Hbcyl(b): sum_a xi^{2a}(1+nu)^{k-a} in [2^{-k},1]*(1+xi^2+nu)^k ; eq:binom
good=True
for k in range(6):
    for X in [Fr(0),Fr(3,10),Fr(2),Fr(15,2)]:
        for nu in [Fr(0),Fr(1),Fr(21,5)]:
            S=sum(X**(2*j)*(1+nu)**(k-j) for j in range(k+1)); F=(1+X*X+nu)**k
            B=sum(math.comb(k,j)*X**(2*j)*(1+nu)**(k-j) for j in range(k+1))
            good&= (Fr(1,2**k)*F<=S<=F) and B==F
chk("Hbcyl(b) ratio and eq:binom (exact)",good)
# paramnorm: (1+xi^2)^j xi^{2a}(1+nu)^{s-a+r-j} <= (1+xi^2+nu)^{s+r}
rng=np.random.default_rng(0); good=True
for _ in range(3000):
    X=rng.uniform(0,20); nu=rng.uniform(0,50); s=rng.integers(0,4); r=rng.integers(0,4); j=rng.integers(0,r+1); a=rng.integers(0,s+1)
    good&=(1+X*X)**j*X**(2*a)*(1+nu)**(s-a+r-j)<=(1+X*X+nu)**(s+r)*(1+1e-12)
chk("paramnorm pointwise inequality",good)
# Peetre
A=rng.normal(size=(20000,3))*5; A[:,2]=abs(A[:,2])
chk("Peetre",np.all(1+A[:,0]**2+A[:,2]<=2*(1+A[:,1]**2+A[:,2])*(1+(A[:,0]-A[:,1])**2)+1e-9))
# Agmon step 5: A^{q-1} <= eps A^q + eps^{-(q-1)} for A>=1
good=True
for q in range(1,6):
    for eps in [0.5,0.1,0.01]:
        for Av in np.linspace(1,1e4,20001): good&= Av**(q-1)<=eps*Av**q+eps**(-(q-1))+1e-9
chk("Agmon absorption inequality",good)
# cutoffs chi_T, tilde chi_T
def psi(s):
    s=np.asarray(s,float); f=lambda u: np.where(u>0,np.exp(-1/np.where(u>0,u,1)),0.0)
    return f(s)/(f(s)+f(1-s))
t=np.linspace(-3,12,30001); T=3
ch=psi(t-T)-psi(t-T-1); tch=psi(2*(t-T)+2)-psi(2*(t-T)-5)
chk("chi_T >=0, supp [T,T+2]",np.all(ch>=-1e-15) and np.all(ch[(t<T)|(t>T+2)]==0))
chk("tilde chi_T supp [T-1,T+3], =1 on [T-1/2,T+5/2]",np.all(tch[(t<T-1)|(t>T+3)]==0) and np.allclose(tch[(t>=T-.5)&(t<=T+2.5)],1))
cnt=sum((psi(t-S)-psi(t-S-1)>0).astype(int) for S in range(-5,14)); chk("chi overlap <= 2",cnt.max()<=2)
cnt=sum((psi(2*(t-S)+2)-psi(2*(t-S)-5)>0).astype(int) for S in range(-5,14)); chk("tilde chi overlap <= 4",cnt.max()<=4)
tel=(1-psi(t-4))+sum(psi(t-S)-psi(t-S-1) for S in range(4,14)); m=t<14
chk("partition of unity eq:pou",np.allclose(tel[m],1))
# B_agmon(c): (n/2) int_{-1/n}^{1/n} dxi/(xi^2+d^2) -> 1/d^2  (exact: n/d*atan(1/(nd)))
d=1/3
vals=[n/d*math.atan(1/(n*d)) for n in [10,100,1000,10**5]]
chk("B_agmon(c) limit 1/d^2",abs(vals[-1]-1/d**2)<1e-6)
# B_agmon(a)(b): |i xi + eta + mu|^2 = xi^2 + (eta+mu)^2 ; norm of inverse
specA=np.array([-2.5,-1,0.4,3])
for xi_,eta_ in [(0.3,0.7),(0,1.2),(2,-0.4)]:
    nrm=max(1/abs(1j*xi_+eta_+specA)); exp=(xi_**2+min(abs(-eta_-specA))**2)**-0.5
    chk(f"B_agmon(b) xi={xi_},eta={eta_}",abs(nrm-exp)<1e-12)
# B_blap(b): ||Delta u_n|| = n^{-2}||phi''||
def bump(s): return np.where((s>1)&(s<2),np.exp(-1/np.maximum(1-(2*s-3)**2,1e-300)),0.0)
for nn in [4,16,64]:
    tt=np.linspace(nn,2*nn,400001); h=tt[1]-tt[0]
    un=nn**-0.5*bump(tt/nn); d2=np.gradient(np.gradient(un,h),h)
    ss=np.linspace(1,2,400001); hs=ss[1]-ss[0]; p2=np.gradient(np.gradient(bump(ss),hs),hs)
    r=math.sqrt(trapz(d2**2,tt))/math.sqrt(trapz(p2**2,ss))
    chk(f"B_blap(b) n={nn}",abs(r*nn**2-1)<1e-3,f"{r*nn**2:.6f}")
    chk(f"B_blap(b) ||u_n|| n={nn}",abs(trapz(un**2,tt)-trapz(bump(ss)**2,ss))<1e-8)
# B_jordan
N=np.array([[0,1],[0,0]],complex)
for zz in [0.3+1j,-2j,5]:
    chk(f"B_jordan(b) inverse z={zz}",np.allclose((zz*np.eye(2)+N)@(np.eye(2)/zz-N/zz**2),np.eye(2)))
k0=2; l0=1j*k0
def Minv(l): return np.linalg.inv((1j*l+k0)*np.eye(2)+N)
h=1e-3; f=lambda hh: hh**2*Minv(l0+hh); A2=(f(h)+f(-h))/2; A1=(f(h)-f(-h))/(2*h)
chk("B_jordan A2=N",np.allclose(A2,N,atol=1e-6)); chk("B_jordan A1=-i",np.allclose(A1,-1j*np.eye(2),atol=1e-3))
Hk=np.block([[-1j*np.eye(2),N],[N,np.zeros((2,2))]])
chk("B_jordan Hankel rank 2 (rank sum is 3)",np.linalg.matrix_rank(Hk)==2 and np.linalg.matrix_rank(N)+2==3)
# (c) I(P)u=0 for u=x^{il0}(a log x+b): Na=0, a+Nb=0 -> a=(a1,0), b2=-a1
M=np.zeros((4,4),complex)  # unknowns (a1,a2,b1,b2); equations Na (2), a+Nb (2)
M[0,1]=1; M[2,0]=1; M[2,3]=1; M[3,1]=1
chk("B_jordan(c) dim 2",4-np.linalg.matrix_rank(M)==2)
for a1,b1 in [(1,0),(0.5,-2)]:
    av=np.array([a1,0]); bv=np.array([b1,-a1])
    for xv in [0.1,0.37]:
        L=math.log(xv); g=av*L+bv; xg=av   # x d/dx (a log x + b) = a
        val=(1j*l0+k0)*g+xg+N@g
        chk(f"B_jordan(c) check a1={a1},x={xv}",np.allclose(val,0))
# B_Hb(b): (x d_x)^j (x^e log x) = x^e(e^j log x + j e^{j-1})（係数の漸化式を有理数で）
e=Fr(1,3); A_,B_=Fr(1),Fr(0)
good=True
for j in range(1,7):
    A_,B_=e*A_,e*B_+A_
    good&= A_==e**j and B_==j*e**(j-1)
chk("B_Hb(b) recursion",good)
# B_Hb(a): int_0^{1/4} x^{2e-2} dx diverges iff e<=1/2（部分積分値の発散を確認）
for ee,div in [(0.5,True),(0.3,True),(0.6,False)]:
    vals=[ (0.25**(2*ee-1)-c**(2*ee-1))/(2*ee-1) if ee!=0.5 else math.log(0.25/c) for c in [1e-4,1e-8]]
    chk(f"B_Hb(a) eps={ee}",(vals[1]>2*vals[0]+1)==div)
print("ALL OK" if ok else "SOME NG")
