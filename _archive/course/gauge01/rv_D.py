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
