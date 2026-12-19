# 査読 R-B の独立検算（check_B.py とは別に書いた）
import sympy as sp
x,h,t=sp.symbols('x h t')
ok=True
def chk(name,cond):
    global ok
    print(('OK ' if cond else 'NG ')+name); ok&=bool(cond)
# [1] Td と ch の 4 次まで（r=4 の Chern 根で）
xs=sp.symbols('x1:5'); r=4
e=[sp.Integer(1)]+[sum(sp.prod(c) for c in __import__('itertools').combinations(xs,k)) for k in range(1,5)]
c1,c2,c3,c4=sp.symbols('c1:5')
Q=sp.series(x/(1-sp.exp(-x)),x,0,6).removeO()
chk('Td series coeffs', sp.Poly(Q,x).all_coeffs()[::-1][:5]==[1,sp.Rational(1,2),sp.Rational(1,12),0,sp.Rational(-1,720)])
P=sp.expand(sp.prod(Q.subs(x,xi) for xi in xs))
def part(expr,k):
    return sum(term for term in sp.Add.make_args(expr) if sp.Poly(term,*xs).total_degree()==k)
sub={c1:e[1],c2:e[2],c3:e[3],c4:e[4]}
td=[1,c1/2,(c1**2+c2)/12,c1*c2/24,(-c1**4+4*c1**2*c2+3*c2**2+c1*c3-c4)/720]
for k in range(5):
    chk(f'Td_{k}', sp.expand(part(P,k)-td[k].subs(sub) if k else P.subs({xi:0 for xi in xs})-1)==0)
ch=[r,c1,(c1**2-2*c2)/2,(c1**3-3*c1*c2+3*c3)/6,(c1**4-4*c1**2*c2+4*c1*c3+2*c2**2-4*c4)/24]
for k in range(1,5):
    chk(f'ch_{k}', sp.expand(sum(xi**k for xi in xs)/sp.factorial(k)-ch[k].subs(sub))==0)
# [2] L, Ahat
p1,p2=sp.symbols('p1 p2'); ys=sp.symbols('y1:4')
for name,f,exp4 in [('L',x/sp.tanh(x),(7*p2-p1**2)/45),('Ahat',(x/2)/sp.sinh(x/2),(-4*p2+7*p1**2)/5760)]:
    fs=sp.series(f,x,0,6).removeO()
    Pf=sp.expand(sp.prod(fs.subs(x,y) for y in ys))
    q={p1:sum(y**2 for y in ys),p2:sum(a**2*b**2 for a,b in __import__('itertools').combinations(ys,2))}
    deg4=sum(term for term in sp.Add.make_args(Pf) if sp.Poly(term,*ys).total_degree()==4)
    chk(name+' deg4', sp.expand(deg4-exp4.subs(q))==0)
    deg2=sum(term for term in sp.Add.make_args(Pf) if sp.Poly(term,*ys).total_degree()==2)
    chk(name+' deg2', sp.expand(deg2-(sp.Rational(1,3) if name=='L' else sp.Rational(-1,24))*q[p1])==0)
# [3] int_CP^n Td =1, int_CP^2k L =1, Ahat(CP2)=-1/8
for n in range(1,8):
    chk(f'Td CP^{n}', sp.series((x/(1-sp.exp(-x)))**(n+1),x,0,n+1).removeO().coeff(x,n)==1)
for k in range(1,4):
    chk(f'L CP^{2*k}', sp.series((x/sp.tanh(x))**(2*k+1),x,0,2*k+1).removeO().coeff(x,2*k)==1)
chk('Ahat CP2', sp.series(((x/2)/sp.sinh(x/2))**3,x,0,3).removeO().coeff(x,2)==sp.Rational(-1,8))
# [4] 完全交叉の表
def ci(N,ds):
    n=N-len(ds); g=sp.series((1+x)**(N+1)/sp.prod(1+d*x for d in ds),x,0,n+1).removeO()
    gam=[g.coeff(x,k) for k in range(n+1)]; deg=sp.prod(ds)
    res={'c1':gam[1] if n>=1 else None,'cn':deg*gam[n]}
    if n==2:
        K2=deg*gam[1]**2; e_=deg*gam[2]; res.update(K2=K2,td=sp.Rational(K2+e_,12),bn=e_-2)
    if n==1: res.update(td=sp.Rational(deg*gam[1],2))
    if n==3: res.update(td=sp.Rational(deg*gam[1]*gam[2],24),bn=4-deg*gam[3])
    return res
tab=[(2,[4],dict(c1=-1,cn=-4,td=-2)),(3,[1],dict(c1=3,cn=3,K2=9,td=1,bn=1)),(3,[2],dict(c1=2,cn=4,K2=8,td=1,bn=2)),
     (3,[3],dict(c1=1,cn=9,K2=3,td=1,bn=7)),(3,[4],dict(c1=0,cn=24,K2=0,td=2,bn=22)),(3,[5],dict(c1=-1,cn=55,K2=5,td=5,bn=53)),
     (4,[2,2],dict(c1=1,cn=8,K2=4,td=1,bn=6)),(4,[2,3],dict(c1=0,cn=24,K2=0,td=2,bn=22)),(5,[2,2,2],dict(c1=0,cn=24,K2=0,td=2,bn=22)),
     (4,[5],dict(c1=0,cn=-200,td=0,bn=204))]
for N,ds,exp in tab:
    got=ci(N,ds); chk(f'CI {N},{ds}', all(got[k]==v for k,v in exp.items()))
for d in range(1,8):  # 平面曲線 b1=(d-1)(d-2)
    chk(f'plane curve d={d}', 2-ci(2,[d])['cn']==(d-1)*(d-2))
g5=sp.series((1+x)**5/(1+5*x),x,0,4).removeO()
chk('quintic c', sp.expand(g5-(1+10*x**2-40*x**3))==0)
for d in range(1,7):
    K2=d*(4-d)**2; e_=d*(d**2-4*d+6); chk(f'L surf d={d}', sp.Rational(K2-2*e_,3)==-sp.Rational(d*(d**2-4),3))
# [5] 模型 c_r の r=1,2 を独立に：F=dA+A∧A を外積代数で
print('ALL OK' if ok else 'SOME NG')
