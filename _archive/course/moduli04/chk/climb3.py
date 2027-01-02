import re,sys,time,itertools
from cub import *
s=int(sys.argv[1]);rng=np.random.default_rng(s);t0=time.time()
import ast
S=[ast.literal_eval(re.search(r'FOUND (\[\[.*?\]\])',open('e%d.txt'%k).read()).group(1)) for k in (1,2,3,4)]
S.append([[-0.724,0.908],[0.343,0.502],[0.839,-0.634],[0.189,-0.01],[1.059,0.468],[0.702,1.064],[-0.468,0.448],[-0.202,-0.021]])
p=np.array(S[[4,4,2,0][s-1]])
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

def solitary(c,v):
    # 実の結節の Hesse 行列（接平面の上）の行列式の符号：正なら孤立点
    _,_,H=hom(c)(v.real.astype(complex));H=H.real;Q,_=np.linalg.qr(np.c_[v.real,np.eye(3)[:,:2]+1e-3]);T=Q[:,1:];return np.linalg.det(T.T@H@T)/np.linalg.norm(T.T@H@T)**2
def qual(p,sol):
    if score(sol)[0]<12: return -9,None
    a,b,_=pencil(p);Fa,Fb=hom(a),hom(b);h=[]
    for v in sol:
        ga=Fa(v)[1];gb=Fb(v)[1];l=(-np.vdot(gb,ga)/np.vdot(gb,gb)).real;c=a+l*b;c/=np.linalg.norm(c);h.append(solitary(c,v))
    X=np.array([(v/v[2])[:2].real for v in sol]);far=max(0,(abs(X).max()-1.3))
    D=[np.linalg.norm(x-y) for x,y in itertools.combinations(X,2)]
    dp=min(np.linalg.norm(a-b) for a,b in itertools.combinations(p,2));dn=min(np.linalg.norm(x-y) for x in X for y in p)
    so=[i for i in range(12) if h[i]>0];ds=min(np.linalg.norm(X[i]-X[j]) for i in so for j in range(12) if j!=i);return min(ds,.7*dp,2.2*dn,4*min(D))-.5*far,h
_,_,S0=nodal(p,rng,3000);cur=[v for _,v in S0];q0,h=qual(p,cur)
while time.time()-t0<56:
    q=p+rng.normal(size=(8,2))*.03*rng.uniform(.1,1.5)*(rng.random((8,1))<.4)
    if abs(q).max()>1.15: continue
    try: w=warm(q,cur)
    except Exception: w=None
    if w is None: continue
    c,hh=qual(q,w)
    if c>q0 or rng.random()<np.exp((c-q0)/.0025)*(time.time()-t0<30): p,cur,q0,h=q,w,c,hh
print(q0,p.round(3).tolist(),np.round(h,2).tolist(),[(v/v[2])[:2].real.round(2).tolist() for v in cur])
