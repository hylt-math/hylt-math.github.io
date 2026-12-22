# R-D check script: (1) prerequisite-number list in back.tex vs body citations,
# (2) exact algebra for solD / partD formulas (sympy).
import re, sys, pathlib
D = pathlib.Path(__file__).resolve().parent
files = ['front.tex','partA.tex','partB.tex','partC.tex','partD.tex','solA.tex','solB.tex','solC.tex','solD.tex']
TOK = re.compile(r'(定理|命題|補題|系|定義|例|注意|問|式|付録)\s*~?\s*(\(?[0-9A-Z]+(?:\.[0-9]+)?\)?(?:\([a-z]+\))?)|§\s*([0-9]+(?:\.[0-9]+)?)')
def norm(m):
    if m.group(3): return '§'+m.group(3)
    t, n = m.group(1), m.group(2)
    n = re.sub(r'\([a-z]+\)$', '', n)
    return t+' '+n
def cites(text, vol):
    out = {}
    for m in re.finditer(r'基礎\s*%s(?![0-9])' % vol, text):
        seg = text[m.end(): m.end()+400]
        # stop at next 基礎 / sentence end / paragraph / this-volume reference
        cut = len(seg)
        for pat in [r'基礎\s*[0-9]', r'。', r'\n\n', r'\\ref', r'この巻', r'\\item']:
            mm = re.search(pat, seg)
            if mm: cut = min(cut, mm.start())
        for t in TOK.finditer(seg[:cut]):
            out.setdefault(norm(t), set()).add(m.start())
    return out
body = {1:{},2:{},4:{}}
for f in files:
    p = D/f
    if not p.exists(): continue
    txt = re.sub(r'(?<!\\)%.*', '', p.read_text())
    for v in body:
        for k in cites(txt, v):
            body[v].setdefault(k, set()).add(f)
back = (D/'back.tex').read_text()
sec = back[back.index('前提の巻'):back.index('この巻で引用したもの')]
blist = {}
for v, key in [(1,'[基礎1]'),(2,'[基礎2]'),(4,'[基礎4]')]:
    i = sec.index('\\item[{'+key+'}]')
    j = sec.find('\\item[', i+5); j = len(sec) if j < 0 else j
    seg = sec[i:j]
    blist[v] = {norm(t) for t in TOK.finditer(seg)}
for v in (1,2,4):
    b, s = blist[v], set(body[v])
    print(f'== 基礎{v}: body {len(s)}, back {len(b)}')
    print('  in body, not in back:', sorted(s-b))
    for k in sorted(s-b): print('     ', k, sorted(body[v][k]))
    print('  in back, not in body:', sorted(b-s))
if '--alg' in sys.argv:
    import sympy as sp
    a1,a2,a3,a4,lam,w1,w2,w3,w4,w5 = sp.symbols('a1 a2 a3 a4 lam w1 w2 w3 w4 w5', real=True)
    # Phi and its inverse (solD D_inv (c)): symbolic check that Phi(inverse(w)) = w
    wp2 = w1**2+w2**2+w3**2+w4**2
    T = (1-w5)**2+wp2
    L = (1-wp2-w5**2)/T
    A = [2*w/T for w in (w1,w2,w3,w4)]
    a2s = sum(x**2 for x in A)
    Dd = a2s+(1+L)**2
    print('D == 4/T :', sp.simplify(Dd-4/T) == 0)
    print('2a/D == w\':', all(sp.simplify(2*x/Dd - w) == 0 for x,w in zip(A,(w1,w2,w3,w4))))
    print('(|a|^2+l^2-1)/D == w5:', sp.simplify((a2s+L**2-1)/Dd - w5) == 0)
    # 1-|Phi|^2 = 4 lam / D
    a = [a1,a2,a3,a4]; s = sum(x**2 for x in a)+lam**2; D0 = sum(x**2 for x in a)+(1+lam)**2
    Phi = [2*x/D0 for x in a]+[(s-1)/D0]
    print('1-|Phi|^2 = 4lam/D:', sp.simplify(1-sum(x**2 for x in Phi)-4*lam/D0) == 0)
    # D_cyl (a)
    r,t,l = sp.symbols('r t l', positive=True)
    E = 2*sp.pi**2*sp.integrate(48*l**4*t**3/(l**2+t**2)**4,(t,0,r))
    print('E(r) formula:', sp.simplify(E - 8*sp.pi**2*r**4*(r**2+3*l**2)/(r**2+l**2)**3) == 0)
    # pointwise wedge constant: |a^b| <= sqrt2 |a||b| attained? sample random su(2)-valued 1-forms
    import random, math
    import numpy as np
    def rsu2():
        x = np.random.randn(3); 
        return np.array([[1j*x[0], x[1]+1j*x[2]],[-x[1]+1j*x[2], -1j*x[0]]])
    def nrm(m): return math.sqrt(np.real(np.trace(m@m.conj().T)))
    best = 0
    for _ in range(20000):
        A_ = [rsu2() for _ in range(4)]; B_ = [rsu2() for _ in range(4)]
        w = sum(nrm(A_[i]@B_[j]-A_[j]@B_[i])**2 for i in range(4) for j in range(i+1,4))
        na = math.sqrt(sum(nrm(x)**2 for x in A_)); nb = math.sqrt(sum(nrm(x)**2 for x in B_))
        best = max(best, math.sqrt(w)/(na*nb))
    print('max sampled |a^b|/(|a||b|) =', round(best,4), '(bound sqrt2 =', round(math.sqrt(2),4), ')')

