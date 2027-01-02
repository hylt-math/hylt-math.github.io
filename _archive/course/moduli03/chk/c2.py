import sympy as sp, numpy as np, itertools
# G_line
x=sp.symbols('x1:4');y=sp.symbols('y1:4');s=[sp.Function('s')(x[i],y[i]) for i in range(3)]
br=lambda f,g:sum(s[i]*(f.diff(x[i])*g.diff(y[i])-f.diff(y[i])*g.diff(x[i])) for i in range(3))
c1=(y[1]-y[0])/(x[1]-x[0]);c0=y[0]-c1*x[0];c1p=(y[2]-y[1])/(x[2]-x[1])
print('G_line',sp.simplify(br(c0,c1)),sp.simplify(br(c1,c1p)-s[1]*(c1-c1p)/((x[1]-x[0])*(x[2]-x[1]))))
# cubic through 4 pts (Vandermonde), arbitrary s numeric
rng=np.random.default_rng(1);n=4
X=rng.normal(size=n);Y=rng.normal(size=n)
S=1+X**2+np.sin(Y)
V=np.vander(X,n,increasing=True);C=np.linalg.solve(V,Y);Vi=np.linalg.inv(V)
dY=Vi # dC/dY
slope=sum(k*C[k]*X**(k-1) for k in range(1,n))
dX=-Vi*slope
B=(dX*S)@dY.T-(dY*S)@dX.T
print('points',abs(B).max(),abs(dX).max())
# kappa Casimir
a,b,c=sp.symbols('a b c');k=a*a+b*b+c*c-a*b*c-2
J={('a','b'):(a*b-2*c)/2,('b','c'):(b*c-2*a)/2,('c','a'):(c*a-2*b)/2}
pb=lambda f,g:sum(v*(f.diff(sp.Symbol(p))*g.diff(sp.Symbol(q))-f.diff(sp.Symbol(q))*g.diff(sp.Symbol(p))) for (p,q),v in J.items())
print('casimir',[sp.expand(pb(v,k)) for v in(a,b,c)],'jacobi',sp.expand(pb(a,pb(b,c))+pb(b,pb(c,a))+pb(c,pb(a,b))))
# Goldman bracket vs matrices: twist by theta_a changes y at rate (2z-xy)/(4 sin) ; {x,y} sign/size
# chi(End0 E) on CP2 : chi = int ch.td, ch=3-4c2 h^2, td=1+3h/2+h^2
c2=sp.symbols('c2');print('chi',3*1-4*c2)
# Higgs genus2 poly, fixed curve
t=sp.symbols('t');print(sp.expand(1+t**2+4*t**3+t**4+t**6+t**4*(1+34*t+t**2)))
# D4 fibre
M=np.diag([-2]*5);M[0,1:]=M[1:,0]=1;F=np.array([2,1,1,1,1]);print('D4',M@F,F@M@F,5*2-4)
# volumes: tetrahedron vs pyramid Monte Carlo
P=rng.uniform(0,np.pi,(2000000,3));p,q,r=P.T
T=(abs(p-q)<=r)&(r<=np.minimum(p+q,2*np.pi-p-q));Q=(r<=2*p)&(r<=2*np.pi-2*p)&(r<=2*q)&(r<=2*np.pi-2*q)
print('vol',T.mean(),Q.mean())
# nonsplit selfextension on elliptic curve via constant matrices: End0 commuting with unipotent holonomy
# F2 = C^2 x C / (z,v)->(z+1,v),(z+tau,exp(N)v); holomorphic endos: solve in Fourier: f(z+1)=f, f(z+tau)=U f U^-1
tau=.3+1.1j;U=np.array([[1,1],[0,1.]]);bas=[np.array([[1,0],[0,-1.]]),np.array([[0,1.],[0,0]]),np.array([[0,0],[1.,0]])]
def co(m):return np.array([m[0,0],m[0,1],m[1,0]])
A=np.array([co(U@b_@np.linalg.inv(U)) for b_ in bas]).T
print('h0',sum(3-np.linalg.matrix_rank(np.exp(2j*np.pi*m*tau)*np.eye(3)-A,tol=1e-9) for m in range(-5,6)))
# Hitchin eq for diag metric: [phi,phi*] check
u,q_=.37,.8-.5j
H=np.diag([np.exp(-u),np.exp(u)]) # |e+|^2=e^-u,|e-|^2=e^u
ph=np.array([[0,q_],[1,0]]);ad=np.linalg.inv(H)@ph.conj().T@H
print('comm',(ph@ad-ad@ph)[1,1].real,np.exp(2*u)-abs(q_)**2*np.exp(-2*u))
