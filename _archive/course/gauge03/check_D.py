#!/usr/bin/env python3
# ゲージ理論3 担当 D（§6）の検算。 python3 -I check_D.py  （最後に ALL OK）
import sympy as sp, itertools, random
from sympy import I, sqrt, Rational as Q, simplify, expand, conjugate, zeros, eye, Matrix
ok=[]
def chk(name,c):
    ok.append(bool(c)); print(('OK  ' if c else 'NG  ')+name)
    assert c, name

# ---------- [1] 代数：S = Λ^{0,•}（正規直交基底 1, b1=θ̄1/√2, b2=θ̄2/√2, b12=θ̄1∧θ̄2/2）
# c(v)=√2((v♭)^{0,1}∧ − 随伴)。(e^1)^{0,1}=θ̄1/2, (e^2)^{0,1}=iθ̄1/2 など
# θ̄1∧: 1->√2 b1, b2->√2 b12 ; θ̄2∧: 1->√2 b2, b1->-√2 b12   (|θ̄|^2=2)
W1=zeros(4); W2=zeros(4)   # 並び: 0:1, 1:b1, 2:b2, 3:b12
W1[1,0]=sqrt(2); W1[3,2]=sqrt(2); W2[2,0]=sqrt(2); W2[3,1]=-sqrt(2)
H=lambda M:M.conjugate().T
def cv(w): return (sqrt(2)*(w-H(w))).applyfunc(simplify)
c=[None,cv(W1/2),cv(I*W1/2),cv(W2/2),cv(I*W2/2)]
chk('Clifford 関係',all(c[i]*c[j]+c[j]*c[i]==(-2*eye(4) if i==j else zeros(4)) for i in range(1,5) for j in range(1,5)))
G=-c[1]*c[2]*c[3]*c[4]
chk('Γ=(-1)^q',G==sp.diag(1,-1,-1,1))
co=c[1]*c[2]+c[3]*c[4]
chk('c(ω) = -2i on Λ00, 2i on Λ02, 0 on S^-',co==sp.diag(-2*I,0,0,2*I))
cb1=(c[1]-I*c[2]); cb2=(c[3]-I*c[4])
chk('c(θ̄)=√2 θ̄∧',(cb1-sqrt(2)*W1).applyfunc(simplify)==zeros(4) and (cb2-sqrt(2)*W2).applyfunc(simplify)==zeros(4))
one=Matrix([1,0,0,0]); b12=Matrix([0,0,0,1])
cmu=(cb1*cb2).applyfunc(simplify)      # μ=θ̄1∧θ̄2 = 2 b12
chk('c(μ)1=2μ, c(μ)Λ02=0',(cmu*one-4*b12).applyfunc(simplify)==zeros(4,1) and (cmu*b12).applyfunc(simplify)==zeros(4,1))
# 3 形式: S^+ の上で c(γ)=-c(⋆γ)
star3={(1,2,3):(1,4),(1,2,4):(-1,3),(1,3,4):(1,2),(2,3,4):(-1,1)}
Pp=(eye(4)+G)/2
chk('S^+ で c(γ)=-c(⋆γ)（3 形式）',all((c[a]*c[b]*c[d]+s*c[k])*Pp==zeros(4) for (a,b,d),(s,k) in star3.items()))
# σ(φ)
ar,ai,br,bi=sp.symbols('ar ai br bi',real=True)
al=ar+I*ai; be=br+I*bi     # φ=(α, β b12), |β|^2=|be|^2
ph=Matrix([al,be]); T=ph*H(ph)-Q(1,2)*(H(ph)*ph)[0]*eye(2)
sub=lambda M:M.extract([0,3],[0,3])
nA=al*conjugate(al); nB=be*conjugate(be)
s02=Q(1,2)*conjugate(al)*be*Q(1,2)     # σ^{0,2}=½ᾱβ, b12=μ/2 → μ の係数 ½ᾱ be /2
cmub=((c[1]+I*c[2])*(c[3]+I*c[4])).applyfunc(simplify)
S=I/4*(nA-nB)*co+s02*cmu-conjugate(s02)*cmub
chk('σ(φ)=(i/4)(|α|²-|β|²)ω+½ᾱβ-共役',(sub(S)-T).applyfunc(lambda x:simplify(expand(x)))==zeros(2))

