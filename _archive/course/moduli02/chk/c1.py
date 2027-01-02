import numpy as np, sympy as sp, itertools, math
from scipy import integrate, optimize
rng=np.random.default_rng(1)
ok=lambda n,c:print(('OK ' if c else 'NG '),n)
# hexagon from explicit construction
def hexa(a,b,c):
    G=-np.array([[-1,math.cosh(c),math.cosh(b)],[math.cosh(c),-1,math.cosh(a)],[math.cosh(b),math.cosh(a),-1]])
    w,V=np.linalg.eigh(G); # G = N J N^T
    i=np.argsort(w)[::-1]; w=w[i];V=V[:,i]; return V*np.sqrt(abs(w)),w
J=np.diag([1,1,-1.])
e=0
for _ in range(50):
    a,b,c=rng.uniform(.1,3,3); N,w=hexa(a,b,c); assert w[0]>0 and w[1]>0 and w[2]<0
    ip=lambda x,y:x@J@y
    # vertices: intersection of n_i line with common perpendicular : foot on n1 towards n2
    def foot(i,j):
        v=-(N[j]-ip(N[j],N[i])*N[i]); v=v/math.sqrt(-ip(v,v)); return v if v[2]>0 else -v
    d=lambda p,q:math.acosh(max(1,-ip(p,q)))
    L=[d(foot(1,2),foot(2,1)),d(foot(0,2),foot(2,0)),d(foot(0,1),foot(1,0))]
    e=max(e,np.abs(np.array(L)-[a,b,c]).max())
    ap=d(foot(0,1),foot(0,2))
    e=max(e,abs(math.cosh(ap)-(math.cosh(a)+math.cosh(b)*math.cosh(c))/math.sinh(b)/math.sinh(c)))
    # altitude: black side n1.. distance between orange side a line and black n1
    # pentagon: sinh(a1) sinh(delta)=cosh(b). orange a line = common perp of n2,n3: normal m
    m=np.cross(J@N[1],J@N[2]); m=m/math.sqrt(ip(m,m))
    dl=math.acosh(abs(ip(m,N[0]))); # distance from cuff a to opposite seam n1
    # foot on cuff a
    f=N[0]-ip(N[0],m)*m; f=f/math.sqrt(-ip(f,f)); f=f if f[2]>0 else -f
    a1=d(f,foot(1,2)); a2=d(f,foot(2,1)); e=max(e,abs(a1+a2-a))
    r=sorted([math.sinh(a1)*math.sinh(dl),math.sinh(a2)*math.sinh(dl)]); t=sorted([math.cosh(b),math.cosh(c)])
    e=max(e,abs(r[0]-t[0]),abs(r[1]-t[1]))
ok('六角形・五角形 %.1e'%e,e<1e-6)
# Fricke
e=0
for _ in range(200):
    l=rng.uniform(.2,4);t=rng.uniform(-5,5)
    c=1/math.tanh(l/2); q=1/math.sinh(l/2); s=t/2
    A=np.diag([math.exp(l/2),math.exp(-l/2)]);B=np.array([[c*math.exp(s),q],[q,c*math.exp(-s)]])
    I=np.linalg.inv
    x,y,z=np.trace(A),np.trace(B),np.trace(A@I(B))
    e=max(e,abs(np.trace(A@B@I(A)@I(B))+2)/1e3,abs(x-2*math.cosh(l/2)),abs(y-2*c*math.cosh(t/2)),abs(z-2*c*math.cosh((t-l)/2)),abs(x*x+y*y+z*z-x*y*z)/(x*y*z))
