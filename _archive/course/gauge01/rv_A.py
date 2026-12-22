# R-A independent checks for front/partA/solA (gauge theory vol.1, §1-§2).
# run: python3 -I rv_A.py
import itertools
import sympy as sp
import sympy.combinatorics

OK = []
def check(name, cond):
    assert cond, name
    OK.append(name)
    print("OK:", name)

I2 = sp.eye(2)
def rho(x1, x2, x3, x4):
    a = x1 + sp.I*x2; b = x3 - sp.I*x4
    return sp.Matrix([[a, -sp.conjugate(b)], [b, sp.conjugate(a)]])
Ri, Rj, Rk = rho(0,1,0,0), rho(0,0,1,0), rho(0,0,0,1)

# ---- quaternion lemma
check("rho(i)rho(j)=rho(k)", Ri*Rj == Rk)
check("rho(j)rho(k)=rho(i), rho(k)rho(i)=rho(j)", Rj*Rk == Ri and Rk*Ri == Rj)
check("rho(i)^2=-I", Ri*Ri == -I2 and Rj*Rj == -I2 and Rk*Rk == -I2)
check("|i|^2=2 with -tr", -(Ri*Ri).trace() == 2)
# Omega_1(i,j,k) = sum sgn tr(e e e) = -12
E = [Ri, Rj, Rk]
tot = 0
for p in itertools.permutations(range(3)):
    sgn = sp.combinatorics.Permutation(list(p)).signature()
    tot += sgn*(E[p[0]]*E[p[1]]*E[p[2]]).trace()
check("Omega_1(i,j,k)=-12", sp.simplify(tot) == -12)
# tr(ad X ad Y) = 4 tr(XY) on su(2)
def ad(X):
    M = sp.zeros(3, 3)
    for c, B in enumerate(E):
        Z = X*B - B*X
        # coordinates in basis E: <Z,E_a>/2
        for r, Ea in enumerate(E):
            M[r, c] = sp.simplify(-(Z*Ea).trace()/2)
    return M
for X in E:
    for Y in E:
        assert sp.simplify((ad(X)*ad(Y)).trace() - 4*(X*Y).trace()) == 0
check("tr(adX adY)=4tr(XY)", True)

# ---- exterior algebra of matrix-valued forms on R^n
class Form:
    def __init__(self, n, terms=None):
        self.n = n; self.t = terms or {}
    def __add__(self, o):
        t = dict(self.t)
        for k, v in o.t.items():
            t[k] = t[k] + v if k in t else v
        return Form(self.n, t)
    def __neg__(self): return Form(self.n, {k: -v for k, v in self.t.items()})
    def __sub__(self, o): return self + (-o)
    def scale(self, s): return Form(self.n, {k: s*v for k, v in self.t.items()})
    def lmul(self, M): return Form(self.n, {k: M*v for k, v in self.t.items()})
    def rmul(self, M): return Form(self.n, {k: v*M for k, v in self.t.items()})
def wedge(a, b):
    t = {}
    for ka, va in a.t.items():
        for kb, vb in b.t.items():
            if set(ka) & set(kb): continue
            idx = ka + kb
            perm = sorted(range(len(idx)), key=lambda i: idx[i])
            sgn = sp.combinatorics.Permutation(perm).signature()
            key = tuple(sorted(idx))
            val = sgn*(va*vb)
            t[key] = t[key] + val if key in t else val
    return Form(a.n, t)
def dform(a, X):
    t = {}
    for k, v in a.t.items():
        for i in range(a.n):
            if i in k: continue
            idx = (i,) + k
            perm = sorted(range(len(idx)), key=lambda j: idx[j])
            sgn = sp.combinatorics.Permutation(perm).signature()
            key = tuple(sorted(idx))
            val = sgn*v.applyfunc(lambda e: sp.diff(e, X[i]))
            t[key] = t[key] + val if key in t else val
    return Form(a.n, t)
def tr(a): return Form(a.n, {k: sp.Matrix([[v.trace()]]) for k, v in a.t.items()})
def coeff(a, key, subs):
    v = a.t.get(key)
    if v is None: return 0
    return sp.nsimplify(sp.simplify(v.subs(subs)[0, 0]))
def zero(a, subs):
    return all(sp.simplify(v.subs(subs)) == sp.zeros(*v.shape) for v in a.t.values())

# ---- CS gauge formula & product formula (algebraic identities; test with GL(2) g, gl(2) A on R^3)
X = sp.symbols('x1:4')
x1, x2, x3 = X
def mat1form(entries):
    return Form(3, {(i,): sp.Matrix(2, 2, entries[i]) for i in range(3)})