# ---------- [2] 概 Kähler だが Kähler でない例での検算（Kodaira–Thurston の局所モデル）
x,y,z,w=X=sp.symbols('x y z w',real=True)
# e1=dx,e2=dy,e3=dz,e4=dw+x dz ; de4=e1∧e3 ; ω=e12+e34 は閉。双対枠:
def E(k,f):
    return [None,lambda f:sp.diff(f,x),lambda f:sp.diff(f,y),lambda f:sp.diff(f,z)-x*sp.diff(f,w),lambda f:sp.diff(f,w)][k](f)
de={1:{},2:{},3:{},4:{(1,3):1}}
def wedge(a,b):
    r={}
    for p,u in a.items():
        for q,v in b.items():
            if set(p)&set(q): continue
            l=list(p+q); s=1
            for i in range(len(l)):
                for j in range(i+1,len(l)):
                    if l[i]>l[j]: s=-s
            k=tuple(sorted(l)); r[k]=r.get(k,0)+s*u*v
    return {k:expand(v) for k,v in r.items()}
def add(*fs):
    r={}
    for f in fs:
        for k,v in f.items(): r[k]=r.get(k,0)+v
    return {k:expand(v) for k,v in r.items() if expand(v)!=0}
def sc(s,f): return {k:s*v for k,v in f.items()}
def dfun(f): return {(k,):E(k,f) for k in range(1,5)}
def d(f):
    out={}
    for k,v in f.items():
        out=add(out,wedge(dfun(v),{k:1}))
        for i,kk in enumerate(k):
            rest1={k[:i]:1}; rest2={k[i+1:]:1}
            out=add(out,sc((-1)**i*v,wedge(wedge(rest1,de[kk]),rest2)))
    return out
om={(1,2):1,(3,4):1}
chk('dω=0',d(om)=={})
# 構造: [E_i,E_j]^k = -(de^k)(E_i,E_j)
C=lambda i,j,k:-(de[k].get((i,j),0)-de[k].get((j,i),0))
gam=lambda i,j,k:Q(1,2)*(C(i,j,k)-C(j,k,i)+C(k,i,j))   # g(∇_i e_j,e_k)
# スピン接続 ∇_i = E_i + ¼Σ g(∇_i e_j,e_k) c_j c_k ・・・ [ρ,c(e_j)]=c(∇_i e_j) で符号を確かめる
def rho(i):
    M=zeros(4)
    for j in range(1,5):
        for k in range(1,5): M+=Q(1,4)*gam(i,j,k)*c[j]*c[k]
    return M
sg=None
for s in (1,-1):
    if all((s*rho(i)*c[j]-c[j]*s*rho(i)-sum((gam(i,j,k)*c[k] for k in range(1,5)),zeros(4)))==zeros(4) for i in range(1,5) for j in range(1,5)): sg=s
chk('スピン接続',sg is not None)
Rh=[None]+[(sg*rho(i)).applyfunc(simplify) for i in range(1,5)]
# A_0: ∇u0 の Λ00 成分を 0 にするスカラー項
a0=[None]+[-(Rh[i]*one)[0] for i in range(1,5)]
nab0=[None]+[Rh[i]+a0[i]*eye(4) for i in range(1,5)]
chk('∇_{A0}u0 ∈ Λ1⊗Λ02',all((nab0[i]*one)[0]==0 and (nab0[i]*one)[1]==0 and (nab0[i]*one)[2]==0 for i in range(1,5)))
chk('A0 は純虚',all(sp.re(a0[i])==0 for i in range(1,5)))
Du0=sum((c[i]*nab0[i]*one for i in range(1,5)),zeros(4,1)).applyfunc(simplify)
chk('D_{A0}u0=0',Du0==zeros(4,1))
def nabform2(i,f):   # ∇_i of constant 2-form
    r={}
    for (p,q),v in f.items():
        for k in range(1,5):
            # ∇_i e^p = Σ g(∇_i e_p,e_k) e^k
            r=add(r,wedge({(k,):v*gam(i,p,k)},{(q,):1}),wedge({(p,):1},{(k,):v*gam(i,q,k)}))
    return r
