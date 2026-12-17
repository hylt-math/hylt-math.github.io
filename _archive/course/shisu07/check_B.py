# check_B.py : 指数定理7 担当 B（§3〜§4、問題 B_*）の計算の数値確認
import numpy as np, math, cmath
rng=np.random.default_rng(7)
trapz=getattr(np,"trapezoid",None) or np.trapz
ok=True
def report(name,cond,info=""):
    global ok
    print(("OK  " if cond else "NG  ")+name+("  "+info if info else ""))
    ok = ok and cond

# --- 複素ガンマ関数（Lanczos 近似）---
g=7
p=[0.99999999999980993,676.5203681218851,-1259.1392167224028,771.32342877765313,
   -176.61502916214059,12.507343278686905,-0.13857109526572012,9.9843695780195716e-6,1.5056327351493116e-7]
def cgamma(z):
    z=complex(z)
    if z.real<0.5:
        return math.pi/(cmath.sin(math.pi*z)*cgamma(1-z))
    z-=1; x=p[0]
    for i in range(1,g+2): x+=p[i]/(z+i)
    t=z+g+0.5
    return math.sqrt(2*math.pi)*t**(z+0.5)*cmath.exp(-t)*x

# B_gamma (a): Mellin e^{-x} = Gamma(-i lambda), Im lambda>0
for lam in [0.3+1.2j,-1.1+0.4j,2.0+2.5j]:
    # ∫_0^∞ x^{-i lam} e^{-x} dx/x を x=e^{-t} で数値積分
    t=np.linspace(-6,40,400001); x=np.exp(-t)
    f=np.exp(1j*lam*t)*np.exp(-x)
    val=trapz(f,t)
    report(f"Mellin e^-x at {lam}",abs(val-cgamma(-1j*lam))<1e-6,f"{val:.8f} vs {cgamma(-1j*lam):.8f}")
# (b) 留数 i(-1)^n/n! at lambda=-in
for n in range(5):
    eps=1e-7
    lam=-1j*n+eps
    res=(lam+1j*n)*cgamma(-1j*lam)
    ex=1j*(-1)**n/math.factorial(n)
    report(f"residue n={n}",abs(res-ex)<1e-5,f"{res:.6f} vs {ex}")
# 留数から Taylor 項：(1/2pi)(-2 pi i) Res(x^{i lam} Gamma(-i lam)) = (-1)^n x^n/n!
xv=0.37
s=sum((-1j)*(xv**(1j*(-1j*n)))*(1j*(-1)**n/math.factorial(n)) for n in range(30))
report("Taylor from residues",abs(s-math.exp(-xv))<1e-12)
# (c) Plancherel ∫|Gamma(a+i xi)|^2 dxi = 2 pi 2^{-2a} Gamma(2a)
for a in [0.3,0.5,1.0,1.7]:
    xi=np.linspace(-60,60,240001)
    vals=np.array([abs(cgamma(a+1j*s))**2 for s in xi[::40]])
    integ=trapz(vals,xi[::40])
    ex=2*math.pi*2**(-2*a)*math.gamma(2*a)
    report(f"Plancherel Gamma a={a}",abs(integ-ex)<1e-6*ex+1e-8,f"{integ:.10f} vs {ex:.10f}")
# |Gamma(1/2+i xi)|^2 = pi/cosh(pi xi)
report("Gamma(1/2+ixi)",all(abs(abs(cgamma(0.5+1j*s))**2-math.pi/math.cosh(math.pi*s))<1e-10 for s in [0,0.3,1.1,2.5]))
# 直接: ∫_0^∞ x^{-2alpha-1} e^{-2x} dx = 2^{2 alpha} Gamma(-2 alpha)
for al in [-0.3,-1.0]:
    t=np.linspace(-8,40,400001); x=np.exp(-t)
    val=trapz(x**(-2*al)*np.exp(-2*x),t)
    report(f"x^alpha L^2 norm alpha={al}",abs(val-2**(2*al)*math.gamma(-2*al))<1e-8)

# B:eq:binom と補題 paramnorm の不等式
for _ in range(2000):
    s_=rng.integers(0,6); r=rng.integers(1,5); j=rng.integers(0,r+1); a=rng.integers(0,s_+1)
    xi=rng.uniform(-50,50); nu=rng.uniform(0,1e3)
    lhs=(1+xi**2)**j*xi**(2*a)*(1+nu)**(s_-a+r-j); rhs=(1+xi**2+nu)**(s_+r)
    if lhs>rhs*(1+1e-12): report("paramnorm ineq",False); break
