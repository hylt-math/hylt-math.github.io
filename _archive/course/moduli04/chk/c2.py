# 8 点を通る結節 3 次曲線：乱数の点で、全部の本数と c-i
import sys,time
sys.path[:0]=['/home/user/w/moduli04/chk']
from cub import *
rng=np.random.default_rng(int(sys.argv[1]));t0=time.time();o=[]
while time.time()-t0<40:
    p=rng.uniform(-1,1,(8,2));a,b,sol=nodal(p,rng,5000)
    if len(sol)<12: continue
    Fa,Fb=hom(a),hom(b);c=i=0
    for l,v in sol:
        if np.linalg.norm(np.cross(v,v.conj()))>1e-7: continue
        ga=Fa(v)[1];gb=Fb(v)[1];l=(-np.vdot(gb,ga)/np.vdot(gb,gb)).real;q=a+l*b;v=v.real;H=hom(q)(v.astype(complex))[2].real;Q,_=np.linalg.qr(np.c_[v,rng.normal(size=(3,2))]);T=Q[:,1:];d=np.linalg.det(T.T@H@T)
        if d>0:i+=1
        else:c+=1
    o.append((c,i));assert c-i==8,(c,i)
from collections import Counter;print(Counter(o))