ok('Fricke の式 %.1e'%e,e<1e-8)
# 2-form in a,b
l,t=sp.symbols('l t',positive=True)
x=2*sp.cosh(l/2);y=2*sp.coth(l/2)*sp.cosh(t/2);z=2*sp.coth(l/2)*sp.cosh((t-l)/2)
a=x/y/z;b=y/z/x;cc=z/x/y
Jc=sp.lambdify((l,t),(sp.diff(a,l)*sp.diff(b,t)-sp.diff(a,t)*sp.diff(b,l))/(a*b*cc))
v=[Jc(*rng.uniform(.3,3,2)) for _ in range(10)]; ok('|dl dtau|=da db/(abc): '+str(np.round(v[:3],8)),np.allclose(np.abs(v),1))
# volumes
I1=integrate.dblquad(lambda b,a:1/(a*b*(1-a-b)),0,.5,lambda a:.5-a,lambda a:.5,epsabs=1e-8)[0]
ok('中点三角形 %.6f %.6f'%(I1,math.pi**2/2),abs(I1-math.pi**2/2)<1e-4)
# fundamental domain in (l,tau): x<=y<=z etc -> x shortest, 0<=tau<=l/... area
def inD(l,t):
    x=2*np.cosh(l/2);y=2/np.tanh(l/2)*np.cosh(t/2);z=2/np.tanh(l/2)*np.cosh((t-l)/2)
    return x<=min(y,z)
# x shortest, modulo twist tau in[0,l): one copy of M11
f=lambda l:integrate.quad(lambda t:1.0*inD(l,t),0,l,limit=200,points=[l/2])[0]
# exact boundary: for given l, condition cosh(t/2)>=sinh(l/2), cosh((l-t)/2)>=sinh(l/2)
def f2(l):
    s=math.sinh(l/2)
    if s<=1: return l
    t0=2*math.acosh(s); return max(0,l-2*t0)
I2=integrate.quad(f2,0,2*math.acosh(1.5)+.5,points=[2*math.asinh(1),2*math.acosh(1.5)],limit=400)[0]
ok('(l,tau) の基本領域 %.6f %.6f'%(I2,math.pi**2/6),abs(I2-math.pi**2/6)<1e-5)
# McShane at random points
def mcs(x,y,z,D=1e6):
    h=lambda x:.5*(1-math.sqrt(1-4/x/x)); S=h(x)+h(y)+h(z); st=[(x,y,z),(y,z,x),(z,x,y)]
    while st:
        x,y,z=st.pop(); n=x*y-z
        if n>D: continue
        S+=h(n); st+= [(x,n,y),(y,n,x)]
    return S
def red(T):
    T=sorted(T)
    while T[0]*T[1]-T[2]<T[2]-1e-12: T=sorted([T[0],T[1],T[0]*T[1]-T[2]])
    return T
m=0;mx=0
for _ in range(12):
    l0,t0=rng.uniform(.7,2),rng.uniform(-2,2); c=1/math.tanh(l0/2)
    T=red([2*math.cosh(l0/2),2*c*math.cosh(t0/2),2*c*math.cosh((t0-l0)/2)]); m=max(m,abs(mcs(*T)-.5)); mx=max(mx,T[0])
ok('McShane 乱数 %.1e'%m,m<1e-4)
for _ in range(20000):
    a,b,c=rng.dirichlet([1,1,1]); 
    if max(a,b,c)<=.5: mx=max(mx,1/math.sqrt(sorted([a,b,c])[1]*sorted([a,b,c])[2]))
ok('最短トレース<=3: %.4f'%mx,mx<=3+1e-9)
h=lambda x:.5*(1-math.sqrt(1-4/x/x)); S=0
for x,n in((3,3),(6,3),(15,6),(39,6),(87,6)): S+=n*h(x); print('   ',x,n,'%.6f %.6f'%(h(x),S))
# count of curves by trace
from collections import Counter
C=Counter({3:3}); st=[(3,3,3)]*3
while st:
    x,y,z=st.pop(); n=x*y-z
    if n>600: continue
    C[n]+=1; st+=[(x,n,y),(y,n,x)]
print('   ',sorted(C.items()))
# cosine formula: y along twist vs angle from axes
def axis(M):
    w=np.roots([M[1,0],M[1,1]-M[0,0],-M[0,1]]); return sorted(w.real)
