# 査読 R-C の検算（partC.tex・solC.tex）
import itertools, sympy as sp
from fractions import Fraction
from math import comb, factorial
x,h,k,y,a,b = sp.symbols('x h k y a b')
ok=True
def chk(name,cond):
    global ok
    print(('OK  ' if cond else 'NG  ')+name); ok=ok and bool(cond)
Q=x/(1-sp.exp(-x))
def P(n,kk):
    r=Fraction(1)
    for j in range(1,n+1): r*= Fraction(kk+j)
    return r/factorial(n)
def coeff(expr,var,n):
    return sp.series(expr,var,0,n+1).removeO().coeff(var,n)
# [1] Q(-x)=e^{-x}Q(x), e^{-x/2}Q even
chk('[1] Q(-x)=e^{-x}Q(x)', sp.simplify(Q.subs(x,-x)-sp.exp(-x)*Q)==0)
R=sp.exp(-x/2)*Q
chk('[1] e^{-x/2}Q even', sp.simplify(R.subs(x,-x)-R)==0)
# [2] HRR on CP^n: coefficient of h^n in e^{kh}Q(h)^{n+1} = P_n(k)
good=True
for n in range(0,6):
    ser=sp.series(Q.subs(x,h)**(n+1),h,0,n+1).removeO()
    for kk in range(-9,6):
        c=coeff(sp.exp(kk*h)*ser,h,n)
        if sp.Rational(P(n,kk).numerator,P(n,kk).denominator)!=c: good=False; print(n,kk,c,P(n,kk))
chk('[2] int_{CP^n} e^{kh}Td = P_n(k), n<=5, -9<=k<=5',good)
# [3] cohomology table: h0 - (-1)^n... chi = h0 + (-1)^n hn
good=True
for n in range(1,6):
    for kk in range(-12,6):
        h0=comb(n+kk,n) if kk>=0 else 0
        cnt=sum(1 for m in itertools.product(range(kk-1,0),repeat=n+1) if sum(m)==kk) if kk<=-n-1 else 0
        hn=comb(-kk-1,n) if kk<=-n-1 else 0
        if cnt!=hn: good=False
        if h0+(-1)**n*hn!=P(n,kk): good=False
        if P(n,-n-1-kk)!=(-1)**n*P(n,kk): good=False
chk('[3] h^n count, chi=P_n(k), P_n(-n-1-k)=(-1)^n P_n(k)',good)
# [4] simplicial complexes C_N: cohomology and homotopy
def sgn(i,J): return (-1)**sum(1 for j in J if j<i)
good=True
for n in range(1,5):
    full=frozenset(range(n+1))
    for r in range(0,n+2):
        for N in itertools.combinations(range(n+1),r):
            N=frozenset(N)
            basis={p:[frozenset(I) for I in itertools.combinations(range(n+1),p+1) if N<=frozenset(I)] for p in range(0,n+1)}
            def D(p):
                rows=basis.get(p+1,[]); cols=basis[p]
                M=sp.zeros(len(rows),len(cols))
                for ci,J in enumerate(cols):
                    for i in range(n+1):
                        if i not in J:
                            I=J|{i}
                            if I in rows: M[rows.index(I),ci]+=sgn(i,J)
                return M
            dims=[]
            for p in range(0,n+1):
                dp=D(p); dm=D(p-1) if p>=1 else None
                ker=len(basis[p])-(dp.rank() if dp.shape[0]>0 and dp.shape[1]>0 else 0)
                im=(dm.rank() if dm is not None and dm.shape[0]>0 and dm.shape[1]>0 else 0)
                dims.append(ker-im)
            exp=[0]*(n+1)
            if len(N)==0: exp[0]=1
            if N==full: exp[n]=1
            if dims!=exp: good=False; print('C_N',n,N,dims)
            # homotopy
            if N!=full:
                t=min(full-N)
                for p in range(1 if len(N)==0 else 0,n+1):
                    # (hc)_J = sgn(t,J) c_{J∪t}: matrix from degree p to p-1
                    if p==0: continue
                    rows=basis[p-1]; cols=basis[p]
                    H=sp.zeros(len(rows),len(cols))
                    for ri,J in enumerate(rows):
                        if t not in J: H[ri,cols.index(J|{t})]=sgn(t,J)
                    Hn=sp.zeros(len(cols),len(basis.get(p+1,[]))) if p+1<=n else None
                    if p+1<=n:
                        rows2=basis[p]; cols2=basis[p+1]
                        Hn=sp.zeros(len(rows2),len(cols2))
                        for ri,J in enumerate(rows2):
                            if t not in J: Hn[ri,cols2.index(J|{t})]=sgn(t,J)
                    left=D(p-1)*H
                    right=(Hn*D(p)) if p+1<=n and len(basis[p+1])>0 else sp.zeros(len(cols),len(cols))
                    if left+right!=sp.eye(len(cols)): good=False; print('htpy',n,N,p)
chk('[4] C_N cohomology and dh+hd=id (n<=4)',good)
# [5] complete intersections
def ci_lhs(N,ds,kk):
    s=Fraction(0)
    for r in range(len(ds)+1):
        for I in itertools.combinations(ds,r): s+=(-1)**r*P(N,kk-sum(I))
    return s
def ci_rhs(N,ds,kk):
    e=sp.exp(kk*h)*Q.subs(x,h)**(N+1)
    for d in ds: e*= (1-sp.exp(-d*h))
    return coeff(e,h,N)