else: report("paramnorm ineq (2000 random)",True)
for s_ in range(6):
    xi=1.7; nu=3.2
    lhs=(1+xi**2+nu)**s_; rhs=sum(math.comb(s_,a)*xi**(2*a)*(1+nu)**(s_-a) for a in range(s_+1))
    report(f"binom s={s_}",abs(lhs-rhs)<1e-9*lhs)
# Peetre
for _ in range(5000):
    a_,b_,nu=rng.uniform(-100,100),rng.uniform(-100,100),rng.uniform(0,100)
    if 1+a_**2+nu>2*(1+b_**2+nu)*(1+(a_-b_)**2)*(1+1e-12): report("Peetre",False); break
else: report("Peetre (5000 random)",True)
# A^{s+m-1} <= eps A^{s+m} + eps^{-(s+m-1)}  (A>=1)
for _ in range(5000):
    q=rng.integers(1,6); eps=rng.uniform(1e-3,1); A=rng.uniform(1,1e3)
    if A**(q-1)>eps*A**q+eps**(-(q-1))+1e-9: report("interp elem",False); break
else: report("elementary interpolation",True)

# 命題 agmon 第3段： G_sigma(xi,nu)/(1+xi^2+nu)^sigma が上下から一様に抑えられる
th=np.linspace(-math.pi,math.pi,4001)
def bump(x):
    y=np.zeros_like(x); m=np.abs(x)<2.5
    y[m]=np.exp(-1/(1-(x[m]/2.5)**2)); return y
phi=bump(th)
def phihat(z): return trapz(np.exp(-1j*z*th)*phi,th)/(2*math.pi)
ns=np.arange(-80,81)
for sig in [0,1,2,3]:
    ratios=[]
    for xi in np.linspace(-30,30,121):
        ph=np.array([phihat(n-xi) for n in ns])
        for nu in [0,1,10,100,1000]:
            G=np.sum((1+ns**2+nu)**sig*np.abs(ph)**2)
            ratios.append(G/(1+xi**2+nu)**sig)
    report(f"Agmon norm equiv sigma={sig}",min(ratios)>1e-4 and max(ratios)<1e4,f"min {min(ratios):.3e} max {max(ratios):.3e}")
# Parseval: sum |phihat(n-xi)|^2 = (1/2pi)∫|phi|^2
xi=0.37; ph=np.array([phihat(n-xi) for n in ns])
report("Parseval for e^{i xi th}phi",abs(np.sum(np.abs(ph)**2)-trapz(phi**2,th)/(2*math.pi))<1e-8)

# 定理 specb 第2段： (1-K)^{-1}=1+(1-K_V)^{-1}K と I^{-1} の式 (B:eq:Iinv)（行列模型）
n=7; d=2
I0=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
U,S,Vh=np.linalg.svd(I0); S[-d:]=0; A0=U@np.diag(S)@Vh   # 核の次元 d
I1=rng.normal(size=(n,n)); I2=rng.normal(size=(n,n))
Ilam=lambda l: A0+l*I1+l**2*I2
e=Vh.conj().T[:,-d:]      # Ker A0
f=U[:,-d:]                # (Ran A0)^perp
F=f@e.conj().T            # F v = sum (v,e_i) f_i
report("A0+F invertible",abs(np.linalg.det(A0+F))>1e-8)
for l in [0.05+0.02j,-0.1j,0.13]:
    G=np.linalg.inv(Ilam(l)+F)
    M=np.eye(d)-e.conj().T@G@f       # M_{il}=delta - (G f_l, e_i)
    inv_formula=G+G@f@np.linalg.inv(M)@e.conj().T@G
    report(f"Iinv formula at {l}",np.allclose(inv_formula,np.linalg.inv(Ilam(l))))
    report(f"det M vs det I at {l}",(abs(np.linalg.det(M))>1e-12)==(abs(np.linalg.det(Ilam(l)))>1e-12))

# B_agmon: ||(i xi+eta+A)v||^2 = xi^2||v||^2+||(eta+A)v||^2, ノルムの式
H=rng.normal(size=(6,6))+1j*rng.normal(size=(6,6)); A=(H+H.conj().T)/2
ev=np.linalg.eigvalsh(A)
for xi,eta in [(0.7,-0.3),(2.0,1.5),(0.0,0.2)]:
    v=rng.normal(size=6)+1j*rng.normal(size=6)
    lhs=np.linalg.norm((1j*xi+eta)*v+A@v)**2; rhs=xi**2*np.linalg.norm(v)**2+np.linalg.norm(eta*v+A@v)**2
    report(f"agmon identity xi={xi},eta={eta}",abs(lhs-rhs)<1e-9)
    nrm=np.linalg.norm(np.linalg.inv((1j*xi+eta)*np.eye(6)+A),2)
    ex=(xi**2+min(abs(-eta-ev))**2)**-0.5
    report(f"agmon inverse norm xi={xi},eta={eta}",abs(nrm-ex)<1e-9)
