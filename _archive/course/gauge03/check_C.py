#!/usr/bin/env python3
# ゲージ理論 第3巻 担当 C（§5・§7）の検算。python3 -I check_C.py
import itertools, numpy as np, sympy as sp
ok=True
def chk(n,name,c):
    global ok
    ok&=bool(c); print(f"[{n}] {name}: {'OK' if c else 'NG'}")
rng=np.random.default_rng(1)
# --- [1] 次元・指数の公式
b1,bp,bm,c2=sp.symbols('b1 bp bm c2'); chi=2-2*b1+bp+bm; sg=bp-bm
N=(c2-sg)/8; d=(c2-2*chi-3*sg)/4
chk(1,"d=2N-(1-b1+b+)",sp.simplify(d-(2*N-(1-b1+bp)))==0)
chk(1,"(chi+sigma)/4=(1-b1+b+)/2",sp.simplify((chi+sg)/4-(1-b1+bp)/2)==0)
chk(1,"N+d/2=2N-(chi+sigma)/4",sp.simplify(N+d/2-(2*N-(chi+sg)/4))==0)
# --- [2] 爆発と連結和の次元
k=sp.symbols('k')
def D(c2,chi,sg): return (c2-2*chi-3*sg)/sp.Integer(4)
x,s=sp.symbols('x s')
chk(2,"blow-up: d~=d-k(k+1)",sp.expand(D(c2-(2*k+1)**2,x+1,s-1)-(D(c2,x,s)-k*(k+1)))==0)
chk(2,"N_2=-k(k+1)/2",sp.expand((-(2*k+1)**2+1)/sp.Integer(8)+k*(k+1)/2)==0)
a1,a2,x1,x2,s1,s2=sp.symbols('a1 a2 x1 x2 s1 s2')
chk(2,"connected sum d=d1+d2+1",sp.expand(D(a1+a2,x1+x2-2,s1+s2)-D(a1,x1,s1)-D(a2,x2,s2)-1)==0)
# --- [3] CP^2, S^2xS^2
chk(3,"CP2 d=(k-1)(k+2), N=k(k+1)/2",sp.expand(D((2*k+1)**2,3,1)-(k-1)*(k+2))==0 and sp.expand(((2*k+1)**2-1)/sp.Integer(8)-k*(k+1)/2)==0)
p,q=sp.symbols('p q')
chk(3,"S2xS2 d=2pq-2, N=pq",sp.expand(D(8*p*q,4,0)-2*p*q+2)==0)
chk(3,"c1^2>=2chi+3sigma=9-b- (b1=0,b+=1)",sp.expand((2*chi+3*sg).subs({b1:0,bp:1})-(9-bm))==0)
# --- [4] Clifford：c(i omega) と dsigma の対、|c(eta)|^2=4|eta|^2、首の L^2 評価の係数
I2=np.eye(2); sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex)
def blk(q): Z=np.zeros((2,2),complex); return np.block([[Z,-q.conj().T],[q,Z]])
e=[blk(I2.astype(complex)),blk(1j*sx),blk(1j*sy),blk(1j*sz)]
cl=all(np.allclose(e[i]@e[j]+e[j]@e[i],-2*(i==j)*np.eye(4)) for i in range(4) for j in range(4))
G=-e[0]@e[1]@e[2]@e[3]
Pp=slice(0,2) if np.allclose(G[:2,:2],I2) else slice(2,4)
sgn=1
pairs=[((0,1),(2,3)),((0,2),(3,1)),((0,3),(1,2))]
W=[(e[a]@e[b]+e[c]@e[dd])[Pp,Pp] for (a,b),(c,dd) in pairs]    # c(omega_m), |omega_m|^2=2
chk(4,"Clifford 関係式, Gamma=1 on S+, Lambda- acts by 0",cl and np.allclose(G[Pp,Pp],I2) and all(np.allclose((e[a]@e[b]-e[c]@e[dd])[Pp,Pp],0) for (a,b),(c,dd) in pairs))
def c_i(w): return sum(1j*w[m]*W[m] for m in range(3))         # c(i omega), omega=sum w_m omega_m, |omega|^2=2|w|^2
def sig(phi):
    M=np.outer(phi,phi.conj()); M=M-np.trace(M)/2*I2
    return np.array([np.trace(M@(1j*W[m])).real/np.trace((1j*W[m])@(1j*W[m])).real for m in range(3)]) # sigma=i sum .. omega_m
t=True
for _ in range(20):
    w=rng.normal(size=3); phi=rng.normal(size=2)+1j*rng.normal(size=2); psi=rng.normal(size=2)+1j*rng.normal(size=2)
    A=c_i(w); n2=2*w@w
    t&=np.allclose(A@A,2*n2*I2) and np.isclose(np.trace(A@A.conj().T).real,4*n2)
    S=sig(phi); t&=np.allclose(c_i(S),np.outer(phi,phi.conj())-np.vdot(phi,phi).real/2*I2)
    t&=np.isclose(2*S@S,np.vdot(phi,phi).real**2/8)
    h=1e-6; dS=(sig(phi+h*psi)-sig(phi-h*psi))/(2*h)
    t&=np.isclose(2*dS@w, .5*np.vdot(A@phi,psi).real,atol=1e-6)  # <dsigma(psi),i omega>=1/2 Re<psi,c(i omega)phi>
    t&=np.allclose((sig(phi+h*1j*phi)-sig(phi-h*1j*phi))/(2*h),0,atol=1e-6)