good=True
for N,ds in [(2,[3]),(2,[4]),(3,[4]),(3,[2]),(3,[3]),(3,[2,2]),(3,[2,3]),(4,[2,2]),(5,[3,3])]:
    for kk in range(-4,4):
        l=ci_lhs(N,ds,kk); r=ci_rhs(N,ds,kk)
        if sp.Rational(l.numerator,l.denominator)!=r: good=False; print(N,ds,kk,l,r)
chk('[5] Koszul sum = int e^{kh}Td(CP^N)prod(1-e^{-dh})',good)
kk_=sp.Symbol('kk')
def Pn(n,t):
    return sp.prod([t+j for j in range(1,n+1)])/sp.factorial(n)
d=sp.Symbol('d')
chk('[5] plane curve chi=dk-d(d-3)/2', sp.expand(Pn(2,k)-Pn(2,k-d)-(d*k-d*(d-3)/2))==0)
chk('[5] surface chi(O)=1+binom(d-1,3)', sp.expand(Pn(3,0)-Pn(3,-d)-(1+(d-1)*(d-2)*(d-3)/6))==0)
chk('[5] K3 2k^2+2', sp.expand(Pn(3,k)-Pn(3,k-4)-(2*k**2+2))==0)
chk('[5] quadric (k+1)^2', sp.expand(Pn(3,k)-Pn(3,k-2)-(k+1)**2)==0)
chk('[5] cubic 3k(k+1)/2+1', sp.expand(Pn(3,k)-Pn(3,k-3)-(sp.Rational(3,2)*k*(k+1)+1))==0)
# leading coeff of chi(O_X(k)) = prod d / n!
chk('[5] leading coeff (N=5,(3,3))', sp.Poly(sp.expand(sum((-1)**r*sp.prod([1]) * Pn(5,k-sum(I)) for r in range(3) for I in itertools.combinations([3,3],r))),k).LC()==sp.Rational(9,6))
# [6] C_ci
D3=lambda bb: sp.expand(Pn(3,k)-Pn(3,k-bb))
chk('[6] P_3 expansion', sp.expand(Pn(3,k)-(k**3+6*k**2+11*k+6)/6)==0)
chk('[6] Delta_b P_3', sp.expand(D3(b)-(3*b*k**2-3*b**2*k+b**3+12*b*k-6*b**2+11*b)/6)==0)
DD=sp.expand(D3(b)-D3(b).subs(k,k-a))
chk('[6] Delta_a Delta_b P_3 = ab(k-(a+b-4)/2)', sp.expand(DD-a*b*(k-(a+b-4)/2))==0)
chk('[6] middle step of Delta_aDelta_b', sp.expand(DD-(3*b*(2*a*k-a**2)-3*a*b**2+12*a*b)/6)==0)
chk('[6] quadric via Delta_2', sp.expand(D3(2)-(6*k**2-12*k+8+24*k-24+22)/6)==0)
# [7] Todd char & L
qs=sp.symbols('q1:5'); Qt=1+sum(qs[i]*x**(i+1) for i in range(4))
sol=sp.solve([coeff(Qt**(n+1),x,n)-1 for n in range(1,4)],qs[:3],dict=True)
chk('[7] q1,q2,q3 = 1/2,1/12,0', sol==[{qs[0]:sp.Rational(1,2),qs[1]:sp.Rational(1,12),qs[2]:0}])
chk('[7] Todd series', sp.expand(sp.series(Q,x,0,6).removeO()-(1+x/2+x**2/12-x**4/720))==0)
L=x/sp.tanh(x)
chk('[7] x/tanh x series', sp.expand(sp.series(L,x,0,6).removeO()-(1+x**2/3-x**4/45))==0)
chk('[7] int_{CP^n} (h/tanh h)^{n+1} = 1 (n even), 0 (odd)', all(coeff(L**(n+1),x,n)==(1 if n%2==0 else 0) for n in range(1,8)))
# [8] C_tangent
chk('[8] (n+1)P_n(1)-P_n(0)=n^2+2n', all((n+1)*P(n,1)-P(n,0)==n*n+2*n for n in range(1,8)))
# [9] figure points
pts=[(m1,m2) for m1 in range(-5,4) for m2 in range(-5,4) if m1<=-1 and m2<=-1 and -5-m1-m2<=-1]
chk('[9] fig k=-5 points', sorted(pts)==sorted([(-1,-1),(-1,-2),(-2,-1),(-1,-3),(-2,-2),(-3,-1)]))
# [10] restriction example: coefficient identity
chk('[10] int_{CP^n} e^{kh}(1-e^{-h})Q^{n+1} = P_{n-1}(k)', all(coeff(sp.exp(kk*h)*(1-sp.exp(-h))*Q.subs(x,h)**(n+1),h,n)==sp.Rational(P(n-1,kk).numerator,P(n-1,kk).denominator) for n in range(1,5) for kk in range(-6,4)))
# [11] quadric surface chi(O(a,b))
h1,h2=sp.symbols('h1 h2')
expr=sp.expand((1+a*h1)*(1+b*h2)*(1+h1)*(1+h2))
chk('[11] int (1+ah1)(1+bh2)(1+h1)(1+h2) = (a+1)(b+1)', sp.expand(expr.coeff(h1,1).coeff(h2,1)-(a+1)*(b+1))==0)
chk('[11] Q(2h) mod h^2 = 1+h', sp.series(Q.subs(x,2*h),h,0,2).removeO()==1+h)
print('ALL OK' if ok else 'SOME NG')