# ---------------- R-D (second reviewer) additional checks: python3 -I rv_D.py --alg2
if '--alg2' in sys.argv:
    import sympy as sp, math
    ok = True
    def chk(name, cond):
        global ok
        print(('OK  ' if cond else 'FAIL'), name); ok = ok and bool(cond)
    # quaternions as 4-vectors
    def qm(p, q):
        a1,b1,c1,d1 = p; a2,b2,c2,d2 = q
        return [a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2, a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2]
    def conj(q): return [q[0],-q[1],-q[2],-q[3]]
    def n2(q): return sum(x**2 for x in q)
    y = sp.symbols('y1:5', real=True); a = sp.symbols('a1:5', real=True); lam = sp.symbols('lam', positive=True)
    Y = list(y); A = list(a); ny = n2(Y)
    yinv = [x/ny for x in conj(Y)]
    c = n2(A)+lam**2
    ap = [x/c for x in conj(A)]; lp = lam/c
    lhs = lam**2 + n2([yinv[i]-A[i] for i in range(4)])
    rhs = c*(n2([Y[i]-ap[i] for i in range(4)])+lp**2)/ny
    chk('D_inv(b) identity lam^2+|y^-1-a|^2 = c(|y-a\'|^2+lam\'^2)/|y|^2', sp.simplify(lhs-rhs) == 0)
    # Jacobian of kappa(y)=y^{-1}: det = |y|^{-8}
    J = sp.Matrix([[sp.diff(yinv[i], y[j]) for j in range(4)] for i in range(4)])
    chk('det d(y^-1) = |y|^-8', sp.simplify(J.det() - ny**-4) == 0)
    chk('kappa conformal: J^T J = |y|^-4 I', sp.simplify(J.T*J - sp.eye(4)/ny**2) == sp.zeros(4))
    Jc = sp.Matrix([[sp.diff((Y[i]/ny), y[j]) for j in range(4)] for i in range(4)])
    chk('det d(y/|y|^2) < 0', sp.simplify(Jc.det() + ny**-4) == 0)
    # Phi: upper half space -> ball is an isometry of hyperbolic metrics (conformal factor 2/D)
    D0 = n2(A)+(1+lam)**2
    Phi = [2*x/D0 for x in A]+[(n2(A)+lam**2-1)/D0]
    vars_ = list(a)+[lam]
    JP = sp.Matrix([[sp.diff(Phi[i], v) for v in vars_] for i in range(5)])
    chk('Phi conformal with factor 2/D (=> hyperbolic isometry)', sp.simplify(JP.T*JP - (4/D0**2)*sp.eye(5)) == sp.zeros(5))
    # |dg g^{-1}| = sqrt6/|x| with <a,b>=2Re(a bbar) on Im H: |Im(xbar dx)|^2 = 6|x|^2
    X = Y
    tot = 0
    for m in range(4):
        e = [0]*4; e[m] = 1
        q = qm(conj(X), e); tot += 2*(q[1]**2+q[2]**2+q[3]**2)
    chk('|Im(xbar dx)|^2 (su2 norm) = 6|x|^2', sp.simplify(tot-6*ny) == 0)
    # tr(theta^3)(i,j,k) at identity = -12 (with rho a homomorphism): via quaternion products, tr rho(q) = 2 Re q
    I_,J_,K_ = [0,1,0,0],[0,0,1,0],[0,0,0,1]
    import itertools
    def sgn(p):
        s=1
        for i in range(3):
            for j in range(i+1,3):
                if p[i]>p[j]: s=-s
        return s
    basis=[I_,J_,K_]; val=0
    for p in itertools.permutations(range(3)):
        q = qm(qm(basis[p[0]],basis[p[1]]),basis[p[2]]); val += sgn(p)*2*q[0]
    chk('tr(theta^3)(i,j,k) = -12 => int_S3 tr theta^3 = -24 pi^2 deg', val == -12)
    # numeric constants
    chk('12*sqrt2 <= 17', 12*math.sqrt(2) <= 17)
    chk('1/(1-sqrt2/4) < 2 and sqrt2/(1-sqrt2/4) < 3', 1/(1-math.sqrt(2)/4) < 2 and math.sqrt(2)/(1-math.sqrt(2)/4) < 3)
    chk('tan(3pi/8) = 1+sqrt2; sqrt2(1+sqrt2) <= 4', abs(math.tan(3*math.pi/8)-1-math.sqrt(2))<1e-12 and math.sqrt(2)*(1+math.sqrt(2))<=4)
    chk('|log m|<=2|m-1| for |m-1|<=1/2: -log(1/2)/(1/2) <= 2', -math.log(0.5)/0.5 <= 2)
    chk('SU(2) eigen angle: 2 arcsin(1/4) < pi/3', 2*math.asin(0.25) < math.pi/3)
    chk('1/2 > 1/e and 3/2 < e', 0.5 > 1/math.e and 1.5 < math.e)
    C3 = 1/(math.e**4-math.e**-4); al = 0.5*math.log(1+1/C3)
    chk('D_cyl(c): C3 ~ 0.0183, alpha ~ 2.01', abs(C3-0.0183)<1e-4 and abs(al-2.009)<5e-3)
    # D_cyl (b): small-r asymptotics
    r,l = sp.symbols('r l', positive=True)
    E = 8*sp.pi**2*r**4*(r**2+3*l**2)/(r**2+l**2)**3
    chk('E(r) ~ 24 pi^2 r^4/l^4', sp.simplify(sp.limit(E/r**4, r, 0) - 24*sp.pi**2/l**4) == 0)
    chk('lim E(r)/(E(er)-E(r/e)) = 1/(e^4-e^-4)', sp.simplify(sp.limit(E.subs(l,1)/(E.subs({l:1}).subs(r,sp.E*r)-E.subs({l:1}).subs(r,r/sp.E)), r, 0) - 1/(sp.E**4-sp.E**-4)) == 0)
    # D_dim5 (a): radial integral
    chk('D_dim5: int_0^1 r^-4 r^4 dr = 1, 4d: int r^-1 diverges', sp.integrate(r**-4*r**4,(r,0,1)) == 1 and sp.integrate(1/r,(r,0,1)) == sp.oo)
    # D_strata: dims for S^4, k=2
    dimM = lambda j: 8*j-3
    chk('D_strata(b): 13, 9, 8', (dimM(2), dimM(1)+4, 0+8) == (13,9,8))
    # Step 6 exponents: |A|^4 ~ |x|^(-4+2al), |F|^2 ~ |x|^(-4+al) integrable in 4d; cutoff term O(eps^(2+al/2))
    s_, al_, eps = sp.symbols('s alpha epsilon', positive=True)
    chk('int_0 r^(-4+alpha) r^3 dr finite', sp.integrate(s_**(-4+al_)*s_**3,(s_,0,1)) == 1/al_)
    chk('cutoff: eps^-1 * int_{B_2eps} |x|^(-1+al/2) ~ eps^(2+al/2)', sp.simplify(sp.integrate(s_**(-1+al_/2)*s_**3,(s_,0,2*eps))/eps / eps**(2+al_/2)).has(eps) is False)
    print('ALL OK' if ok else 'SOME FAILED')
