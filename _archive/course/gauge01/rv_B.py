# R-B independent checks for partB.tex / solB.tex (gauge01).  Run: python3 -W ignore rv_B.py
import sympy as sp
from fractions import Fraction
import random, itertools

X = sp.symbols('x1:5', real=True)
Y = sp.symbols('y1:5', real=True)
ok = []
def check(name, cond):
    ok.append((name, bool(cond)))
    print(('OK  ' if cond else 'FAIL') + ' ' + name)

# ---------- quaternions as 4-tuples ----------
def qm(p, q):
    a1,b1,c1,d1 = p; a2,b2,c2,d2 = q
    return (a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2,
            a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2)
def qc(p): return (p[0],-p[1],-p[2],-p[3])
def qadd(*ps): return tuple(sum(c) for c in zip(*ps))
def qs(s,p): return tuple(s*c for c in p)
def qn2(p): return sum(c**2 for c in p)
def qinv(p): n=qn2(p); return tuple(c/n for c in qc(p))
def qim(p): return (0,p[1],p[2],p[3])
E = [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
xq = tuple(X); yq = tuple(Y)

def curv(A, V):
    """A: list of 4 quaternion components (coefficients of dV_a). returns dict F[(a,b)] a<b"""
    F = {}
    for a in range(4):
        for b in range(a+1,4):
            t = qadd(tuple(sp.diff(A[b][c],V[a]) - sp.diff(A[a][c],V[b]) for c in range(4)),
                     qm(A[a],A[b]), qs(-1,qm(A[b],A[a])))
            F[(a,b)] = t
    return F
def plus(F):  # <F, omega_m^+> components
    return [qadd(F[(0,1)],F[(2,3)]), qadd(F[(0,2)],qs(-1,F[(1,3)])), qadd(F[(0,3)],F[(1,2)])]
def minus(F):
    return [qadd(F[(0,1)],qs(-1,F[(2,3)])), qadd(F[(0,2)],F[(1,3)]), qadd(F[(0,3)],qs(-1,F[(1,2)]))]
def oneform(coef_left, V):
    # form  sum_a  coef_left(a)   (already quaternion coefficient of dV_a)
    return [coef_left(a) for a in range(4)]
def simpq(p): return tuple(sp.simplify(c) for c in p)
def iszero(p): return all(sp.simplify(c)==0 for c in p)

# ---------- 1. dxbar^dx decomposition ----------
F1 = {}
for a in range(4):
    for b in range(a+1,4):
        F1[(a,b)] = qadd(qm(qc(E[a]),E[b]), qs(-1,qm(qc(E[b]),E[a])))
check('dxbar^dx is ASD', all(iszero(c) for c in plus(F1)))
check('dxbar^dx = 2(i w1- + j w2- + k w3-)', [simpq(c) for c in minus(F1)] == [(0,4,0,0),(0,0,4,0),(0,0,0,4)])
# (minus(F) gives <F,omega_m^->/... with |omega|^2=2:  coefficient 2*u_m*2 = 4 u_m)
F2 = {}
for a in range(4):
    for b in range(a+1,4):
        F2[(a,b)] = qadd(qm(E[a],qc(E[b])), qs(-1,qm(E[b],qc(E[a]))))
check('dx^dxbar is SD', all(iszero(c) for c in minus(F2)))
check('|dxbar^dx|^2 = 48', sum(2*qn2(F1[k]) for k in F1) == 48)

# ---------- 2. BPST with general a, lambda ----------
lam = sp.Symbol('lam', positive=True)
a = sp.symbols('a1:5', real=True); aq = tuple(a)
u = qadd(xq, qs(-1,aq)); D = lam**2 + qn2(u)
A = [qs(1/D, qim(qm(qc(u),E[c]))) for c in range(4)]
F = curv(A, X)
check('BPST(a,lam) ASD', all(iszero(c) for c in plus(F)))
check('F = lam^2 dxbar^dx / D^2', all(iszero(qadd(F[k], qs(-lam**2/D**2, F1[k]))) for k in F))
r = sp.Symbol('r', positive=True)
I = sp.integrate(2*sp.pi**2*r**3*48*lam**4/(lam**2+r**2)**4, (r,0,sp.oo))
check('YM(A_{a,lam}) = 8 pi^2', sp.simplify(I-8*sp.pi**2)==0)

# ---------- 3. A_infty closed form at y ----------
def pull_to_y(Acomp):
    # x = y^{-1};  A = sum A_a dx_a  ->  sum_b (sum_a A_a dx_a/dy_b) dy_b
    xs = qinv(yq)
    sub = {X[i]: xs[i] for i in range(4)}
    Ay = []
    for b in range(4):
        s = (0,0,0,0)
        for aa in range(4):
            s = qadd(s, qs(sp.diff(xs[aa], Y[b]), tuple(c.subs(sub) for c in Acomp[aa])))
        Ay.append(s)
    return Ay
avals = {a[0]:sp.Rational(1,3), a[1]:-1, a[2]:sp.Rational(2,5), a[3]:sp.Rational(1,2)}
lv = sp.Rational(3,2)
Anum = [tuple(c.subs(avals).subs(lam,lv) for c in A[i]) for i in range(4)]
Ay = pull_to_y(Anum)
hq = qs(1/sp.sqrt(qn2(yq)), yq)            # h = xbar/|x| = y/|y|
hinv = qc(hq)
dh = [tuple(sp.diff(c,Y[b]) for c in hq) for b in range(4)]
Ainf = [qadd(qm(qm(hinv,Ay[b]),hq), qm(hinv,dh[b])) for b in range(4)]
aqn = tuple(avals[s] for s in a); cc = lv**2 + qn2(aqn)
den = lv**2*qn2(yq) + qn2(qadd((1,0,0,0), qs(-1,qm(yq,aqn))))
claim = [qs(1/den, qim(qm(qadd(qs(cc,qc(yq)), qs(-1,aqn)), E[b]))) for b in range(4)]
good = True
for _ in range(3):
    pt = {Y[i]: sp.Rational(random.randint(-9,9),7) for i in range(4)}
    for b in range(4):
        for c in range(4):
            if sp.nsimplify(sp.N((Ainf[b][c]-claim[b][c]).subs(pt),30)) != 0 and abs(sp.N((Ainf[b][c]-claim[b][c]).subs(pt),30))>1e-25:
                good = False
check('A_infty = Im((c ybar - a)dy)/(lam^2|y|^2+|1-ya|^2)', good)

# ---------- 4. 't Hooft lemma for general phi ----------
phi = sp.Function('phi')(*X)
grad = tuple(sp.diff(phi, X[i]) for i in range(4))   # nabla phi = sum e_a d_a phi
Aphi = [qs(1/(2*phi), qim(qm(E[c], qc(grad)))) for c in range(4)]
Fp = curv(Aphi, X)
box = sum(sp.diff(phi, X[i], 2) for i in range(4))
U = [(0,1,0,0),(0,0,1,0),(0,0,0,1)]
check("'t Hooft: <F,w_m^+> = (box phi/2phi) u_m",
      all(iszero(qadd(plus(Fp)[m], qs(-box/(2*phi), U[m]))) for m in range(3)))

# ---------- 5. 't Hooft k=1 = singular gauge of BPST ----------
l1 = sp.Rational(2,3); a1q=(sp.Rational(1,2),0,-1,sp.Rational(1,4))
ph1 = 1 + l1**2/qn2(qadd(xq,qs(-1,a1q)))
g1 = tuple(sp.diff(ph1,X[i]) for i in range(4))
A1 = [qs(1/(2*ph1), qim(qm(E[c], qc(g1)))) for c in range(4)]
uu = qadd(xq,qs(-1,a1q)); gq = qs(1/sp.sqrt(qn2(uu)), uu); gi = qc(gq)
B1 = [qs(1/(l1**2+qn2(uu)), qim(qm(qc(uu),E[c]))) for c in range(4)]
rhs = [qadd(qm(qm(gq,B1[c]),gi), qm(gq, tuple(sp.diff(t,X[c]) for t in gi))) for c in range(4)]
good=True
pt = {X[0]:sp.Rational(3,7),X[1]:sp.Rational(-2,5),X[2]:sp.Rational(1,3),X[3]:2}
for c in range(4):
    for t in range(4):
        if abs(sp.N((A1[c][t]-rhs[c][t]).subs(pt),30))>1e-25: good=False
check("'t Hooft k=1: A_phi = g A g^-1 + g d(g^-1)", good)

# ---------- 6. removal identity and infinity ----------
tau = sp.Function('tau')(*Y)
psi = 1 + qn2(yq)*tau
gp = tuple(sp.diff(psi,Y[i]) for i in range(4))
gq = qs(1/sp.sqrt(qn2(yq)), yq); gi = qc(gq)
gt = tuple(sp.diff(tau,Y[i]) for i in range(4))
ok6 = True
for c in range(4):
    lhs = qm(qm(gi, qs(1/(2*psi), qim(qm(E[c],qc(gp))))), gq)
    rr = qs(1/(2*psi), qim(qadd(qs(2*tau, qm(qc(yq),E[c])), qm(qm(qm(qc(yq),E[c]),qc(gt)),yq))))
    if not iszero(qadd(lhs, qs(-1,rr))): ok6=False
check('removal identity (B:eq:removal)', ok6)

# 't Hooft at infinity, k=2 numeric: A_phi (pulled back to y) = g^{-1} A_{psi_inf} g
lams = [sp.Rational(1,2), sp.Rational(3,4)]; As_ = [(1,0,0,0),(0,sp.Rational(1,3),-1,0)]
phk = 1 + sum(l**2/qn2(qadd(xq,qs(-1,aa))) for l,aa in zip(lams,As_))
gk = tuple(sp.diff(phk,X[i]) for i in range(4))
Ak = [qs(1/(2*phk), qim(qm(E[c],qc(gk)))) for c in range(4)]
Aky = pull_to_y(Ak)
psinf = 1 + qn2(yq)*sum(l**2/qn2(qadd((1,0,0,0),qs(-1,qm(yq,aa)))) for l,aa in zip(lams,As_))
gpi = tuple(sp.diff(psinf,Y[i]) for i in range(4))
good=True
pt = {Y[0]:sp.Rational(1,5),Y[1]:sp.Rational(-2,7),Y[2]:sp.Rational(1,9),Y[3]:sp.Rational(3,11)}
for c in range(4):
    rr = qm(qm(gi, qs(1/(2*psinf), qim(qm(E[c],qc(gpi))))), gq)
    for t in range(4):
        if abs(sp.N((Aky[c][t]-rr[t]).subs(pt),30))>1e-25: good=False
check("'t Hooft at infinity: A_phi = g^-1 A_psi g in y", good)
check('phi(y^-1) = psi_inf', abs(sp.N((phk.subs({X[i]:qinv(yq)[i] for i in range(4)})-psinf).subs(pt),30))<1e-25)

# ---------- 7. kappa = (1/3) int_{S^3} tr((h^-1 dh)^3) = 8 pi^2,  h = ybar ----------
# at y=1, theta(v) = -v for v in Im H;  tr(theta^3)(i,j,k) = sum sgn tr rho(theta theta theta), tr rho(q)=2Re q
tot = 0
for perm in itertools.permutations(range(3)):
    sgn = sp.combinatorics.Permutation(list(perm)).signature()
    p = qm(qm(qs(-1,U[perm[0]]), qs(-1,U[perm[1]])), qs(-1,U[perm[2]]))
    tot += sgn*2*p[0]
check('tr((h^-1dh)^3)(i,j,k) = 12 at y=1', tot == 12)
check('kappa = 12*2pi^2/3 = 8pi^2', sp.simplify(12*2*sp.pi**2/3 - 8*sp.pi**2)==0)

# ---------- 8. ADHM ----------
def qmat_mul(A_, B_):
    n, m, p = len(A_), len(B_), len(B_[0])
    return [[qadd(*[qm(A_[i][l],B_[l][j]) for l in range(m)]) for j in range(p)] for i in range(n)]
def qmat_star(A_): return [[qc(A_[i][j]) for i in range(len(A_))] for j in range(len(A_[0]))]
def qmat_rmul(A_, q): return [[qm(A_[i][j],q) for j in range(len(A_[0]))] for i in range(len(A_))]
def qmat_add(A_,B_,s=1): return [[qadd(A_[i][j], qs(s,B_[i][j])) for j in range(len(A_[0]))] for i in range(len(A_))]
z=(0,0,0,0); one=(1,0,0,0)
# k=2 't Hooft-type data (B_adhm(c))
M = [[(lams[0],0,0,0),(lams[1],0,0,0)], [qs(-1,qc(As_[0])), z], [z, qs(-1,qc(As_[1]))]]
N = [[z,z],[qs(-1,one),z],[z,qs(-1,one)]]
Dx = qmat_add(M, qmat_rmul(N, qc(xq)), -1)
DD = qmat_mul(qmat_star(Dx), Dx)
check('ADHM (A1): Delta^*Delta real', all(all(sp.simplify(c)==0 for c in DD[i][j][1:]) for i in range(2) for j in range(2)))
w = [[one],[qs(-lams[0], qinv(qadd(xq,qs(-1,As_[0]))))],[qs(-lams[1], qinv(qadd(xq,qs(-1,As_[1]))))]]
Dw = qmat_mul(qmat_star(Dx), w)
check('ADHM: Delta^* w = 0', all(iszero(Dw[i][0]) for i in range(2)))
wn = sum(qn2(w[i][0]) for i in range(3))
check('|w|^2 = phi', sp.simplify(wn - phk)==0)
Aw = [qs(1/wn, qim(qadd(*[qm(qc(w[i][0]), tuple(sp.diff(t,X[c]) for t in w[i][0])) for i in range(3)]))) for c in range(4)]
check('ADHM connection = A_phi (k=2)', all(iszero(qadd(Aw[c], qs(-1,Ak[c]))) for c in range(4)))
# rotate by Q in Sp(3) (a product of unit quaternion diagonal and a real rotation) and R in GL(2,R)
th = sp.Rational(3,5); co, si = sp.Rational(4,5), sp.Rational(3,5)
Qrot = [[(co,0,0,0),(-si,0,0,0),z],[(si,0,0,0),(co,0,0,0),z],[z,z,one]]
qq = qs(sp.Rational(1,3),(1,2,2,0)); Qd = [[qq,z,z],[z,one,z],[z,z,qc(qq)]]
Q = qmat_mul(Qrot,Qd)
Rinv = [[(2,0,0,0),(1,0,0,0)],[(1,0,0,0),(1,0,0,0)]]
M2 = qmat_mul(qmat_mul(Q,M),Rinv); N2 = qmat_mul(qmat_mul(Q,N),Rinv)
D2 = qmat_add(M2, qmat_rmul(N2, qc(xq)), -1)
DD2 = qmat_mul(qmat_star(D2), D2)
check('(QMR^-1,QNR^-1) still (A1)', all(all(sp.simplify(c)==0 for c in DD2[i][j][1:]) for i in range(2) for j in range(2)))
# generic F formula + ASD:  F = v^* N f dxbar^dx N^* v  -> components p_i^bar f_ij (dxbar^dx) p_j is ASD (lemma) : check via curvature of A_w
Fw = curv(Ak, X)
check("k=2 't Hooft/ADHM curvature ASD", all(iszero(c) for c in plus(Fw)))
# Delta(y^-1) ybar = M ybar - N
lhs = qmat_rmul(qmat_add(M, qmat_rmul(N, qc(qinv(yq))), -1), qc(yq))
rhs = qmat_add(qmat_rmul(M,qc(yq)), N, -1)
check('Delta(y^-1) ybar = M ybar - N', all(iszero(qadd(lhs[i][j],qs(-1,rhs[i][j]))) for i in range(3) for j in range(2)))
# L glued by s_inf = s_0 ybar : normalized ybar/|y| = x/|x| = u, so s_0 = s_inf u^{-1}, c2 = deg(u^-1) = -1  (A:thm:clutch)
# ---------- 9. energy of k=2 't Hooft: 16 pi^2 via |F|^2 = -1/2 box^2 log phi (independent of CS argument) ----------
Fk = Fw
dens = sum(2*qn2(Fk[k]) for k in Fk)   # |F|^2 with <,> = 2Re(a bbar)
lp = sp.log(phk)
bil = sum(sp.diff(sum(sp.diff(lp,X[i],2) for i in range(4)), X[j], 2) for j in range(4))
pt = {X[0]:sp.Rational(1,3),X[1]:sp.Rational(2,7),X[2]:sp.Rational(-1,5),X[3]:sp.Rational(1,2)}
check('k=2: |F|^2 = -1/2 box^2 log phi at a point', abs(sp.N((dens + bil/2).subs(pt),30))<1e-20)

# ---------- 10. problems ----------
rr_, t_ = sp.symbols('rr t_', positive=True)
Ir = sp.integrate(2*sp.pi**2*r**3*48*lam**4/(lam**2+r**2)**4, (r,0,rr_))
tt = lam**2/(lam**2+rr_**2)
check('B_scale(a): 8pi^2(1-3t^2+2t^3)', sp.simplify(Ir - 8*sp.pi**2*(1-3*tt**2+2*tt**3))==0)
check('CP^2: int omega_FS^2 = 1', sp.simplify(2/sp.pi**2*2*sp.pi**2*sp.integrate(r**3/(1+r**2)**3,(r,0,sp.oo)) - 1)==0)
# B_adhm(a): Delta^* w = 0 with hint w, a=-qbar, lambda=|p|
p_ = (sp.Rational(1,2),1,0,-1); q_ = (2,0,sp.Rational(1,3),1)
pb = qc(p_)
wa = [qs(-1, qm(qm(qinv(pb), qadd(xq, qc(q_))), pb)), pb]
Da = [p_, qadd(q_, qc(xq))]
check('B_adhm(a) hint: Delta^* w = 0', iszero(qadd(qm(qc(Da[0]),wa[0]), qm(qc(Da[1]),wa[1]))))
Awa = [qs(1/(qn2(wa[0])+qn2(wa[1])), qim(qadd(qm(qc(wa[0]),tuple(sp.diff(t,X[c]) for t in wa[0])), qm(qc(wa[1]),tuple(sp.diff(t,X[c]) for t in wa[1]))))) for c in range(4)]
uu_ = qs(1/sp.sqrt(qn2(pb)), pb); aa_ = qs(-1,qc(q_)); ll = sp.sqrt(qn2(p_))
ua = qadd(xq, qs(-1,aa_))
Aab = [qs(1/(ll**2+qn2(ua)), qim(qm(qc(ua),E[c]))) for c in range(4)]
check('B_adhm(a): A = u^-1 A_{a,lam} u', all(iszero(qadd(Awa[c], qs(-1, qm(qm(qc(uu_),Aab[c]),uu_)))) for c in range(4)))
# Kahler: Lambda_omega(dz_j^dzbar_j) = -2i, Bogomolny sign
print()
print('%d/%d OK' % (sum(o for _,o in ok), len(ok)))
