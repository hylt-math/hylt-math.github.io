# 査読 R-A の検算（numpy・fractions・math のみ）
import itertools, math
import numpy as np
from fractions import Fraction as Fr
ok=True
def chk(name,cond):
    global ok
    print(("OK   " if cond else "FAIL ")+name); ok&=bool(cond)

# 1. 例 1.7 / 問 A_jump：xi=1/2-{a}、跳びの向き、核の数え上げと右辺
def frac(x): return x-math.floor(x)
def xi(a): return Fr(1,2)-frac(a)
def h(a): return 1 if a==math.floor(a) else 0
eps=Fr(1,10**6)
for n in range(-3,4):
    chk(f"xi jumps UP by 1 at a={n}", xi(Fr(n))-xi(Fr(n)-eps)==1-eps)
import random
random.seed(1)
for _ in range(300):
    a0=Fr(random.randint(-40,40),random.choice([1,2,3,4])); a1=Fr(random.randint(-40,40),random.choice([1,2,3,4]))
    rhs=(a1-a0)-xi(a0)-(h(a1)-xi(a1))
    assert rhs==math.floor(a1)-math.floor(a0)-h(a1)
    if a0<a1:
        cnt=sum(1 for j in range(-100,100) if a0<j<a1)
        assert cnt==rhs,(a0,a1)
chk("A_jump(c) RHS = floor formula = kernel count (a0<a1)",True)

# 2. 例 2.7：Lambda^{0,*} の Clifford 作用（基底 1, eps）
# c(d_rho), c(d_theta) を 2x2 で：列 = 像
crho=np.array([[0,-1],[1,0]],dtype=complex)     # 1->eps, eps->-1
cth=np.array([[0,1j],[1j,0]],dtype=complex)     # 1->i eps, eps->i
I2=np.eye(2)
chk("Clifford relations dbar", np.allclose(crho@crho,-I2) and np.allclose(cth@cth,-I2) and np.allclose(crho@cth+cth@crho,0))
sig=-crho
chk("sigma 1 = -eps", np.allclose(sig@[1,0],[0,-1]))
gam=cth@sig
chk("gamma(d_theta)=-i on Lambda^00", np.isclose(gam[0,0],-1j))
chk("i*gamma = 1 = Gamma on E+ (Lemma vol m=1)", np.isclose(1j*gam[0,0],1))

# 3. 問 A_bdry2：例 3.19 の c1,c2
c1=np.array([[0,-1],[1,0]],dtype=complex); c2=np.array([[0,1j],[1j,0]],dtype=complex)
s2=-c1
chk("A_bdry2 sigma^2=-1, sigma*=-sigma", np.allclose(s2@s2,-I2) and np.allclose(s2.conj().T,-s2))
chk("A_bdry2 gamma(d2)=-i on S+", np.isclose((c2@s2)[0,0],-1j))

# 4. 命題 2.9：Lambda R^4 で Phi, J, gamma の引き戻し（l=1）
n=4; idx=list(itertools.chain.from_iterable(itertools.combinations(range(n),p) for p in range(n+1)))
pos={I:k for k,I in enumerate(idx)}; N=len(idx)
def wedge(v):
    M=np.zeros((N,N),dtype=complex)
    for I in idx:
        for a in range(n):
            if v[a]==0 or a in I: continue
            J=tuple(sorted(I+(a,))); sgn=(-1)**sum(1 for b in I if b<a)
            M[pos[J],pos[I]]+=v[a]*sgn
    return M
E=[np.eye(n)[a] for a in range(n)]
W=[wedge(e) for e in E]; IO=[w.conj().T for w in W]
c=[W[a]-IO[a] for a in range(n)]; ch=[W[a]+IO[a] for a in range(n)]
def perm_sign(seq):
    s=1; seq=list(seq)
    for i in range(len(seq)):
        for j in range(i+1,len(seq)):
            if seq[i]>seq[j]: s=-s
    return s
def star_mat(dim,idxs,posd):
    M=np.zeros((len(idxs),len(idxs)))
    for I in idxs:
        Ic=tuple(b for b in range(dim) if b not in I)
        M[posd[Ic],posd[I]]=perm_sign(I+Ic)
    return M
