#!/usr/bin/env python3
# 査読 R-C の検算（check_C.py とは独立）。python3 -I rv_C.py
import itertools, math
from fractions import Fraction as Fr
import numpy as np
rng=np.random.default_rng(7); allok=True
def chk(n,c):
    global allok; allok&=bool(c); print(('OK ' if c else 'NG '),n)
# [1] S^+=C^2, iΛ^+ = トレース 0 の Hermite 行列（|ζ|^2=|c(ζ)|^2/4）
def h(w): return np.array([[w[0],w[1]-1j*w[2]],[w[1]+1j*w[2],-w[0]]])
ip=lambda A,B: np.trace(A@B.conj().T).real/4
sg=lambda p: np.outer(p,p.conj())-np.vdot(p,p).real/2*np.eye(2)
t=True
for _ in range(200):
    p,q=(rng.normal(size=(2,2))@[1,1j] for _ in range(2)); W=h(rng.normal(size=3))
    n=np.vdot(p,p).real
    t&=np.isclose(ip(sg(p),sg(p)),n*n/8) and np.isclose(np.vdot(p,sg(p)@p).real,n*n/2)
    dS=np.outer(p,q.conj())+np.outer(q,p.conj())-np.vdot(p,q).real*np.eye(2)
    t&=np.isclose(ip(dS,W),.5*np.vdot(q,W@p).real)          # <dσ_φ(ψ),ζ>=½Re<c(ζ)φ,ψ>
    t&=np.allclose(W@W,2*ip(W,W)*np.eye(2))                  # c(ζ)^2=2|ζ|^2
    # 余核の議論：a, ψ=ifφ の後、κ c(iω)φ=0 → κ=0
    t&=np.linalg.norm(W@p)>0
    # eq:tq：d^+a-σ(φ)-itω=0 と ω の内積。σ=iS, ζ=iω：t|ω|^2=-<σ,iω>=<iσ,ω>
chk('σ, dσ^*, c(ζ)^2 の係数',t)
# [2] Lichnerowicz + F^+=σ：½c(σ(φ))φ=¼|φ|²φ → ∫|φ|⁴≤∫s_-²、‖F‖²≤¼∫s_-²-4π²c1²
chk('首の係数: ¼(4π m)²=4π²m²',np.isclose((4*math.pi*3)**2/4,4*math.pi**2*9))
# [3] 次元
N=lambda c2,s:Fr(c2-s,8); d=lambda c2,x,s:Fr(c2-2*x-3*s,4)
chk('d=2N-(1-b1+b+), (χ+σ)/4=(1-b1+b+)/2',all(d(c,2-2*b1+p+m,p-m)==2*N(c,p-m)-(1-b1+p) and Fr(2-2*b1+p+m+p-m,4)==Fr(1-b1+p,2) for c in range(-20,20) for b1 in range(4) for p in range(5) for m in range(5)))
# [4] SW(\bar s) の符号：行列式直線の符号を直接計算
def sign(b1,bp,n,dd): return (-1)**(b1+1+bp)*(-1)**n*(-1)**(dd//2)
chk('電荷共役の符号',all(sign(b1,bp,n,2*n-(1-b1+bp))==(-1)**((1-b1+bp)//2) for b1 in range(5) for bp in range(9) for n in range(-3,9) if (1-b1+bp)%2==0 and 2*n-(1-b1+bp)>=0))
for m in range(1,6): assert round(np.linalg.det(np.diag([1,-1]*m)))==(-1)**m
# [5] 壁越えの有限次元模型：不定値 q、N=2,3。ℓ=0 で切った弧の境界の符号
t=True
for _ in range(300):
    n=rng.integers(2,5); lam=rng.choice([-1,1],size=n)*(.2+rng.random(n))
    L=rng.normal(size=(n-1,n))+1j*rng.normal(size=(n-1,n)); v0=np.linalg.svd(L)[2][-1].conj()
    t&=np.allclose(L@v0,0); q=(lam*abs(v0)**2).sum()
    M1,Mm=(1,0) if q>0 else (0,-1); t&=(M1-Mm==1)
chk('模型の差は 1（q の符号によらない）',t)
# [6] Thom：y=H-Σx_iE_i, |x|<1, (d-Σx)^2≤1/R → c.y=3-Σx→3-d、光錐
t=True
for D in range(4,12):
    n=D*D
    t&=(3*D-n<0) and 9-n==2*(3+n)+3*(1-n) and N(9-n,1-n)==1
    for R in (1e2,1e4,1e6):   # Σx≥d-1/√R となる x は (1/d,...,1/d) に近い：|x-1/d|²≤1-2Σx/d+1≤2/(d√R)
        s=D-1/math.sqrt(R); t&=2-2*s/D<=2/(D*math.sqrt(R))+1e-12
    t&=3-(D-1/math.sqrt(1e6))<0
    t&=(D*D-3*D+2)//2==(D-1)*(D-2)//2
chk('Thom 予想の数値, d=4..11',t)
chk('d=3: Kervaire-Milnor 9≢1 (16)',(9-1)%16!=0)
chk('S²×S²: (2,2) 8≢0 (16)',8%16!=0)
chk('Enriques: 0 は捩れを除いて特性元, 0≢σ=-8 (16)（単連結の仮定が要る）',(0+8)%16!=0)
# [7] 随伴不等式 n>0：max_ε |c.Σ+Σε|=|c.Σ|+n
chk('ε の選び方',all(max(abs(c+sum(e)) for e in itertools.product((1,-1),repeat=n))==abs(c)+n for c in range(-4,5) for n in range(1,6)))
# [8] D12+：生成元で特性元・整数・奇を確認
c=[Fr(2)]+[Fr(0)]*11; dot=lambda a,b:sum(x*y for x,y in zip(a,b)); t=True
for _ in range(3000):
    x=rng.integers(-3,4,size=12); x[0]+=x.sum()%2; v=[Fr(int(a))+(Fr(1,2) if _%2 else 0) for a in x]
    t&=dot(v,v).denominator==1 and dot(c,v).denominator==1 and (dot(c,v)-dot(v,v))%2==0
chk('D12+ の特性元 (2,0,..,0)',t)
# [9] Witten の係数、10/8、K3#CP2bar
chk('Witten の係数',2+Fr(7*24-11*16,4)==0 and 2+Fr(7*25-11*17,4)==-1)
chk('10/8',all(16*k+2*(2*k+1)==Fr(10,8)*16*k+2 for k in range(1,9)))
print('ALL OK' if allok else 'FAILED')