A = mat1form([[x2, 1+x3, x1*x3, -x2], [x3**2, x1, 2, x1*x2], [1, x2*x3, x1, x3]])
g = sp.Matrix([[1+x1**2, x2], [x3, 2+x1*x2]])
h = sp.Matrix([[2+x3, x1*x2], [x1, 1+x2**2]])
def dfun(M):  # 1-form dM
    return Form(3, {(i,): M.applyfunc(lambda e: sp.diff(e, X[i])) for i in range(3)})
gi = g.inv()
theta = dfun(g).lmul(gi)
gA = A.lmul(gi).rmul(g) + theta
def CS(B):
    return tr(wedge(B, dform(B, X)) + wedge(B, wedge(B, B)).scale(sp.Rational(2, 3)))
pt = {x1: sp.Rational(1, 3), x2: sp.Rational(-2, 5), x3: sp.Rational(3, 7)}
lhs = CS(gA)
rhs = CS(A) - tr(wedge(theta, wedge(theta, theta))).scale(sp.Rational(1, 3)) \
      + dform(tr(wedge(A, dfun(g).rmul(gi))), X)
check("CS(g.A)=CS(A)-1/3 tr th^3 + d tr(A dg g^-1)", zero(lhs - rhs, pt))
F = dform(A, X) + wedge(A, A)
# dCS = tr F^2 needs 4 dims; test on R^4
X4 = sp.symbols('y1:5')
A4 = Form(4, {(i,): sp.Matrix(2, 2, [X4[i]*X4[(i+1) % 4], X4[(i+2) % 4], 1+X4[i]**2, X4[(i+3) % 4]*X4[i]]) for i in range(4)})
F4 = dform(A4, X4) + wedge(A4, A4)
CS4 = tr(wedge(A4, dform(A4, X4)) + wedge(A4, wedge(A4, A4)).scale(sp.Rational(2, 3)))
pt4 = {X4[0]: sp.Rational(1, 2), X4[1]: sp.Rational(-1, 3), X4[2]: 2, X4[3]: sp.Rational(5, 7)}
check("dCS = tr(F^F)", zero(dform(CS4, X4) - tr(wedge(F4, F4)), pt4))
# product formula
gh = g*h
th_gh = dfun(gh).lmul(gh.inv())
th_h = dfun(h).lmul(h.inv())
b = dfun(h).rmul(h.inv())
cube = lambda t: tr(wedge(t, wedge(t, t)))
check("product formula", zero(cube(th_gh) - cube(theta) - cube(th_h) + dform(tr(wedge(theta, b)), X).scale(3), pt))
th_ginv = dfun(gi).lmul(g)  # g d(g^{-1})
check("tr (g d g^-1)^3 = - tr th^3", zero(cube(th_ginv) + cube(theta), pt))

# ---- degree formula: on R^4\0, tr((rho^-1 d rho)^3) = -12 * iota_x vol / |x|^4  (pullback of omega_3 by x/|x|)
Y = sp.symbols('z1:5', real=True)
R = rho(*Y)
Rinv = R.adjugate()/R.det()
thR = Form(4, {(i,): Rinv*R.applyfunc(lambda e: sp.diff(e, Y[i])) for i in range(4)})
Om = cube(thR)
r2 = sum(y**2 for y in Y)
# iota_x vol = sum_i (-1)^i x_i dx_{..hat i..}
ivol = {}
for i in range(4):
    key = tuple(j for j in range(4) if j != i)
    ivol[key] = (-1)**i*Y[i]/r2**2
ptY = {Y[0]: sp.Rational(1, 2), Y[1]: sp.Rational(-3, 4), Y[2]: sp.Rational(2, 3), Y[3]: sp.Rational(1, 5)}
good = all(sp.simplify((Om.t[k][0, 0] + 12*ivol[k]).subs(ptY)) == 0 for k in ivol)
check("tr theta^3 = -12 omega_3 (as 3-forms on R^4\\0)", good)
r = sp.symbols('r', positive=True)
check("vol(B^4)=pi^2/2", sp.integrate(sp.pi*(1-r**2)*2*sp.pi*r, (r, 0, 1)) == sp.pi**2/2)
check("int_S3 omega_3 = 2 pi^2", 4*sp.pi**2/2 == 2*sp.pi**2)
check("(1/24pi^2) * (-12*2pi^2) = -1", sp.Rational(-12)*2*sp.pi**2/(24*sp.pi**2) == -1)
check("BPST energy 8pi^2", sp.integrate(48/(1+r**2)**4*2*sp.pi**2*r**3, (r, 0, sp.oo)) == 8*sp.pi**2)

# ---- BPST: A = Im(xbar dx/(1+|x|^2)), F, ASD, |F|^2, u^{-1}du
xq = R                      # rho(x)
xb = R.H                    # rho(xbar)
dX = Form(4, {(i,): R.applyfunc(lambda e: sp.diff(e, Y[i])) for i in range(4)})
def Im(M):  # imaginary (traceless skew-hermitian) part of rho(q): q - Re q
    return M - (M.trace()/2)*I2
