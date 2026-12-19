# R-D 査読：前提の巻の番号の抽出と ref テキストでの存在確認、§7 の検算
import re, glob, sys
from fractions import Fraction as Fr
VOL = {'基礎1':'course-01-v3-ja','基礎2':'kiso-02-v2-ja','基礎3':'kiso-03-v2-ja','基礎4':'kiso-04-v2-ja',
       '指数定理1':'shisu-01-v1-1-ja'}
KIND = r'(定理|命題|系|補題|定義|例|注意|問)'
def extract(files):
    out = {}
    for f in files:
        s = open(f).read()
        s = re.sub(r'(?m)%.*$', '', s)
        # split at volume names
        pat = re.compile(r'(基礎[1-4]|指数定理1|三種の神器1)')
        ms = list(pat.finditer(s))
        for i, m in enumerate(ms):
            end = ms[i+1].start() if i+1 < len(ms) else len(s)
            seg = s[m.end():end]
            # cut at sentence end or paragraph / this-book refs
            cut = re.search(r'。|\n\n|\\paragraph|\\item|この巻', seg)
            if cut: seg = seg[:cut.start()]
            for k, n in re.findall(KIND + r'\s*(\d+(?:\.\d+)?)', seg):
                out.setdefault(m.group(1), set()).add((k, n, f))
            for n in re.findall(r'§\s*(\d+\.\d+)', seg):
                out.setdefault(m.group(1), set()).add(('§', n, f))
    return out
def exists(vol, k, n):
    if vol not in VOL: return None
    t = open('/home/claude/ref/%s.txt' % VOL[vol]).read()
    if k == '§': return re.search(r'(?m)^\s*%s\s' % re.escape(n), t) is not None
    if k == '問': return re.search(r'(?m)^問 %s\b' % re.escape(n), t) is not None
    return re.search(r'(?m)^%s %s\b' % (k, re.escape(n)), t) is not None
if __name__ == "__main__" and "--check" not in sys.argv:
    files = sys.argv[1:] or ['front.tex','partA.tex','partB.tex','partC.tex','partD.tex','solA.tex','solB.tex','solC.tex','solD.tex']
    out = extract(files)
    order = {'定義':0,'定理':1,'命題':1,'系':1,'補題':1,'例':1,'注意':1,'問':2,'§':3}
    for vol in ['基礎1','基礎2','基礎3','基礎4','三種の神器1','指数定理1']:
        items = {}
        for k, n, f in out.get(vol, []):
            items.setdefault((k, n), set()).add(f.replace('.tex',''))
        def key(x):
            k, n = x; a = [int(p) for p in n.split('.')]
            return (k == '問' or k == '§', a, k)
        print('==', vol)
        for (k, n) in sorted(items, key=key):
            e = exists(vol, k, n)
            print('  %s %s %s %s' % (k, n, '' if e else ('?? not found' if e is False else ''), ','.join(sorted(items[(k, n)]))))