e=0
for _ in range(50):
    l0=rng.uniform(.3,3);t0=rng.uniform(-3,3)
    Y=lambda t:2*math.acosh(1/math.tanh(l0/2)*math.cosh(t/2))
    d=(Y(t0+1e-5)-Y(t0-1e-5))/2e-5
    c=1/math.tanh(l0/2);q=1/math.sinh(l0/2)
    B=np.array([[c*math.exp(t0/2),q],[q,c*math.exp(-t0/2)]]); p,r=axis(B) # axis semicircle crossing imaginary axis
    R=(r-p)/2;C0=(r+p)/2; y0=math.sqrt(R*R-C0*C0)
    # direction of B translation: attracting point
    att=max((p,r),key=lambda w:abs(B[1,0]*w+B[1,1])) 
    tg=np.array([y0,C0])/R; tg=tg if att==r else -tg   # tangent (dx,dy) at (0,y0)
    # alpha direction on right of beta: going right (dx>0) means... approaching from left to right, right-hand = down
    right=np.array([0,-1.]) if tg[0]>0 else np.array([0,1.])
    e=max(e,abs(abs(d)-abs(tg@right))); sg=np.sign(d)*np.sign(tg@right); 
ok('余弦公式（大きさ） %.1e'%e,e<1e-6)
print('   B で alpha に対しひねりの向き sign',sg)
# torus tau
e=0
for _ in range(200):
    ta=complex(rng.normal(),rng.uniform(.2,2));ph=.95*math.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
    t2=(ta+ph*ta.conjugate())/(1+ph); d=math.acosh(1+abs(t2-ta)**2/2/t2.imag/ta.imag); e=max(e,abs(d-math.log((1+abs(ph))/(1-abs(ph)))))
ok('トーラスの距離 %.1e'%e,e<1e-7)
# orbifold minimum
best=min((1-sp.Rational(1,i)-sp.Rational(1,j)-sp.Rational(1,k)) for i in range(2,15) for j in range(i,20) for k in range(j,60) if 1-sp.Rational(1,i)-sp.Rational(1,j)-sp.Rational(1,k)>0); ok('最小の軌道体 '+str(best),best==sp.Rational(1,42))
# polygon vertex classes
def classes(n,pairs): # side i from v_i to v_i+1, pair (i,j): reversed
    p=list(range(n))
    def f(x):
        while p[x]!=x:x=p[x]
        return x
    for i,j in pairs:
        p[f(i)]=f((j+1)%n); p[f((i+1)%n)]=f(j)
    return sorted(Counter(f(i) for i in range(n)).values())
for g in(2,3,4):
    P=[x for k in range(g) for x in((4*k,4*k+2),(4*k+1,4*k+3))]
    print('   4g角形',g,classes(4*g,P),'4g+2',classes(4*g+2,[(i,i+2*g+1) for i in range(2*g+1)]),'対辺4g',classes(4*g,[(i,i+2*g) for i in range(2*g)]))
# stable graphs
def stable(g):
    out=Counter()
    for V in range(1,2*g-1):
        prs=[(i,j) for i in range(V) for j in range(i,V)]
        seen=set()
        for E in range(0,3*g-2):
            for es in itertools.combinations_with_replacement(prs,E):
                q=list(range(V))
                def f(x):
                    while q[x]!=x:x=q[x]
                    return x
                for i,j in es:q[f(i)]=f(j)
                if len({f(i) for i in range(V)})>1: continue
                b=E-V+1
                if b>g: continue
                val=[sum((i==v)+(j==v) for i,j in es) for v in range(V)]
                for gs in itertools.product(range(g-b+1),repeat=V):
                    if sum(gs)!=g-b or any(2*gs[v]-2+val[v]<=0 for v in range(V)):continue
                    key=min((tuple(gs[s.index(v)] for v in range(V)),tuple(sorted(tuple(sorted((s[i],s[j]))) for i,j in es))) for s in itertools.permutations(range(V)))
                    if key not in seen: seen.add(key); out[E]+=1
    return sorted(out.items())
print('   安定グラフ g=2',stable(2)); 
def cubic(n):
    prs=[(i,j) for i in range(n) for j in range(i,n)]; seen=set()
    for es in itertools.combinations_with_replacement(prs,3*n//2):
        if any(sum((i==v)+(j==v) for i,j in es)!=3 for v in range(n)):continue
        q=list(range(n))
        def f(x):
            while q[x]!=x:x=q[x]
            return x
        for i,j in es:q[f(i)]=f(j)
        if len({f(i) for i in range(n)})>1: continue
        seen.add(min(tuple(sorted(tuple(sorted((s[i],s[j]))) for i,j in es)) for s in itertools.permutations(range(n))))
    return len(seen)
print('   3 価のグラフ',cubic(2),cubic(4))
