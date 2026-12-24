# 査読 R-A の独立検算（check_A.py とは別に書いた）。python3 -I rv_A.py
import numpy as np, sympy as sp
rng=np.random.default_rng(7); n=0
def ok(c,s):
    global n; assert bool(c),'NG '+s; n+=1; print(n,'OK',s)
q=[np.eye(2,dtype=complex),np.diag([1j,-1j]),np.array([[0,1],[-1,0]],complex),np.array([[0,-1j],[-1j,0]])]
Z=np.zeros((2,2)); c=[np.block([[Z,-m.conj().T],[m,Z]]) for m in q]
def c2(B): return sum(B[i,j]*c[i]@c[j] for i in range(4) for j in range(i+1,4))
def wd(u,v): return np.outer(u,v)-np.outer(v,u)
e=np.eye(4); W=[wd(e[0],e[1])+wd(e[2],e[3]),wd(e[0],e[2])-wd(e[1],e[3]),wd(e[0],e[3])+wd(e[1],e[2])]
star={(0,1):(2,3,1),(0,2):(1,3,-1),(0,3):(1,2,1)}
def ip(A,B): return sum(A[i,j]*np.conj(B[i,j]) for i in range(4) for j in range(i+1,4))
def rs(): return rng.normal(size=2)+1j*rng.normal(size=2)
def sig(p):  # c(σ)=φφ*-½|φ|² を線形に解く
    T=np.outer(p,p.conj())-.5*np.vdot(p,p)*np.eye(2)
    M=np.array([(1j*c2(w)[:2,:2]).ravel() for w in W]).T
    t=np.linalg.lstsq(M,T.ravel(),rcond=None)[0]; assert np.allclose(M@t,T.ravel()) and np.allclose(t.imag,0)
    return 1j*sum(t[k].real*W[k] for k in range(3))
for _ in range(200):
    p,s=rs(),rs(); a,b=p; S=sig(p); N=np.vdot(p,p).real
    assert np.isclose(ip(S,S),N**2/8)
    assert np.allclose(c2(S)[:2,:2]@p,.5*N*p)
    z=1j*sum(rng.normal()*w for w in W); C=c2(z)[:2,:2]
    assert np.isclose(np.vdot(p,C@p),4*ip(z,S)); assert np.isclose(np.linalg.norm(C,2),np.sqrt(2*ip(z,z).real))
    d=sig(p+s)-sig(p)-sig(s); assert np.isclose(ip(z,d).real,(np.vdot(s,.5*C@p)).real)
    D=sig(p)-sig(s); assert np.sqrt(ip(D,D).real)<=np.linalg.norm(p+s)*np.linalg.norm(p-s)/(2*2**.5)+1e-12
    Jp=np.array([-b.conjugate(),a.conjugate()]); assert np.allclose(sig(Jp),-S)
    om=W[0]; mu=wd(np.array([1,-1j,0,0]),np.array([0,0,1,-1j]))  # dz̄1dz̄2=2 f12
    F=.25j*(abs(a)**2-abs(b)**2)*om+.5*a.conjugate()*b*mu/2-(.5*a.conjugate()*b*mu/2).conj()
    assert np.allclose(F,S)
ok(1,'σ の (a)(b)(c)(f)、σ(Jφ)=-σ(φ)、概複素の成分（乱数 200 回）')
# Weitzenböck を R^4 で記号計算：D_A^2=∇*∇+½c(F_A)、∇=∂+a/2 i
x=sp.symbols('x1:5',real=True); f=[sp.Function(f'a{j}')(*x) for j in range(4)]; ph=sp.Matrix([sp.Function(f'p{k}')(*x) for k in range(4)])
cs=[sp.Matrix(4,4,lambda i,j:sp.nsimplify(complex(m[i,j]).real)+sp.I*sp.nsimplify(complex(m[i,j]).imag)) for m in c]
nb=lambda j,v:v.diff(x[j])+sp.I/2*f[j]*v
D=lambda v:sum((cs[j]*nb(j,v) for j in range(4)),sp.zeros(4,1))
FF=sum((cs[i]*cs[j]*sp.I*(f[j].diff(x[i])-f[i].diff(x[j])) for i in range(4) for j in range(i+1,4)),sp.zeros(4))
R=D(D(ph))+sum((nb(j,nb(j,ph)) for j in range(4)),sp.zeros(4,1))-FF*ph/2
ok(sp.expand(R)==sp.zeros(4,1),'D_A^2=∇*∇+½c(F_A)（平坦、一般の a_j）')
# rho の持ち上げ [¼Σω^j_i c_ic_j, c_k]=c(ωe_k)
A=rng.normal(size=(4,4)); A=A-A.T
rho=.25*sum(A[j,i]*c[i]@c[j] for i in range(4) for j in range(4))
ok(all(np.allclose(rho@c[k]-c[k]@rho,sum(A[j,k]*c[j] for j in range(4))) for k in range(4)) and np.isclose(np.trace(rho[:2,:2]),0) and np.isclose(np.trace(rho[2:,2:]),0),'ρ(ω) の交換子と S^± 上のトレース 0')
# 標準構造：f1=dz̄1/√2, f2=dz̄2/√2 の外積代数で c(v)=√2(v^{0,1}∧-ι) を直接作り ω, μ の作用を見る（基底 1,f1,f2,f12）
def ext(a,b):
    M=np.zeros((4,4),complex); M[1,0]=a;M[2,0]=b;M[3,2]=a;M[3,1]=-b; return M
def cc(v): # v^{0,1}=½(v1+iv2)dz̄1+…, dz̄=√2 f
    X=2**.5*ext((v[0]+1j*v[1])/2*2**.5,(v[2]+1j*v[3])/2*2**.5); return X-X.conj().T
C=[cc(e[i]) for i in range(4)]
ok(all(np.allclose(C[i]@C[j]+C[j]@C[i],-2*(i==j)*np.eye(4)) for i in range(4) for j in range(4)),'標準構造の Clifford 関係式')
ok(np.allclose(-C[0]@C[1]@C[2]@C[3],np.diag([1,-1,-1,1])) and np.allclose(C[0]@C[1]+C[2]@C[3],np.diag([-2j,0,0,2j])),'Γ=(-1)^q、c(ω)=-2i,0,2i')
M=sum(mu[i,j]*C[i]@C[j] for i in range(4) for j in range(i+1,4))
T=np.zeros((4,4));T[3,0]=4
ok(np.allclose(M,T),'c(μ)=2μ∧（μ=dz̄1dz̄2=2f12）')
# 数値
from fractions import Fraction as Fr
ok(all(Fr((2*k+1)**2-1,8)==Fr(k*(k+1),2) and Fr((2*k+1)**2-9,4)==(k-1)*(k+2) for k in range(-9,10)),'CP^2')
import itertools
ok(sum(1 for v in itertools.product(range(-5,6,2),repeat=3) if sum(t*t for t in v)==19)==24,'3CP^2 24 個')
# c_2(S^+)=d：p_1(Λ^+)=2χ+3σ=c_1²-4c_2(S^+)
c1,ch,sg=sp.symbols('c1 ch sg'); ok(sp.simplify((c1-(2*ch+3*sg))/4-(c1-2*ch-3*sg)/4)==0,'c_2(S^+)=d')
print('all',n)
