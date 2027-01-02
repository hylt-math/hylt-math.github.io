import sys,time,itertools
from cub import *
s=int(sys.argv[1]);rng=np.random.default_rng(s);t0=time.time();best=None
def line(): a=rng.uniform(0,np.pi);return np.array([np.cos(a),np.sin(a),-rng.uniform(-.7,.7)])
while time.time()-t0<45:
    L=[line() for _ in range(3)];M=[line() for _ in range(3)];p=[]
    for l in L:
        for m in M:
            c=np.cross(l,m);p.append(c[:2]/c[2])
    p=np.array(p)
    if abs(p).max()>1.25 or min(np.linalg.norm(a-b) for a,b in itertools.combinations(p,2))<.3: continue
    p=p[:8]+rng.normal(size=(8,2))*.06
    if min(np.linalg.norm(a-b) for a,b in itertools.combinations(p,2))<.28: continue
    a,b,sol=nodal(p,rng,300);nr=sum(abs(l.imag)<1e-7*(1+abs(l)) for l,_ in sol)
    if best is None or nr>best[0] or nr==12: best=(nr,len(sol),p.round(3).tolist());print(best,flush=True)
