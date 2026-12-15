import numpy as np, itertools, math
# quaternion left/right mult matrices on basis 1,i,j,k
def qmul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
E=np.eye(4)
L=lambda q: np.array([qmul(q,E[c]) for c in range(4)]).T
R=lambda q: np.array([qmul(E[c],q) for c in range(4)]).T
rng=np.random.default_rng(0)
q=np.r_[0,rng.normal(size=3)]; q/=np.linalg.norm(q)
u=np.r_[0,rng.normal(size=3)]; u-=q*np.dot(q,u)
J=L(q); A=L(u); B=L(qmul(q,u))
theta=-np.trace(J@A@B)/(8*math.pi)
print("theta",theta, np.dot(u,u)/(2*math.pi))
# orientation of (1,J1,j,Jj) for L_i and R_i
i=np.array([0,1,0,0.]); j=np.array([0,0,1,0.])
for M in (L(i),R(i)):
    print(np.linalg.det(np.array([E[0],M@E[0],j,M@j]).T))
# theta formula -1/8pi tr(JAB) vs (i/2pi) tr_C(-1/4[A,B]) for random J in Gamma_l, A,B in m_J
l=3; n=2*l
J0=np.zeros((n,n))
for k in range(l): J0[2*k+1,2*k]=1; J0[2*k,2*k+1]=-1
def proj_m(X): return 0.5*(X+J0@X@J0)
X=rng.normal(size=(n,n)); X=X-X.T; A=proj_m(X)
Y=rng.normal(size=(n,n)); Y=Y-Y.T; B=proj_m(Y)
F=-0.25*(A@B-B@A)
# complex trace: complex basis e_{2k} with J e_{2k}=e_{2k+1}; T commuting with J
Fc=0.5*(F-J0@F@J0)  # F commutes with J? check
print("F commutes with J:",np.allclose(F@J0,J0@F))
trC=sum(F[2*k,2*k]+1j*F[2*k+1,2*k] for k in range(l))
print((1j/(2*math.pi))*trC, -np.trace(J0@A@B)/(8*math.pi))
# Td(y)Td(-y) = (y/2/sinh(y/2))^2
y=0.37; Td=lambda x: x/(1-math.exp(-x))
print(Td(y)*Td(-y),(y/2/math.sinh(y/2))**2)
# GRR identity: e^{x} Td(x)^{-1} Td(x)Td(-x) = Td(x)  (E=T^{1,0})
x=0.81; print(math.exp(x)/Td(x)*Td(x)*Td(-x), Td(x))
# prop core: (-1)^l prod (1-e^x)/x == Ahat^{-1} e^{x/2}
print(-(1-math.exp(x))/x, math.sinh(x/2)/(x/2)*math.exp(x/2))
# CP1 example k=0..3 numerically
a,b=0.3,-0.55
for k in range(4):
    f=lambda X: math.exp(k*X)*Td(2*X+a+b)
    beta=(f(-a)-f(-b))/(b-a)
    print(k,beta,sum(math.exp(-(k-i)*a-i*b) for i in range(k+1)))
