from toric4 import *
import random,time
X=T([fan_proj(2)]*2)
bl=[[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]]
print(X.rays)
a=[0,0,1,0,0,1];z=[0]*4
print('block',X.formula(bl,a,z)[:2],X.direct2(bl,a,z))
g=[[0,1,3,7],[-1,0,11,2],[-3,-11,0,5],[-7,-2,-5,0]]
print('gen',X.formula(g,a,z)[:2],X.direct2(g,a,z))
# trivial coefficient E=O
print('O block',X.formula(bl,[0]*6,z)[:2]); print('O gen',X.formula(g,[0]*6,z)[:2])
random.seed(5);t=time.time();best=[]
while time.time()-t<40:
    A=[[0]*4 for _ in range(4)]
    for i in range(4):
        for j in range(i): A[i][j]=random.choice([0,0,1,-1,2]);A[j][i]=-A[i][j]
    if A[0][1]*A[2][3]-A[0][2]*A[1][3]+A[0][3]*A[1][2]==0: continue
    rho=[F(random.choice([1,-1,3]),2) if random.random()<.8 else F(random.choice([1,2]),3) for _ in range(4)]
    a=[0,0,random.randint(0,1),0,0,random.randint(0,1)]
    r=[sum(p*q for p,q in zip(rho,u))-ai for u,ai in zip(X.rays,a)]
    if any(x.denominator==1 for x in r): continue
    f,N,info=X.formula(A,a,rho)
    if N and f!=[0,0,0,0,9,0,0,0,0]: best.append((sum(abs(x) for q in A for x in q),A,a,[str(x) for x in rho],[str(x) for x in r],f,[i for i in info if len(i[0])==2],X.direct2(A,a,rho)))
best.sort(key=lambda b:b[0])
for b in best[:4]: print(b)
