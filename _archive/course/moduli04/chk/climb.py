import sys,time,itertools
from cub import *
s=int(sys.argv[1]);rng=np.random.default_rng(s);t0=time.time()
S={1:[[-0.341,-0.793],[0.15,0.948],[-0.223,0.993],[-0.293,-0.174],[0.764,-0.492],[0.981,0.651],[0.629,0.344],[-0.72,-0.505]],
2:[[-0.689,0.91],[0.346,0.518],[0.868,-0.758],[0.208,-0.038],[0.952,0.561],[0.667,0.991],[-0.462,0.444],[-0.237,-0.047]]}
p=np.array(S[1+s%2])
def warm(p,prev):
    a,b,_=pencil(p);Fa,Fb=hom(a),hom(b);sol=[]
    for v in prev:
        v=v/np.linalg.norm(v);_,ga,_=Fa(v);_,gb,_=Fb(v);l=-np.vdot(gb,ga)/np.vdot(gb,gb)
        for it in range(25):
            _,ga,Ha=Fa(v);_,gb,Hb=Fb(v);r=np.r_[ga+l*gb,0];J=np.zeros((4,4),complex);J[:3,:3]=Ha+l*Hb;J[:3,3]=gb;J[3,:3]=v.conj()
            d=np.linalg.solve(J,-r);n=np.linalg.norm(d);d*=min(1,.5/n) if n>0 else 1;v=v+d[:3];l+=d[3];v/=np.linalg.norm(v)
            if n<1e-12: break
        if n>1e-9: return None
        v=v/v[np.argmax(abs(v))]
        if any(np.linalg.norm(np.cross(v,w))<1e-6 for w in sol): return None
        sol.append(v)
    return sol
def im(v): return np.linalg.norm(np.cross(v,v.conj()))/np.linalg.norm(v)**2
def score(sol): x=[im(v) for v in sol];return sum(t<1e-7 for t in x),min([t for t in x if t>=1e-7],default=0)
_,_,S0=nodal(p,rng,3000);cur=[v for _,v in S0];sc=score(cur);best=sc
while time.time()-t0<50:
    q=p+rng.normal(size=(8,2))*.03*rng.uniform(.1,1.5)*(rng.random((8,1))<.4)
    if min(np.linalg.norm(a-b) for a,b in itertools.combinations(q,2))<.3*min(1,(time.time()-t0)/10) or abs(q).max()>1.15: continue
    try: w=warm(q,cur)
    except Exception: w=None
    if w is None:
        _,_,S1=nodal(q,rng,300);w=[v for _,v in S1]
        if len(w)<12: continue
    c=score(w)
    if c[0]>sc[0] or (c[0]==sc[0] and c[1]<sc[1]): p,cur,sc=q,w,c
    if sc[0]==12: print('FOUND',p.round(3).tolist(),[round(im(v),4) for v in cur]);break
print(sc,p.round(3).tolist())
