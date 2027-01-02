# 本文の式を、証明とは別の方法（数値・数え上げ）で確かめる
import numpy as np, sympy as sp, itertools
from scipy import integrate
rng=np.random.default_rng(1)
I2=np.eye(2);q=[1j*np.array([[1,0],[0,-1]]),np.array([[0,1],[-1,0]],complex),1j*np.array([[0,1],[1,0]])]
def su2(v=None,th=None):
    if v is None: v=rng.normal(size=3)
    v=v/np.linalg.norm(v); th=rng.uniform(0,np.pi) if th is None else th
    return np.cos(th)*I2+np.sin(th)*sum(a*b for a,b in zip(v,q))
tr=lambda M:np.trace(M);inv=np.linalg.inv
e=0
for _ in range(200):
    A,B=su2(),su2();x,y,z=tr(A).real,tr(B).real,tr(A@B).real;k=tr(A@B@inv(A)@inv(B)).real
    e=max(e,abs(k-(x*x+y*y+z*z-x*y*z-2)))
    G=rng.normal(size=(2,2,2))@[1,1j];H=rng.normal(size=(2,2,2))@[1,1j];G/=np.sqrt(np.linalg.det(G)+0j);H/=np.sqrt(np.linalg.det(H)+0j)
    x,y,z=tr(G),tr(H),tr(G@H);e=max(e,abs(tr(G@H@inv(G)@inv(H))-(x*x+y*y+z*z-x*y*z-2))/(1+abs(x*y*z)))
print('tr[A,B] 式',e)
# 四面体：AB=C^{-1} の角度
bad=0;P=[]
for _ in range(20000):
    A,B=su2(),su2();t=[np.arccos(np.clip(tr(M).real/2,-1,1)) for M in(A,B,A@B)];P.append(t)
    a,b,c=t
    if c<abs(a-b)-1e-9 or c>min(a+b,2*np.pi-a-b)+1e-9: bad+=1
print('四面体の外',bad)
# ねじりの速度 dy/dt と、Goldman 括弧
for _ in range(3):
    A,B=su2(),su2();th=np.arccos(tr(A).real/2);N=(A-np.cos(th)*I2)/np.sin(th);x,y,z=tr(A).real,tr(B).real,tr(A@B).real
    dy=(tr(B@N)/2).real;print('dy/dt',dy,(2*z-x*y)/(4*np.sin(th)))
# 接続のモーメント写像の符号：トーラスの上のフーリエ級数で -d_Aξ と b を代入
n=32;g=np.arange(n)/n;X,Y=np.meshgrid(g,g,indexing='ij')
def rf():
    M=np.zeros((n,n,2,2),complex)
    for m in q:
        f=sum(rng.normal()*np.cos(2*np.pi*(a*X+b*Y)+rng.uniform(0,6)) for a in(0,1,2) for b in(-1,0,1))*.4
        M+=f[...,None,None]*m
    return M
D=lambda M,ax:np.fft.ifft(np.fft.fft(M,axis=ax)*(2j*np.pi*np.fft.fftfreq(n,1/n)).reshape([-1 if i==ax else 1 for i in range(4)]),axis=ax)
com=lambda a,b:a@b-b@a; T=lambda M:np.trace(M,axis1=2,axis2=3).mean().real
Ax,Ay,bx,by,xi=[rf() for _ in range(5)]
F=lambda ax,ay:D(ay,0)-D(ax,1)+com(ax,ay)
vx,vy=-(D(xi,0)+com(Ax,xi)),-(D(xi,1)+com(Ay,xi))
Om=lambda a,b:-T(a[0]@b[1]-a[1]@b[0])
h=1e-5;mu=lambda ax,ay:T(xi@F(ax,ay))
print('ι_XΩ',Om((vx,vy),(bx,by)),' -dμ',-(mu(Ax+h*bx,Ay+h*by)-mu(Ax-h*bx,Ay-h*by))/(2*h))
print('Ω(⋆a,a)>0',Om((-Ay,Ax),(Ax,Ay)))  # ⋆dx=dy, ⋆dy=-dx
# 面積 4π(π-c)：∫ 2dxdy/|xy-2z| を曲面の上で（2 枚）
for c in (0.,1.,2.,3.):
    kap=2*np.cos(c)
    # y=2cosθ2 は x を固定すると振動：y=m+r cosφ, |2z-xy|=sqrt((x²-4)(y²-4)-4(2-... )) → 正直に数値積分
    def inner(x):
        # z²-xyz+x²+y²-2-κ=0, 判別式 D(y)=x²y²-4(x²+y²-2-κ)=(x²-4)y²-4(x²-2-κ)>=0
        ym2=4*(x*x-2-kap)/(x*x-4) if x*x<2+kap else 0
        if ym2<=0: return 0.
        ym=np.sqrt(ym2);f=lambda p:2*ym*np.cos(p)/np.sqrt((4-x*x)*(ym2-(ym*np.sin(p))**2)+1e-300)
        v=integrate.quad(f,-np.pi/2+1e-9,np.pi/2-1e-9)[0];return 2*v
    xm=min(2,np.sqrt(2+kap));A=integrate.quad(lambda s:inner(xm*np.sin(s))*xm*np.cos(s),-np.pi/2,np.pi/2,limit=200)[0]
    print('面積 c=%.1f'%c,A,4*np.pi*(np.pi-c))
# 格子点の数：種数 2,3 のグラフの直接の数え上げと、正弦の公式
adm=lambda a,b,c,k:(a+b+c)%2==0 and abs(a-b)<=c<=a+b and a+b+c<=2*k
ver=lambda g,k:((k+2)/2)**(g-1)*sum(np.sin(np.pi*j/(k+2))**(2-2*g) for j in range(1,k+2))
for k in range(1,6):
    R=range(k+1);N=np.array([[[1 if adm(a,b,c,k) else 0 for c in R] for b in R] for a in R])
    th=np.einsum('abc,abc->',N,N);db=np.einsum('aac,bbc->',N,N)
    k4=np.einsum('abc,ade,bdf,cef->',N,N,N,N); ch=np.einsum('aab,bcd,cde,eff->',N,N,N,N)
    print(k,'g=2',th,db,round(ver(2,k),6),(k+3)*(k+2)*(k+1)//6,' g=3',k4,ch,round(ver(3,k),6))
K=4000;print('体積 g=2',ver(2,K)/K**3,1/6,' g=3',ver(3,K)/K**6,1/180)
# Betti 数
t=sp.symbols('t')
for g in (2,3):
    print(g,sp.Poly(sp.cancel(((1+t**3)**(2*g)-t**(2*g)*(1+t)**(2*g))/((1-t**2)*(1-t**4))),t).all_coeffs()[::-1])