cf2=lambda f:sum((v*c[p[0]]*c[p[1]] for p,v in f.items()),zeros(4))
chk('∇ω≠0（Kähler でない）',any(nabform2(i,om)!={} for i in range(1,5)))
chk('∇_{A0}u0=(i/4)c(∇ω)u0',all((nab0[i]*one-I/4*cf2(nabform2(i,om))*one).applyfunc(simplify)==zeros(4,1) for i in range(1,5)))
# 一般の α,β,B で D_A(α,β)=√2(∂̄_Bα+∂̄_B^*β)
def cfun(n):
    return sp.Function(n+'r',real=True)(*X)+I*sp.Function(n+'i',real=True)(*X)
A_=cfun('a'); B_=cfun('b')          # φ=α·1+β·b12  （β 形式 = B_ b12 = B_ θ̄1∧θ̄2/2）
bb=[None]+[I*sp.Function('B%d'%k,real=True)(*X) for k in range(1,5)]
Bf={(k,):bb[k] for k in range(1,5)}
psi=A_*one+B_*b12
Dpsi=zeros(4,1)
for i in range(1,5):
    dpsi=psi.applyfunc(lambda f:E(i,f))+nab0[i]*psi+bb[i]*psi
    Dpsi+=c[i]*dpsi
th1={(1,):1,(2,):I}; th2={(3,):1,(4,):I}; tb1={(1,):1,(2,):-I}; tb2={(3,):1,(4,):-I}
def p01(f): # 1形式の (0,1) 部分を b1,b2 の係数で: f=.. + u θ̄1+v θ̄2,  θ̄=√2 b
    u=(f.get((1,),0)+I*f.get((2,),0))/2; v=(f.get((3,),0)+I*f.get((4,),0))/2
    return u*sqrt(2),v*sqrt(2)
def dB(f): return add(d(f),wedge(Bf,f))
dal=add(dfun(A_),sc(A_,Bf))
bform=sc(B_/2,wedge(tb1,tb2))
st3={(1,2,3):((4,),1),(1,2,4):((3,),-1),(1,3,4):((2,),1),(2,3,4):((1,),-1)}
dbf=dB(bform)
dstb={}
for k,v in dbf.items():
    kk,s=st3[k]; dstb=add(dstb,{kk:-s*v})
u1,v1=p01(dal); u2,v2=p01(dstb)
chk('D_A(α,β)=√2(∂̄_Bα+∂̄_B^*β)（概 Kähler、一般の関数で）',
    simplify(expand(Dpsi[1]-sqrt(2)*(u1+u2)))==0 and simplify(expand(Dpsi[2]-sqrt(2)*(v1+v2)))==0 and Dpsi[0]==0 and Dpsi[3]==0)
# ∂̄_B∂̄_Bα = F_B^{0,2}α - N(∂_Bα)
def c02(f): # (0,2) 成分 = coefficient of θ̄1∧θ̄2 : f(Z̄1,Z̄2), Z̄=(e1+i e2)/2
    g=lambda i,j: f.get((i,j),0) if i<j else -f.get((j,i),0)
    return expand((g(1,3)+I*g(1,4)+I*g(2,3)-g(2,4))/4)
def split(f):
    u=(f.get((1,),0)+I*f.get((2,),0))/2; v=(f.get((3,),0)+I*f.get((4,),0))/2
    f01=add(sc(u,tb1),sc(v,tb2)); return add(f,sc(-1,f01)),f01
