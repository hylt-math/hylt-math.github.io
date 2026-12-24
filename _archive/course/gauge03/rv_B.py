# 査読 R-B の独立な検算（python3 -I rv_B.py）
import numpy as np, itertools, sympy as sp
rng=np.random.default_rng(3)
def ok(n,b): print(('OK  ' if b else 'NG  ')+n); assert b
# (0,*) 形式の Fock 模型から Clifford 行列を作る：基底 1, f1, f2, f1f2（|f_i|=1、θ_i=(e_{2i-1}^{0,1})=f_i/√2）
def ext(i):
    M=np.zeros((4,4),complex)
    for S in range(4):
        if not S>>i&1:
            sgn=(-1)**bin(S&((1<<i)-1)).count('1'); M[S|1<<i,S]=sgn
    return M
a=[ext(0),ext(1)]
c=[]
for i in range(2):
    # c(v)=√2(v^{0,1}∧ - ι)、e_{2i}=J e_{2i-1}：両方の向き (±i) を試し Γ と ω で決める
    c.append(a[i]-a[i].conj().T); c.append(1j*(a[i]+a[i].conj().T))
for i,j in itertools.product(range(4),repeat=2):
    assert np.allclose(c[i]@c[j]+c[j]@c[i],-2*(i==j)*np.eye(4))
G=-c[0]@c[1]@c[2]@c[3]
if np.allclose(np.diag(G)[[0,3]],1)==False:
    raise SystemExit('Γ')
P=np.array([0,3]);M=np.array([1,2])
ok('Γ=+1 on Λ^{0,0}+Λ^{0,2}',np.allclose(np.diag(G),[1,-1,-1,1]))
sq=np.sqrt(2)
def two(i,j): return c[i]@c[j]
wp=[ (two(0,1)+two(2,3))/sq,(two(0,2)-two(1,3))/sq,(two(0,3)+two(1,2))/sq ]  # Λ+ の正規直交基底
ip=lambda x,y: np.vdot(y,x)  # 第1変数線形
Cp=[ (1j*w)[np.ix_(P,P)] for w in wp ]
cz=lambda z: sum(z[k]*Cp[k] for k in range(3))        # c(i z), z∈R^3
ok('c(ω)=-2i,+2i',np.allclose((two(0,1)+two(2,3))[np.ix_(P,P)],np.diag([-2j,2j])))
def sig(p):  # iΛ+ の座標
    H=np.outer(p,p.conj())-0.5*np.vdot(p,p).real*np.eye(2)
    z=np.array([np.trace(H@C).real/4 for C in Cp]); assert np.allclose(cz(z),H); return z
r=lambda n: rng.normal(size=n)+1j*rng.normal(size=n)
D1=lambda b: 1j*sum(b[k]*c[k] for k in range(4))      # c(ib)
for _ in range(50):
    p,s,x=r(2),r(2),r(2); z=rng.normal(size=3); b=rng.normal(size=4)
    n=np.vdot(p,p).real
    ds=(sig(p+s)-sig(p-s))/2
    assert np.isclose(sig(p)@sig(p),n**2/8)
    assert np.isclose(ip(cz(z)@p,p).real,4*z@sig(p))
    assert np.isclose(ds@z,.5*ip(cz(z)@p,s).real)
    assert np.allclose(cz(z)@cz(z),2*z@z*np.eye(2))
    cb=lambda b:D1(b)[np.ix_(M,P)]
    q=np.array([ip(cb(e)@p,x).real for e in np.eye(4)])
    assert np.allclose(cb(q)@p,n*x)
ok('σ, dσ, 随伴, q',True)
# T^4 の三角多項式：P,G の随伴とエネルギー恒等式を、Fourier でなく格子和（スペクトル微分）で
n=8; g=np.arange(n)/n; X=np.meshgrid(g,g,g,g,indexing='ij')
K=np.fft.fftfreq(n,1/n)
def d(f,j):
    sh=[1]*4; sh[j]=n
    F=np.fft.fft(f,axis=f.ndim-4+j); return np.fft.ifft(F*(2j*np.pi*K.reshape(sh)),axis=f.ndim-4+j)
