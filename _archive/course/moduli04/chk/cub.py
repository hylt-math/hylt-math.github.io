# 8点を通る3次曲線のペンシルの中の結節曲線12本
import numpy as np, sympy as sp, sys, itertools
from numpy.polynomial import polynomial as P
mon=[(i,j) for i in range(4) for j in range(4-i)]
def pencil(pts):
    A=np.array([[x**i*y**j for i,j in mon] for x,y in pts]);_,s,V=np.linalg.svd(A);return V[-2],V[-1],s
def ev(c,x,y): return sum(a*x**i*y**j for a,(i,j) in zip(c,mon))
def hom(c): # 同次の係数と偏微分を返す関数
    def F(v):
        x,y,z=v;g=np.zeros(3,complex);H=np.zeros((3,3),complex);f=0
        for a,(i,j) in zip(c,mon):
            k=3-i-j;e=(i,j,k)
            def m(e): return 0 if min(e)<0 else x**e[0]*y**e[1]*z**e[2]
            f+=a*m(e)
            for p in range(3):
                e1=list(e);e1[p]-=1;g[p]+=a*e[p]*m(e1)
                for q in range(3):
                    e2=list(e1);e2[q]-=1;H[p,q]+=a*e[p]*e1[q]*m(e2) if e1[p]>=0 else 0
        return f,g,H
    return F
def nodal(pts,rng,tries=4000):
    a,b,s=pencil(pts);Fa,Fb=hom(a),hom(b);sol=[]
    for t in range(tries):
        v=rng.normal(size=3)+1j*rng.normal(size=3)*(t%2);v/=np.linalg.norm(v)
        _,ga,_=Fa(v);_,gb,_=Fb(v);l=-np.vdot(gb,ga)/np.vdot(gb,gb)
        for it in range(40):
            _,ga,Ha=Fa(v);_,gb,Hb=Fb(v);r=np.r_[ga+l*gb,0];J=np.zeros((4,4),complex);J[:3,:3]=Ha+l*Hb;J[:3,3]=gb;J[3,:3]=v.conj()
            try: d=np.linalg.solve(J,-r)
            except: break
            n=np.linalg.norm(d);d*=min(1,.5/n) if n>0 else 1;v=v+d[:3];l+=d[3];v/=np.linalg.norm(v)
            if n<1e-12: break
        else: continue
        if n<1e-10 and np.linalg.norm(ga+l*gb)<1e-9:
            v=v/v[np.argmax(abs(v))]
            if all(abs(l-m[0])>1e-6*(1+abs(l)) for m in sol): sol.append((l,v))
        if len(sol)==12: break
    return a,b,sol
if __name__=='__main__':
    seed=int(sys.argv[1]);rng=np.random.default_rng(seed);best=None
    import time;t0=time.time()
    while time.time()-t0<50:
        pts=rng.uniform(-1,1,(8,2))
        if min(np.linalg.norm(p-q) for p,q in itertools.combinations(pts,2))<.35: continue
        a,b,sol=nodal(pts,rng,400)
        nr=sum(abs(l.imag)<1e-7*(1+abs(l)) for l,_ in sol)
        if best is None or nr>best[0]: best=(nr,len(sol),pts.round(3).tolist());print(best,flush=True)