d10,d01=split(dal)
FB=add(d(Bf))
N1=c02(d(th1)); N2=c02(d(th2))
def Nmap(f): # f=pθ1+qθ2
    p=(f.get((1,),0)-I*f.get((2,),0))/2; q=(f.get((3,),0)-I*f.get((4,),0))/2
    return p*N1+q*N2
chk('N≠0',(N1,N2)!=(0,0))
chk('∂̄_B∂̄_Bα=F_B^{02}α-N(∂_Bα)',simplify(expand(c02(dB(d01))-(c02(FB)*A_-Nmap(d10))))==0)
# 2|∂̄_Bα|²=|∇_Bα|²+Λ-項、dλ（変数・関数はすべて実なので共役は I→-I）
cj=lambda f:sp.sympify(f).subs(I,-I)
im_=lambda f:expand((f-cj(f))/(2*I))
Lam=lambda f:f.get((1,2),0)+f.get((3,4),0)
al_=cj(A_)
comp=[None]+[dal.get((k,),0) for k in range(1,5)]
n2=lambda f:expand(f*cj(f))
S2=im_(expand(comp[1]*cj(comp[2])))+im_(expand(comp[3]*cj(comp[4])))
lhs=n2(u1)+n2(v1)
chk('2|∂̄α|²=|∇α|²+2ΣIm',simplify(expand(2*lhs-sum(n2(comp[k]) for k in range(1,5))-2*S2))==0)
lam={(k,):expand(comp[k]*al_) for k in range(1,5)}
chk('Λdλ=ΛF_B|α|²-2iΣIm',simplify(expand(Lam(d(lam))-Lam(FB)*A_*al_+2*I*S2))==0)

# ---------- [3] 基本恒等式の組み立て（点ごとの多項式の恒等式）
a2,b2,r=sp.symbols('a2 b2 r',positive=True)
L=-r/2*a2*b2+r/4*(1-a2+b2)*a2
R_=r/4*(1-a2+b2)-r/4*((1-a2)**2+b2+a2*b2)
chk('D:lem:symid の係数',expand(L-R_)==0)
# F_B: 2F_B^+=σ(√r(α,β))-(ir/4)ω → iΛF_B, F_B^{02}
fw=(I/4*r*(a2-b2)-I*r/4)/2
chk('iΛF_B=(r/4)(1-|α|²+|β|²)',expand(I*fw*2-r/4*(1-a2+b2))==0)
# 恒等式の 2 次変分 = 線形化の恒等式
t,rx,ix,ny=sp.symbols('t rx ix ny',real=True)
aa=(1+t*rx)**2+(t*ix)**2; bbq=t**2*ny**2
q=sp.series(expand(r/4*((1-aa)**2+bbq+aa*bbq)),t,0,3).removeO().coeff(t,2)
chk('2 次変分 = r(Re x)²+(r/2)|y|²',expand(q-(r*rx**2+r/2*ny**2))==0)

# ---------- [4] 線形化の恒等式の点ごとの部分: P=dx+b
xf=cfun('p'); Pf=add(dfun(xf),Bf)
Pc=[None]+[Pf.get((k,),0) for k in range(1,5)]
SP=im_(expand(Pc[1]*cj(Pc[2])))+im_(expand(Pc[3]*cj(Pc[4])))
PbarP=wedge(Pf,{k:cj(v) for k,v in Pf.items()})
chk('Λ(P∧P̄)=2iΣIm',simplify(expand(Lam(PbarP)-2*I*SP))==0)
ex=add(d(sc(xf,dfun(cj(xf)))),sc(-1,d(sc(xf+cj(xf),Bf))),sc(xf+cj(xf),FB))
chk('P∧P̄=d(x dx̄)-d((x+x̄)b)+(x+x̄)db',all(simplify(expand(v))==0 for v in add(PbarP,sc(-1,ex)).values()))