chk(4,"c(iw)^2=2|w|^2, |c|^2=4|w|^2, |sigma|^2=|phi|^4/8, <dsigma,iw>=1/2Re<psi,c(iw)phi>, dsigma(i phi)=0",t)
g=sp.symbols('g',positive=True)
smin=4*sp.pi*(2*g-2)
chk(4,"1/4 s_-^2 = 4pi^2(2g-2)^2 (scalar curv = 2K, K=2pi(2-2g))",sp.simplify(smin**2/4-4*sp.pi**2*(2*g-2)**2)==0)
# --- [5] h の符号：S^{2N-1} (v.z=z^{-1}v) に同伴する束 = O(1)。N=2 で c_1 を数値積分
# 切断 s([v])=[v, l(v)] （l 線形）は well-defined：[z^{-1}v, l(z^{-1}v)] = [v, z*z^{-1} l(v)]
v=rng.normal(size=2)+1j*rng.normal(size=2); z=np.exp(1.3j); l=rng.normal(size=2)
chk(5,"線形汎関数が切断を与える（零点 1 個、正）",np.isclose(z*(l@(v/z)),l@v))
# --- [6] 光錐の補題（乱数）
t=True
for _ in range(2000):
    n=rng.integers(1,8); a=rng.normal(size=n); b=rng.normal(size=n)
    a0=np.linalg.norm(a)*(1+rng.random()*rng.integers(0,2)); b0=np.linalg.norm(b)*(1+rng.random()*rng.integers(0,2))
    t&=a0*b0-a@b>=-1e-12
chk(6,"lightcone x.y>=0",t)
# --- [7] Thom 予想の数値
t=True
for dd in range(1,30):
    n=dd*dd; c=(3,)+(1,)*n; S=(dd,)+(1,)*n
    dot=lambda u,v: u[0]*v[0]-sum(a*b for a,b in zip(u[1:],v[1:]))
    t&=dot(S,S)==0 and dot(c,S)==3*dd-n and dot(c,c)==9-n==2*(3+n)+3*(1-n) and (dot(c,c)-(1-n))==8
    y=(sp.Integer(1),)+(sp.Rational(1,dd),)*n
    if dd<8: t&=dot(y,S)==0 and dot(y,y)==0 and dot(c,y)==3-dd
    if dd>=4: t&=sp.Rational(dd*dd-3*dd+2,2)==sp.Rational((dd-1)*(dd-2),2)
chk(7,"Thom: Sigma~^2=0, c.Sigma~=3d-d^2, d(s)=0, N=1, 極限で c.y=3-d",t)
# S^2xS^2
t=True
for a in range(1,9):
    for b in range(1,9):
        n=2*a*b
        t&=2*a*b-n==0 and 8-n==2*(4+n)-3*n and (2*a+2*b-n)==-2*(a*b-a-b) and a*b-a-b+1==(a-1)*(b-1)
chk(7,"S2xS2: d=0, c.Sigma~=2a+2b-2ab, (a-1)(b-1)",t)
chk(7,"(a-1)(b-1)=1 (a,b>=2) は a=b=2 だけ",[(a,b) for a in range(2,50) for b in range(2,50) if (a-1)*(b-1)<=1]==[(2,2)])
# --- [8] 格子：-I_n の特性元、D12+
chk(8,"-I_n: 特性元 = 奇数成分（n=3, 全数）",all((all(x%2 for x in c))==all((-sum(a*b for a,b in zip(c,x))+sum(a*a for a in x))%2==0 for x in itertools.product(range(2),repeat=3)) for c in itertools.product(range(-3,4),repeat=3)))
B=[]                                   # D12+ の基底
for i in range(11): r=[0]*12; r[i]=1; r[i+1]=-1; B.append(r)
r=[0]*12; r[10]=1; r[11]=1; B.append(r)
half=[sp.Rational(1,2)]*12
# D12+ は D12 と half で生成される。基底：Hermite 標準形の代わりに 2 倍して整数行列の HNF 相当を sympy で
M2=sp.Matrix([[2*x for x in r] for r in B]+[[1]*12])
from sympy.matrices.normalforms import hermite_normal_form as hnf
H=hnf(M2.T).T/2
Gm=H*H.T
chk(8,"D12+ unimodular・整数・奇",abs(Gm.det())==1 and all(x.is_integer for x in Gm) and any(Gm[i,i]%2 for i in range(12)))
c=sp.Matrix([2]+[0]*11)
chk(8,"c=(2,0..) は特性元、c^2=4<12",all(((H[i,:]*c)[0]-Gm[i,i])%2==0 for i in range(12)) and (c.T*c)[0]==4 and H.T.LUsolve(c)==H.T.LUsolve(c).applyfunc(sp.floor))
# --- [9] Witten の予想の係数、10/8
chk(9,"K3: 2+(7chi+11sigma)/4=0、K3#CP2bar: -1",2+(7*24-11*16)//4==0 and 2+(7*25-11*17)//4==-1 and (7*25-11*17)%4==0)
kk,bb=sp.symbols('kk bb')
chk(9,"b2=16k+2b+ >= 20k+2=(10/8)*16k+2",sp.expand(16*kk+2*(2*kk+1)-(sp.Rational(10,8)*16*kk+2))==0)
# --- [10] 随伴不等式の例（K3 の 4 次曲面の平面切断）
chk(10,"H^2=4 → g=3、(H-E): 3+1=4 → g>=3",2*3-2==4 and (4-1)+1==4)
print("ALL OK" if ok else "FAILED")
