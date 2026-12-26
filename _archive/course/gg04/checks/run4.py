import random,sys,time
from fractions import Fraction as F
from toric4 import *
seed=int(sys.argv[1]);random.seed(seed);t0=time.time()
fans={'P2':[fan_proj(2)],'P1P1':[fan_proj(1)]*2,'P4':[fan_proj(4)],'P2P2':[fan_proj(2)]*2,'P1P3':[fan_proj(1),fan_proj(3)]}
good=bad=skip=nN=nNok=0
name=sys.argv[2]; X=T(fans[name]);n=X.n;box=int(sys.argv[3])
while time.time()-t0<float(sys.argv[4]):
    A=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i): A[i][j]=random.randint(-2,2);A[j][i]=-A[i][j]
    if sp.Matrix(A).det()==0: continue
    a=[random.randint(-2,2) for _ in X.rays]
    d=random.choice([1,1,1,2,3]);rho=[F(random.randint(-2*d,2*d),d) for _ in range(n)]
    f,N,info=X.formula(A,a,rho); mid=[i for i in info if 0<len(i[0])<n]
    
    if not N: skip+=1; continue
    g=X.direct2(A,a,rho)
    if N:
        if f==g: good+=1
        else: bad+=1; bad<4 and print('MISMATCH',A,a,rho,f,g,info[:6],flush=True)
        nN+= bool(mid)
        if nN<3 and mid: print('ok' if f==g else 'x',f,g,[(len(i[0]),i) for i in mid][:3])
    else:
        skip+=1; nNok+= f==g
print(name,'good',good,'bad',bad,'with-intermediate',nN,'nonN',skip,'(of which equal',nNok,')')