Abp = Form(4, {k: Im(xb*v)/(1+r2) for k, v in dX.t.items()})
Fbp = dform(Abp, Y) + wedge(Abp, Abp)
dxbdx = wedge(Form(4, {k: v.H for k, v in dX.t.items()}), dX)
check("F_BPST = dxbar^dx/(1+|x|^2)^2", zero(Fbp - dxbdx.scale(1/(1+r2)**2), ptY))
# ASD: coefficient pattern F12=-F34, F13=F24, F14=-F23  (Lambda^- )
c = {k: sp.simplify(v.subs(ptY)) for k, v in Fbp.t.items()}
asd = (c[(0, 1)] == -c[(2, 3)]) and (c[(0, 2)] == c[(1, 3)]) and (c[(0, 3)] == -c[(1, 2)])
check("BPST ASD", asd)
n2 = sum(-(v*v).trace() for v in c.values())
check("|F|^2 = 48/(1+|x|^2)^4", sp.simplify(n2 - (48/(1+r2)**4).subs(ptY)) == 0)
check("F_12 coefficient = 2i/(1+|x|^2)^2 (as rho)", sp.simplify(c[(0, 1)] - (2*Ri/(1+r2)**2).subs(ptY)) == sp.zeros(2, 2))
# u = x/|x|, u^{-1}du = Im(xbar dx)/|x|^2
sr = sp.sqrt(r2)
U = R/sr
uinvdu = Form(4, {(i,): U.H*U.applyfunc(lambda e: sp.diff(e, Y[i])) for i in range(4)})
target = Form(4, {k: Im(xb*v)/r2 for k, v in dX.t.items()})
check("u^-1 du = Im(xbar dx)/|x|^2", zero(uinvdu - target, ptY))
# A_infty = u(A - u^{-1}du)u^{-1} = u.A? check A = u . A_inf, i.e. A = u^{-1} A_inf u + u^{-1}du
Ainf = Form(4, {k: U*(Abp.t[k] - uinvdu.t[k])*U.H for k in Abp.t})
back = Form(4, {k: U.H*Ainf.t[k]*U + uinvdu.t[k] for k in Abp.t})
check("A = u . A_inf", zero(back - Abp, ptY))

# ---- inversion y = xbar/|x|^2 orientation preserving: Jacobian det at a point > 0
yy = [Y[0]/r2, -Y[1]/r2, -Y[2]/r2, -Y[3]/r2]
J = sp.Matrix(4, 4, lambda i, j: sp.diff(yy[i], Y[j]))
check("y = x^{-1} orientation preserving", sp.simplify(J.det().subs(ptY)) > 0)

# ---- problem A_degree (b)(ii)
def qmul(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return (a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2, a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2)
s2 = sp.sqrt(2)
w = (1/s2, 1/s2, 0, 0); wi = (1/s2, -1/s2, 0, 0)
check("w^2 = i", tuple(sp.simplify(t) for t in qmul(w, w)) == (0, 1, 0, 0))
conj = lambda y: tuple(sp.simplify(t) for t in qmul(qmul(wi, y), w))
check("w^-1 j w = -k, w^-1 k w = j", conj((0, 0, 1, 0)) == (0, 0, 0, -1) and conj((0, 0, 0, 1)) == (0, 0, 1, 0))
T = sp.Matrix([[2, 0, 0], [0, 1, 1], [0, -1, 1]])
check("det T = 4", T.det() == 4)

# ---- characteristic forms constants (scalars standing for commuting even forms)
t1, t2 = sp.symbols('t1 t2')  # use generic 2x2 matrix with even-form entries -> commutative check
Fm = sp.Matrix(2, 2, sp.symbols('f11 f12 f21 f22'))
c2 = sp.expand((sp.I/(2*sp.pi))**2*Fm.det())
check("c2 = tr F^2/8pi^2 when tr F = 0",
      sp.simplify((c2 - (Fm*Fm).trace()/(8*sp.pi**2)).subs(Fm[1, 1], -Fm[0, 0])) == 0)
c1 = sp.I/(2*sp.pi)*Fm.trace()
F0 = Fm - Fm.trace()/2*I2
check("U(2): c2 - c1^2/4 = tr F0^2/8pi^2", sp.simplify(c2 - c1**2/4 - (F0*F0).trace()/(8*sp.pi**2)) == 0)
# problem A_u2 numbers
h_ = sp.symbols('h')
check("A_u2(b): kappa=-1/4, p1=1", (0 - sp.Rational(1, 4)*1) == -sp.Rational(1, 4) and -4*(-sp.Rational(1, 4)) == 1)
check("A_u2(c): c2(O(1)+O(-1)) = -1", sp.expand((1+h_)*(1-h_)).coeff(h_, 2) == -1)

print(len(OK), "項目、すべて OK")