def trig(real):
    f=np.zeros((n,)*4,complex)
    for _ in range(3):
        k=rng.integers(-1,2,4); f+= (r(1)[0])*np.exp(2j*np.pi*sum(k[i]*X[i] for i in range(4)))
    return f.real.astype(complex) if real else f
A=np.array([trig(True) for _ in range(4)])*.7      # 接続 iA
phi=np.array([trig(False) for _ in range(2)])
def nab(p,j): return np.array([d(p[k],j)+.5j*A[j]*p[k] for k in range(2)])
def dirac(p,F,T): return sum(np.einsum('ab,b...->a...',c[j][np.ix_(T,F)],nab(p,j)) for j in range(4))
Fm=lambda B:{(i,j):d(B[j],i)-d(B[i],j) for i in range(4) for j in range(i+1,4)}
plus=lambda F:np.array([F[0,1]+F[2,3],F[0,2]-F[1,3],F[0,3]+F[1,2]])/sq
fp=plus(Fm(A)).real
def sigf(p):
    n2=(abs(p)**2).sum(0); H=np.einsum('a...,b...->ab...',p,p.conj())
    return np.array([np.einsum('ab...,ba->...',H,C).real/4 for C in Cp])
m=lambda f:f.mean()
Dp=dirac(phi,P,M); n2=(abs(phi)**2).sum(0)
L=m((abs(Dp)**2).sum(0))+m(((fp-sigf(phi))**2).sum(0))
R=sum(m((abs(nab(phi,j))**2).sum(0)) for j in range(4))+m((fp**2).sum(0))+m(n2**2)/8
ok('エネルギー恒等式 %.6f %.6f'%(L,R),np.isclose(L,R))
b=np.array([trig(True) for _ in range(4)]);psi=np.array([trig(False) for _ in range(2)])
ze=np.array([trig(True) for _ in range(3)]).real;chi=np.array([trig(False) for _ in range(2)]);f=trig(True)
cM=lambda b,p,F,T:sum(1j*b[j]*np.einsum('ab,b...->a...',c[j][np.ix_(T,F)],p) for j in range(4))
ds=(sigf(phi+psi)-sigf(phi-psi))/2
P1=plus(Fm(b)).real-ds; P2=dirac(psi,P,M)+.5*cM(b,phi,P,M)
lhs=m((P1*ze).sum(0))+m((P2*chi.conj()).sum(0).real)
# d^*ζ：ζ=Σz_k w_k
Z={(0,1):ze[0],(2,3):ze[0],(0,2):ze[1],(1,3):-ze[1],(0,3):ze[2],(1,2):ze[2]}; Z={k:v/sq for k,v in Z.items()}
Zf=lambda i,j: Z[i,j] if i<j else (-Z[j,i] if i>j else 0*ze[0])
dsz=np.array([-sum(d(Zf(i,j).astype(complex),i) for i in range(4)) for j in range(4)]).real
E=np.eye(4)
q=np.array([(cM(E[k],phi,P,M)*chi.conj()).sum(0).real for k in range(4)])
Q2=dirac(chi,M,P)-.5*sum(ze[k]*np.einsum('ab,b...->a...',Cp[k],phi) for k in range(3))
rhs=m((b.real*(dsz+.5*q)).sum(0))+m((psi*Q2.conj()).sum(0).real)
ok('P^* の公式',np.isclose(lhs,rhs))
lhs=m(sum(2*d(f,j)*b[j] for j in range(4)).real)+m((-1j*f*phi*psi.conj()).sum(0).real)
rhs=m((f*(-2*sum(d(b[j],j) for j in range(4))-((psi*phi.conj()).sum(0)).imag)).real)
ok('G^* の公式',np.isclose(lhs,rhs))
# 問 B_R4
Rr,t=sp.symbols('R rho',positive=True); v=48*Rr**2/(Rr**2-t**2)**2
e=sp.factor(sp.simplify(v**2/2-(sp.diff(v,t,2)+3/t*sp.diff(v,t)))); print(e)
ok('B_R4',sp.simplify(e-48*8*Rr**2*(Rr**2-t**2)/(Rr**2-t**2)**4)==0)
k,rr=sp.symbols('k r')
ok('CP2: d=(k^2-9)/4',sp.expand((k**2-6-3)/4-(2*(k**2-1)/8-2))==0)
print('ALL OK')