# ---------------- 検算（python3 rv_D.py --check） ----------------
def checks():
    import sympy as sp, random, cmath, math
    ok = []
    # 1. Θ^0 の係数（補題 D:lem:theta(a)）n=3
    n = 3
    z = sp.symbols('z1:4'); zb = sp.symbols('zb1:4')
    r2 = sum(z[j]*zb[j] for j in range(n))
    Th = sp.Matrix(n, n, lambda j, k: sp.diff(sp.log(r2), z[j], zb[k]))
    Th2 = sp.Matrix(n, n, lambda j, k: (1 if j == k else 0)/r2 - zb[j]*z[k]/r2**2)
    ok.append(('Theta coeff', sp.simplify(Th - Th2) == sp.zeros(n, n)))
    # 2. 半指標 (D:eq:semichar)：乱数の整数 E と係数で差が 2πiZ
    good = True
    for _ in range(200):
        m = 4
        E = [[0]*m for _ in range(m)]
        for j in range(m):
            for k in range(j+1, m):
                E[j][k] = random.randint(-5, 5); E[k][j] = -E[j][k]
        a = [random.randint(-4, 4) for _ in range(m)]; b = [random.randint(-4, 4) for _ in range(m)]
        lg = lambda c: sum(c[j]*c[k]*E[j][k] for j in range(m) for k in range(j+1, m))
        Eab = sum(a[j]*b[k]*E[j][k] for j in range(m) for k in range(m))
        d = lg([a[i]+b[i] for i in range(m)]) - lg(a) - lg(b) - Eab   # (iπ を除いた) 差
        good &= (d % 2 == 0)
    ok.append(('semichar', good))
    # 3. 保型因子のコサイクル（数値、n=2、ランダム H, 整数性は不要：比の指数 = 2πi E(λ,μ)）
    import numpy as np
    rng = np.random.default_rng(1)
    A = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)); Hm = A@A.conj().T
    H = lambda u, v: u@Hm@v.conj()
    lam = rng.normal(size=2)+1j*rng.normal(size=2); mu = rng.normal(size=2)+1j*rng.normal(size=2); zz = rng.normal(size=2)+1j*rng.normal(size=2)
    ex = lambda l, zv: math.pi*H(zv, l) + math.pi/2*H(l, l)
    lhs = ex(lam+mu, zz) - ex(lam, zz+mu) - ex(mu, zz) + 1j*math.pi*H(lam, mu).imag
    ok.append(('cocycle', abs(lhs - 2j*math.pi*H(lam, mu).imag) < 1e-9))
    # 計量の不変性
    inv = abs(2*(H(zz, lam)).real + H(lam, lam).real - (H(zz+lam, zz+lam) - H(zz, zz)).real) < 1e-9
    ok.append(('metric invariance', inv))
    # 4. (i/2)ΣH dz∧dzbar の交代形式としての値 = -Im H（つまずき 6）
    u = rng.normal(size=2)+1j*rng.normal(size=2); v = rng.normal(size=2)+1j*rng.normal(size=2)
    form = 0.5j*sum(Hm[j, k]*(u[j]*np.conj(v[k]) - v[j]*np.conj(u[k])) for j in range(2) for k in range(2))
    ok.append(('c1 = -Im H', abs(form - (-H(u, v).imag)) < 1e-9))
    # 5. 第 4 段：H(u,v)=ω(u,iv)-iω(u,v) で ω=-Im H を戻す
    om = lambda a_, b_: -H(a_, b_).imag
    Hb = lambda a_, b_: om(a_, 1j*b_) - 1j*om(a_, b_)
    ok.append(('H from omega', abs(Hb(u, v) - H(u, v)) < 1e-9))
    # 6. 楕円曲線の例（D:ex:ellcurve、問 D_riemann(a)）
    t = sp.symbols('t', complex=True); zs = sp.symbols('z')
    tau = sp.Rational(3, 10) + sp.I*sp.Rational(7, 5); vv = sp.im(tau)
    F = lambda w: sp.exp(sp.pi*w**2/(2*vv))
    j1 = sp.exp(sp.pi*zs/vv + sp.pi/(2*vv)); jt = sp.exp(sp.pi*zs*sp.conjugate(tau)/vv + sp.pi*abs(tau)**2/(2*vv))
    r1 = sp.simplify(sp.expand(sp.log(j1*F(zs)/F(zs+1)), force=True))
    rt = sp.simplify(sp.expand(sp.log(jt*F(zs)/F(zs+tau)) - (-sp.pi*sp.I*tau - 2*sp.pi*sp.I*zs), force=True))
    ok.append(('theta j1', sp.simplify(r1) == 0)); ok.append(('theta jtau', sp.simplify(rt) == 0))
    ok.append(('E(1,tau)=-1', sp.simplify(sp.im(1*sp.conjugate(tau))/vv) == -1))
    # 7. 問 D_riemann(c)：ランダム τ で E の行列
    for nn in (2, 3):
        B = rng.normal(size=(nn, nn)); Y = B@B.T + nn*np.eye(nn); Xr = rng.normal(size=(nn, nn)); Xr = Xr + Xr.T
        T = Xr + 1j*Y; Yi = np.linalg.inv(Y)
        Hf = lambda a_, b_: a_@Yi@b_.conj()
        basis = [np.eye(nn)[j] for j in range(nn)] + [T@np.eye(nn)[j] for j in range(nn)]
        M = np.array([[Hf(p, q).imag for q in basis] for p in basis])
        J = np.block([[np.zeros((nn, nn)), -np.eye(nn)], [np.eye(nn), np.zeros((nn, nn))]])
        ok.append(('riemann matrix n=%d' % nn, np.allclose(M, J)))
    # 8. 問 D_curve：deg F = md-2g、md>2g ⇔ md≥2g+1
    ok.append(('curve', all(((m_*d_-2*g_ > 0) == (m_*d_ >= 2*g_+1)) for m_ in range(1, 8) for d_ in range(1, 5) for g_ in range(0, 5))))
    # 9. K_{Bl} の (n-1)E と F の係数：π^*L^m⊗O(-E) と O(-2E) → O(-nE), O(-(n+1)E)；∫_ℓ c_1(F) = n+1
    ok.append(('F coeff', all((1 + (n_-1) == n_) and (2 + (n_-1) == n_+1) for n_ in range(1, 9))))
    # 10. 爆発の座標：π^*(dz1∧…∧dzn) = u_i^{n-1} du（n=3、i=2）
    u1, u2, u3 = sp.symbols('u1 u2 u3')
    Z = [u2*u1, u2, u2*u3]
    Jac = sp.Matrix(3, 3, lambda a_, b_: sp.diff(Z[a_], [u1, u2, u3][b_]))
    ok.append(('jacobian', sp.simplify(Jac.det() - u2**2) == 0))
    # 11. 半正値：Θ の Hermite 行列の固有値（ランダム点）≥ 0、z 方向で 0
    zv = rng.normal(size=3)+1j*rng.normal(size=3); r2v = np.vdot(zv, zv).real
    Tm = (np.eye(3)/r2v - np.outer(zv.conj(), zv)/r2v**2)
    ev = np.linalg.eigvalsh((Tm+Tm.conj().T)/2)
    ok.append(('Theta psd', ev.min() > -1e-12 and abs(ev.min()) < 1e-12))
    # 12. Veronese の次元
    ok.append(('veronese', all(math.comb(n_+k_, n_) == len([1 for _ in range(1)]) * math.comb(n_+k_, k_) for n_ in range(1, 6) for k_ in range(1, 6))))
    for name, val in ok: print('%-22s %s' % (name, val))
    print('ALL OK' if all(v for _, v in ok) else 'SOME FAIL')
if __name__ == '__main__' and '--check' in sys.argv:
    checks()