# ---------- [5] Kähler：iΛF_{h e^{2f}}=iΛF_h+Δf、壁の数値
f=sp.Function('f',real=True)(*X)
# 平坦な C²: F'=F+∂̄∂(2f) = F-∂∂̄(2f)
dzb=lambda j,g:(sp.diff(g,X[2*j])+I*sp.diff(g,X[2*j+1]))/2
dz=lambda j,g:(sp.diff(g,X[2*j])-I*sp.diff(g,X[2*j+1]))/2
# ∂̄∂(2f)=Σ ∂̄_k∂_j(2f) dz̄k∧dzj ; Λ(dz̄j∧dzj)=2i （dz̄∧dz=2i dx∧dy）
LF=sum(dzb(j,dz(j,2*f))*2*I for j in range(2))
Lap=-sum(sp.diff(f,v,2) for v in X)
chk('iΛ∂̄∂(2f)=Δf',simplify(expand(I*LF-Lap))==0)
# ---------- [6] 算術
chk('3CP²: 2χ+3σ=19=9+9+1',2*5+3*3==19==9+9+1)
for k in range(-6,7):
    c1=3+2*k; dd=Q(c1**2-2*3-3*1,4); NN=Q(c1**2-1,8)
    assert dd==k*(k+3)==2*NN-(1-0+1) and NN==Q((k+1)*(k+2),2)
chk('CP²: d=k(k+3), N=(k+1)(k+2)/2',True)
# 超曲面 d 次 in CP³
for dg in range(1,12):
    K2=dg*(dg-4)**2; chi=dg**3-4*dg**2+6*dg; sig=Q(-dg*(dg**2-4),3)
    pg=sp.binomial(dg-1,3) if dg>=4 else 0
    assert K2==2*chi+3*sig; b2n=chi-2; bp=(b2n+sig)/2; assert bp==2*pg+1
    if dg==5: print('   quintic: K2,chi,sig,b+,b-',K2,chi,sig,bp,b2n-bp)
chk('超曲面: K²=2χ+3σ, b+=2p_g+1',True)
for n in range(2,9):   # E(n): χ=12n, σ=-8n, K=(n-2)f
    assert 2*12*n+3*(-8*n)==0 and Q(12*n-2-8*n,2)==2*n-1
    t=sp.symbols('t'); pol=sp.Poly(expand((t**2-1)**(n-2)),t)
    for k in range(n-1): assert pol.coeff_monomial(t**(2*k))==(-1)**(n-2-k)*sp.binomial(n-2,k)
chk('E(n)',True)
# 極小一般型の不等式: 0≤u≤K2/2, D2≥u, D2*K2≤u² → u=0 
chk('極小一般型の整数の数え上げ',all(u==0 for K2 in range(1,30) for u in range(0,K2//2+1) for D2 in range(u,60) if D2*K2<=u*u))
E_sq,KE,K2=sp.symbols('E2 KE K2')
chk('d(s_E)=E²-KE',expand((K2-4*KE+4*E_sq-K2)/4-(E_sq-KE))==0)
# 積 Σg×Σh
g_,h_=sp.symbols('g h')
chk('Σg×Σh: K²=8(g-1)(h-1)=2χ',expand(2*(2*g_-2)*(2*h_-2)-2*(2-2*g_)*(2-2*h_))==0)
m,n=sp.symbols('m n'); dE=lambda m,n:2*m*n-(2*g_-2)*n-(2*h_-2)*m
chk('Σg×Σh: d(s_E)=d(s_{K-E})',expand(dE(m,n)-dE(2*g_-2-m,2*h_-2-n))==0)
h0,h1,h2,pg=sp.symbols('h0 h1 h2 pg')
chk('余剰次元 2(p_g+h1-h2)',expand((2*h0-2)-2*(h0-h1+h2-1-pg)-2*(pg+h1-h2))==0)
chk('E(n), kF: h1=0, 余剰 2k',all((k+1)+(n_-1-k)-n_==0 and 2*(n_-1-(n_-1-k))==2*k for n_ in range(3,9) for k in range(0,(n_-1)//2)))
print('ALL OK' if all(ok) else 'FAILED',len(ok))
