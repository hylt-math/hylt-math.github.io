# 統合論文 v1.6 用の独立な検算：非可換幾何4 定理7.5（m=2、任意の F）と命題7.4（退化した F）
import sympy as sp, itertools, random
x=sp.symbols('x1:4'); X=lambda i:x[i]
def PF(F):
    d=[sp.diff(F,v) for v in x]; e={(0,1):d[2],(1,2):d[0],(2,0):d[1]}
    return lambda i,j: 0 if i==j else (e[(i,j)] if (i,j) in e else -e[(j,i)])
s={}
for i in range(3):
    for j in range(i,3): s[i,j]=s[j,i]=sp.Symbol(f's{i+1}{j+1}')
V=[s[i,j] for i in range(3) for j in range(i,3)]; I=[(i,j) for i in range(3) for j in range(i,3)]
def br(F):
    p=PF(F)
    def co(i,k):
        P=sp.Poly(p(i,k),*x); M=sp.zeros(3,3)
        for m,c in P.terms():
            l=[t for t in range(3) for _ in range(m[t])]
            if len(l)==2: M[l[0],l[1]]+=c/2; M[l[1],l[0]]+=c/2
        return M
    C={(i,k):co(i,k) for i in range(3) for k in range(3)}
    def Pi(i,k,j,l,t):
        M=C[i,k]; return sum(M[u,v]*(t*(s[u,j]*s[v,l]+s[u,l]*s[v,j]-s[u,v]*s[j,l])+(1-t)*s[u,v]*s[j,l]) for u in range(3) for v in range(3) if M[u,v]!=0)
    return lambda t:[[sp.expand(Pi(i,k,j,l,t)+Pi(i,l,j,k,t)+Pi(j,k,i,l,t)+Pi(j,l,i,k,t)) for (k,l) in I] for (i,j) in I]
def jac(B):
    n=6; D=[[[sp.diff(B[a][b],v) for v in V] for b in range(n)] for a in range(n)]
    f=lambda a,b,c: sum(D[b][c][d]*B[a][d] for d in range(n))
    return all(sp.expand(f(a,b,c)+f(b,c,a)+f(c,a,b))==0 for a,b,c in itertools.combinations(range(n),3))
random.seed(5)
mons=[sp.prod(m) for m in itertools.combinations_with_replacement(x,3)]
Fs={'random1':sum(random.randint(-4,4)*m for m in mons),'random2':sum(random.randint(-4,4)*m for m in mons),'Fermat':sum(v**3 for v in x)/3,'cusp':x[0]**3-x[1]**2*x[2],'node':x[1]**2*x[2]-x[0]**3-x[0]**2*x[2]}
for n,F in Fs.items():
    B=br(F); p=PF(F); r=[]
    for t in (sp.Integer(1),sp.Rational(1,4),sp.Rational(1,2)):
        b=B(t); sub={s[i,j]:x[i]*x[j] for (i,j) in I}
        def pb(f,g): return sp.expand(sum(sp.diff(f,x[a])*sp.diff(g,x[c])*p(a,c) for a in range(3) for c in range(3)))
        res=all(sp.expand(b[a][c].subs(sub,simultaneous=True)-pb(sub[V[a]],sub[V[c]]))==0 for a in range(6) for c in range(a+1,6))
        r.append((str(t),'restr',res,'Jacobi',jac(b)))
    print(n,r)
vf=lambda *t:list(t); x1,x2,x3=x
def wed(A,B): return lambda i,j: sp.expand(A[i]*B[j]-A[j]*B[i])
def lie(A,B): return [sp.expand(sum(A[k]*sp.diff(B[i],x[k])-B[k]*sp.diff(A[i],x[k]) for k in range(3))) for i in range(3)]
cases=[(x3**3/3,[([x3,0,0],[0,x3,0],0)]),(x1*x3**2,[([0,x3,0],[-2*x1,0,x3],-1)]),(x1*x2*x3,[([x1,0,-x3],[0,x2,-x3],0)]),
(x3*(x2**2-2*x1*x3),[([x2,x3,0],[4*x1,x2,-2*x3],3)]),(x1*x2*(x1+x2),[([0,0,x1],[x1,-2*x2,-2*x3],-3),([0,0,x2],[2*x1,-x2,2*x3],3)])]
for F,L in cases:
    p=PF(F); ok=all(sp.expand(sum(wed(A,B)(i,j) for A,B,_ in L)-p(i,j))==0 for i in range(3) for j in range(3))
    c=all(sp.simplify(lie(A,B)[i]-k*A[i])==0 for A,B,k in L for i in range(3))
    com=all(all(e==0 for e in lie(P,Q)) for a in range(len(L)) for b in range(len(L)) if a!=b for P in L[a][:2] for Q in L[b][:2])
    print(F,'sum',ok,'[X,Y]=cX',c,'commute',com)
