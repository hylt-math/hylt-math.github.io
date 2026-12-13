# R-C 検算：numpy のみ
import numpy as np, itertools
ok=[]
def chk(name,c): ok.append((name,bool(c))); print(("OK " if c else "NG ")+name)
# (1) b の偏角の巻き数（|z|=3/4 反時計回り）
def sm(t):  # smooth step 0->1 on [0,1]
    f=lambda s: np.where(s>0,np.exp(-1/np.maximum(s,1e-300)),0.0)
    return f(t)/(f(t)+f(1-t))
kap=lambda x: sm((x+0.5)/1.0)
mu=lambda xi: 1-sm((xi+0.25)/0.5)
b=lambda x,xi: 1-mu(xi)*(1-np.exp(2j*np.pi*kap(x)))
al=np.linspace(0,2*np.pi,20001); z=0.75*np.exp(1j*al)
w=b(z.real,z.imag); ph=np.unwrap(np.angle(w))
chk("wind b on |z|=3/4 = +1", round((ph[-1]-ph[0])/(2*np.pi))==1 and np.min(abs(w))>1e-3)
# c_-: theta in [-pi,pi], wind = +1 ; P_{1,c_-} index = wind c_- - wind 1 = 1
th=np.linspace(-np.pi,np.pi,20001); cm=np.exp(2j*np.pi*kap(th)); p2=np.unwrap(np.angle(cm))
chk("wind c_- = +1", round((p2[-1]-p2[0])/(2*np.pi))==1)
# (2) 外積代数
def basis(k): return [S for p in range(k+1) for S in itertools.combinations(range(k),p)]
def extm(wv,k):
    B=basis(k); idx={S:i for i,S in enumerate(B)}; M=np.zeros((len(B),len(B)),complex)
    for S in B:
        for j in range(k):
            if j in S: continue
            T=tuple(sorted(S+(j,))); sgn=(-1)**sum(1 for s in S if s<j)
            M[idx[T],idx[S]]+=wv[j]*sgn
    return M
k=3; rng=np.random.default_rng(1)
wv=rng.normal(size=k)+1j*rng.normal(size=k)
E=extm(wv,k); I0=E.conj().T
chk("(ext+iota)^2=|w|^2", np.allclose((E+I0)@(E+I0),np.vdot(wv,wv).real*np.eye(2**k)))
# (3) 計量を c 倍（余ベクトル）したときの随伴は c*iota0
c=0.37; B=basis(k); G=np.diag([c**len(S) for S in B])  # Lambda^p 上 c^p 倍
iota=np.linalg.inv(G)@E.conj().T@G
chk("iota = c*iota0", np.allclose(iota,c*I0))
# (4) 立体射影 gamma_S の計量と dh
x=rng.normal(size=k); r=x@x; phi=2/(1+r)
def gS(x): r=x@x; return np.concatenate([2*x/(1+r),[(r-1)/(r+1)]])
J=np.array([(gS(x+1e-6*e)-gS(x-1e-6*e))/2e-6 for e in np.eye(k)]).T
chk("metric = phi^2 I", np.allclose(J.T@J,phi**2*np.eye(k),atol=1e-6))
chk("dh = phi^2 x (S)", np.allclose(J[-1],phi**2*x,atol=1e-6))
def gN(x): r=x@x; return np.concatenate([2*x/(1+r),[(1-r)/(r+1)]])
JN=np.array([(gN(x+1e-6*e)-gN(x-1e-6*e))/2e-6 for e in np.eye(k)]).T
chk("dh = -phi^2 x (N)", np.allclose(JN[-1],-phi**2*x,atol=1e-6))
# (5) q'_1 = -s_k^-
xx=rng.normal(size=k); xi=rng.normal(size=k)
s=lambda v: extm(v,k)+extm(v,k).conj().T
chk("ext_{-x+i xi}+iota = -(s at x - i xi)", np.allclose(s(-xx+1j*xi),-s(xx-1j*xi)))
# (6) d+d^* のシンボル i(ext_xi - iota_xi) = ext_{i xi}+iota_{i xi}
chk("sigma(d+d*) = ext_{i xi}+iota_{i xi}", np.allclose(1j*(extm(xi,k)-extm(xi,k).T),s(1j*xi)))
print(all(v for _,v in ok), len(ok))
