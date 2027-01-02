import sys
sys.path[:0]=['/home/user/w/moduli04/fig','/home/user/w/moduli04/chk']
import numpy as np
from folia import solve,real,g
from shapely.geometry import LineString
m=0;bad=0
for e in (.5,.95):
    A=[np.stack(real(solve(w+0j,e,'A')[0]),-1) for w in np.linspace(-1.3,1.3,9)];B=[np.stack(real(solve(w+0j,e,'B')[0]),-1) for w in np.linspace(-1.3,1.3,9)]
    for a in A:
        for b in B:
            x=LineString(a).intersection(LineString(b));bad+=(x.geom_type!='Point')
    for F in (A,B):
        for i in range(8): bad+=not LineString(F[i]).intersection(LineString(F[i+1])).is_empty
print('葉の交わり：A と B は 1 点、同じ族は交わらない。違反',bad)
from cub import *
from cubdat import PT
from collections import Counter
rng=np.random.default_rng(3);C=Counter()
for t in range(60):
    p=PT+rng.normal(size=(8,2))*.05*(t>0);a,b,sol=nodal(p,rng,3000)
    if len(sol)<12: continue
    Fa,Fb=hom(a),hom(b);c=i=0
    for l,v in sol:
        if np.linalg.norm(np.cross(v,v.conj()))>1e-7: continue
        ga=Fa(v)[1];gb=Fb(v)[1];l=(-np.vdot(gb,ga)/np.vdot(gb,gb)).real;H=hom(a+l*b)(v.real.astype(complex))[2].real;Q,_=np.linalg.qr(np.c_[v.real,rng.normal(size=(3,2))]);T=Q[:,1:]
        if np.linalg.det(T.T@H@T)>0:i+=1
        else:c+=1
    assert c-i==8;C[(c,i)]+=1
print(C)