st=star_mat(n,idx,pos)
deg=np.array([len(I) for I in idx])
Gam=st@np.diag([1j**(p*(p-1)+2) for p in deg])
chk("Gamma^2=1", np.allclose(Gam@Gam,np.eye(N)))
Gam2=(1j**2)*c[0]@c[1]@c[2]@c[3]
chk("Gamma = i^m c1..cn (Def 3.8 vs Prop 3.25(c))", np.allclose(Gam,Gam2))
# Y の形式：0 を含まない添字。nu=e0。
Yidx=[I for I in idx if 0 not in I]
Ymap=np.zeros((N,len(Yidx)))
for k,I in enumerate(Yidx): Ymap[pos[I],k]=1
Phi=(Ymap+Gam@Ymap)/np.sqrt(2)
chk("Phi isometric", np.allclose(Phi.conj().T@Phi,np.eye(len(Yidx))))
chk("Phi image in E+", np.allclose(Gam@Phi,Phi))
Phinv=np.sqrt(2)*Ymap.T   # nu を含まない部分をとって sqrt2 倍
# Y 上の star（基底 f1,f2,f3 = e1,e2,e3、向き (nu,f1,f2,f3) 正）
yidx=[tuple(b-1 for b in I) for I in Yidx]; ypos={I:k for k,I in enumerate(yidx)}
stY=star_mat(3,yidx,ypos)
ydeg=np.array([len(I) for I in yidx])
tau=np.diag([(-1)**(q*(q+1)//2) for q in ydeg])
J=(-1)**1*stY@tau
chk("J^2=1", np.allclose(J@J,np.eye(8)))
for j in range(1,4):
    gam=-c[j]@c[0]
    cY=Ymap.T@c[j]@Ymap
    chk(f"Phi^-1 gamma(f{j}) Phi = J c_Y(f{j})", np.allclose(Phinv@gam@Phi, J@cY))
chk("J = Phi^-1 chat(nu) Phi", np.allclose(Phinv@ch[0]@Phi,J))
# Lemma vol: gamma(f1)gamma(f2)gamma(f3) = i^{-m} Gamma on E+
g=[-c[j]@c[0] for j in range(1,4)]
chk("Lemma 2.4 product on E+", np.allclose(g[0]@g[1]@g[2]@Phi,(1j**-2)*Gam@Phi))
# B^ev の符号：J c_Y(df) の偶部分 = (-1)^{l+p+1}(*d - d*) の記号レベル
# 記号 xi に対し d -> i xi^, d* -> -i iota_xi ; A_Y の記号 = J (xi^ - iota) * i
xi_v=np.array([0.3,-1.1,0.7])
wY=sum(xi_v[k]*(Ymap.T@W[k+1]@Ymap) for k in range(3)); iY=wY.conj().T
symA=1j*J@(wY-iY)
ev=[k for k,I in enumerate(yidx) if len(I)%2==0]
Pev=np.zeros((8,8)); 
for k in ev: Pev[k,k]=1
# (-1)^{l+p+1}(*d - d*) の記号：i*(-1)^{l+p+1}(stY wY - wY stY) on degree 2p
B=np.zeros((8,8),dtype=complex)
for k in ev:
    p=len(yidx[k])//2
    e=np.zeros(8); e[k]=1
    B[:,k]=1j*(-1)**(1+p+1)*(stY@wY@e - wY@stY@e)
chk("B^ev symbol = (-1)^{l+p+1}(*d-d*) symbol", np.allclose((symA@Pev)[:,ev],B[:,ev]))

# 5. 問 A_sign(c)：K 行列
def cross(m):
    return np.array([[0,-m[2],m[1]],[m[2],0,-m[0]],[-m[1],m[0],0]])
for m in [np.array([1,2,-1]),np.array([0,0,3]),np.array([2,-2,5])]:
    K=np.zeros((4,4)); K[0,1:]=-m; K[1:,0]=m; K[1:,1:]=cross(m)
    w=np.sort(np.linalg.eigvalsh(1j*K))
    r=np.linalg.norm(m)
    chk(f"A_sign(c) eig m={m}", np.allclose(w,[-r,-r,r,r]))

# 6. 補題 2.17 等号、問 A_halfcyl
for mu in [0.5,1,3.7]:
    us=np.linspace(0,60/mu,200001); g=np.exp(-mu*us)
    val=np.trapezoid((mu*g)**2+mu**2*g**2,us)
    chk(f"trace1d equality mu={mu}", abs(val-mu)<1e-6)

# 7. 問 A_count(b) Peetre
for _ in range(1000):
    k=random.uniform(-50,50); a=random.uniform(-10,10)
    assert 1+(k+a)**2<=2*(1+a*a)*(1+k*k)+1e-9 and 1+k*k<=2*(1+a*a)*(1+(k+a)**2)+1e-9
chk("A_count(b) Peetre",True)

# 8. 命題 2.9 の J^2 の指数が偶数
chk("tau exponent even", all(((q*(q+1)+(4*l-1-q)*(4*l-q))//2)%2==0 and (q*(q+1)+(4*l-1-q)*(4*l-q))%2==0 for l in range(1,6) for q in range(4*l)))
print("ALL OK" if ok else "SOME FAIL")