# (c) sup over xi of the inverse norm on the line eta=alpha
al=0.4; sup=max(np.linalg.norm(np.linalg.inv((1j*x+al)*np.eye(6)+A),2) for x in np.linspace(-5,5,2001))
report("model inverse norm = 1/dist(-alpha,specA)",abs(sup-1/min(abs(-al-ev)))<1e-9)

# B_jordan
Nm=np.array([[0,1],[0,0]],dtype=complex)
for k in [-2,0,3]:
    for lam in [0.3+0.1j,1.2-0.7j]:
        z=1j*lam+k
        lhs=np.linalg.inv(z*np.eye(2)+Nm); rhs=np.eye(2)/z-Nm/z**2
        report(f"jordan inverse k={k}",np.allclose(lhs,rhs))
# Laurent at lambda0=i k0: (i lam+k0)=i(lam-lam0); inverse = -i/(lam-lam0) + N/(lam-lam0)^2
k0=2; lam0=1j*k0
for h in [1e-2,3e-3]:
    lam=lam0+h*(0.6+0.8j); z=1j*lam+k0
    inv=np.eye(2)/z-Nm/z**2
    pp=-1j*np.eye(2)/(lam-lam0)+Nm/(lam-lam0)**2
    report(f"jordan Laurent h={h}",np.allclose(inv,pp))
report("rank of leading coefficient",np.linalg.matrix_rank(Nm)==1)
# 形式解： (i lam0+k0+N)(a log x + b) + a = 0  <=>  N a=0, N b=-a
a=np.array([1.3,0]); b=np.array([0.4,-1.3])
report("jordan formal solution",np.allclose(Nm@a,0) and np.allclose(Nm@b,-a))
# 数値で I(P)u を確かめる： u(x)=x^{i lam0}(a log x+b)、x d/dx を差分で
def u(x): return x**(1j*lam0)*(a*np.log(x)+b)
x=0.3; hh=1e-6
xdx=x*(u(x+hh)-u(x-hh))/(2*hh)
IPu=xdx+k0*u(x)+Nm@u(x)    # -i d/dtheta on e^{i k0 theta} は k0
report("jordan I(P)u=0 numerically",np.linalg.norm(IPu)<1e-6)

# Weyl 列：||d_t^a phi_n|| = n^{-a}||phi^{(a)}||、b-Laplacian の比
tt=np.linspace(0,600,1200001)
def bump12(x):
    y=np.zeros_like(x); m=(x>1)&(x<2); s=(x[m]-1.5)/0.5
    y[m]=np.exp(-1/(1-s**2)); return y
for n_ in [4,16,64]:
    ph=bump12(tt/n_)/math.sqrt(n_)
    d2=np.gradient(np.gradient(ph,tt),tt)
    base=bump12(np.linspace(0,3,600001)); b2=np.gradient(np.gradient(base,np.linspace(0,3,600001)),np.linspace(0,3,600001))
    nb=math.sqrt(trapz(base**2,np.linspace(0,3,600001))); nb2=math.sqrt(trapz(b2**2,np.linspace(0,3,600001)))
    n0=math.sqrt(trapz(ph**2,tt)); n2=math.sqrt(trapz(d2**2,tt))
    report(f"Weyl n={n_}",abs(n0-nb)<1e-6 and abs(n2-nb2/n_**2)<1e-3*nb2/n_**2,f"||u||={n0:.6f}, ||Lap u||*n^2={n2*n_**2:.6f} vs {nb2:.6f}")

# B_Hb: (b) ∫_0^∞ e^{-2 eps t} t^2 dt = 2/(2eps)^3 、(a) |d_x x^{eps+i sigma}|^2 の指数
for eps in [0.1,0.5]:
    t=np.linspace(0,400,2000001)
    report(f"log weight eps={eps}",abs(trapz(np.exp(-2*eps*t)*t**2,t)-2/(2*eps)**3)<1e-6)
    report(f"H^1 divergence eps={eps}", 2*eps-2<=-1)
# (x d_x)^j (x^eps log x) = x^eps (eps^j log x + j eps^{j-1})
eps=0.3; x=0.2; hh=1e-5
f0=lambda x: x**eps*np.log(x)
f1=lambda x: x*(f0(x+hh)-f0(x-hh))/(2*hh)
report("x d_x (x^eps log x)",abs(f1(x)-x**eps*(eps*np.log(x)+1))<1e-8)
print("ALL OK" if ok else "SOME CHECKS FAILED")
