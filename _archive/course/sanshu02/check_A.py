#!/usr/bin/env python3
"""三種の神器 第2巻 担当 A（§1〜§2）の検算。

規約（基礎2 §1.3、基礎4 §6.4 と同じ）：
  実の正規直交余枠 e_1..e_{2n}（e_{2j-1}=dx^j, e_{2j}=dy^j）、向き e_1^...^e_{2n}、
  omega = sum_j e_{2j-1}^e_{2j} = (i/2) sum dz^j ^ dz̄^j （C^n の標準計量、g_{jk̄}=δ/2）。
  形式の Hermite 内積は e^I を正規直交とし第1成分で線形、Hodge 星 ⋆ は実の星の C 線形延長
  （α ∧ ⋆β̄ = <α,β> vol）。L = ω∧、Λ = L^*、H = Σ (k-n) Π_k。
検算すること：
  (1) [L,Λ]=H、[H,L]=2L、[H,Λ]=-2Λ（n=1,2,3）
  (2) Λ = -2i Σ ι_{∂̄_j} ι_{∂_j}、(dz^j∧)^* = 2 ι_{∂_j}
  (3) 単項式 θ^A θ̄^B ω_T 上の ⋆、w = e^L e^{-Λ} e^L、⋆ = w∘Φ（Φ = (-1)^{k(k-1)/2} i^{q-p}）
  (4) Weil の公式 ⋆ L^r α = (-1)^{k(k+1)/2} i^{p-q} r!/(n-k-r)! L^{n-k-r} α（原始的 α）
  (5) 各点の Hodge–Riemann、原始的な部分の次元、Lefschetz 分解の直交性
  (6) V(m) の多項式モデルで w v_r = (-1)^r r!/(m-r)! v_{m-r}
  (7) C^n の定数計量で Kähler 恒等式の符号（担当 B との規約の確認）
  (8) Fubini–Study の体積、Hopf 曲面の計量、問題の数値
"""
import itertools
from math import comb, factorial
import sympy as sp

I = sp.I

# ---------------------------------------------------------------- 外積代数
class Ext:
    def __init__(self, n):
        self.n = n
        self.N = 2 * n
        self.basis = [t for k in range(self.N + 1) for t in itertools.combinations(range(self.N), k)]
        self.idx = {t: i for i, t in enumerate(self.basis)}
        self.dim = len(self.basis)

    def vec(self, form):
        v = sp.zeros(self.dim, 1)
        for t, c in form.items():
            v[self.idx[t]] += c
        return v

    def form(self, v):
        return {self.basis[i]: sp.nsimplify(sp.expand(v[i])) for i in range(self.dim) if sp.expand(v[i]) != 0}

    @staticmethod
    def wedge_mono(s, t):
        if set(s) & set(t):
            return 0, None
        arr = list(s) + list(t)
        sign = 1
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                if arr[i] > arr[j]:
                    sign = -sign
        return sign, tuple(sorted(arr))

    def wedge(self, a, b):
        out = {}
        for s, c in a.items():
            for t, d in b.items():
                sg, u = self.wedge_mono(s, t)
                if sg:
                    out[u] = out.get(u, 0) + sg * c * d
        return {k: sp.expand(v) for k, v in out.items() if sp.expand(v) != 0}

    def op_matrix(self, f):
        M = sp.zeros(self.dim, self.dim)
        for j, t in enumerate(self.basis):
            img = f({t: 1})
            for u, c in img.items():
                M[self.idx[u], j] += c
        return M

    def contr(self, a):
        """実の双対ベクトル E_a による内部積"""
        def f(form):
            out = {}
            for t, c in form.items():
                if a in t:
                    pos = t.index(a)
                    u = t[:pos] + t[pos + 1:]
                    out[u] = out.get(u, 0) + (-1) ** pos * c
            return out
        return self.op_matrix(f)

    def wedge_op(self, a_form):
        return self.op_matrix(lambda f: self.wedge(a_form, f))

    def star_matrix(self):
        full = tuple(range(self.N))
        def f(form):
            out = {}
            for t, c in form.items():
                comp = tuple(x for x in full if x not in t)
                sg, _ = self.wedge_mono(t, comp)
                out[comp] = out.get(comp, 0) + sg * c
            return out
        return self.op_matrix(f)

    def deg(self, i):
        return len(self.basis[i])


def comm(A, B):
    return A * B - B * A


def theta(E, j, bar=False):
    # θ^j = dz^j = e_{2j} + i e_{2j+1}（0 始まりの番号）
    return {(2 * j,): 1, (2 * j + 1,): (-I if bar else I)}


def omega_form(E):
    return {(2 * j, 2 * j + 1): 1 for j in range(E.n)}


def setup(n):
    E = Ext(n)
    om = omega_form(E)
    L = E.wedge_op(om)
    Lam = L.H  # 正規直交基底で随伴 = 共役転置（L は実なので転置）
    Hm = sp.diag(*[E.deg(i) - n for i in range(E.dim)])
    S = E.star_matrix()
    return E, om, L, Lam, Hm, S


def check_sl2(n):
    E, om, L, Lam, Hm, S = setup(n)
    assert comm(L, Lam) == Hm, "[L,Λ]=H"
    assert comm(Hm, L) == 2 * L and comm(Hm, Lam) == -2 * Lam
    # Λ = -2i Σ ι_{∂̄_j} ι_{∂_j}、ι_{∂_j} = (ι_{x_j} - i ι_{y_j})/2
    tot = sp.zeros(E.dim, E.dim)
    for j in range(n):
        ix, iy = E.contr(2 * j), E.contr(2 * j + 1)
        idz = (ix - I * iy) / 2
        idzb = (ix + I * iy) / 2
        tot += idzb * idz
        # (dz^j ∧)^* = 2 ι_{∂_j}
        Wz = E.wedge_op(theta(E, j))
        assert sp.simplify(Wz.H - 2 * idz) == sp.zeros(E.dim, E.dim)
        # [Λ, dz̄^j ∧] = 2i ι_{∂_j}
        Wzb = E.wedge_op(theta(E, j, bar=True))
        assert sp.simplify(comm(Lam, Wzb) - 2 * I * idz) == sp.zeros(E.dim, E.dim)
        assert sp.simplify(comm(Lam, Wz) + 2 * I * idzb) == sp.zeros(E.dim, E.dim)
    assert sp.simplify(Lam - (-2 * I) * tot) == sp.zeros(E.dim, E.dim)
    # ⋆⋆ = (-1)^k、Λ = ⋆^{-1} L ⋆、⋆ L ⋆^{-1} = Λ
    Sinv = S.inv()
    for i in range(E.dim):
        assert (S * S)[i, i] == (-1) ** E.deg(i)
    assert Sinv * L * S == Lam
    assert S * L * Sinv == Lam
    print(f"n={n}: sl2 関係、Λ の座標表示、[Λ,dz̄^j∧]=2iι_{{∂_j}}、⋆Λ⋆^-1 の関係 OK")
    return E, om, L, Lam, Hm, S


def mono(E, A, B, T):
    """θ^A ∧ θ̄^B ∧ ω_T（ω_j = (i/2) θ^j θ̄^j = e_{2j}e_{2j+1}）"""
    f = {(): 1}
    for a in sorted(A):
        f = E.wedge(f, theta(E, a))
    for b in sorted(B):
        f = E.wedge(f, theta(E, b, bar=True))
    for t in sorted(T):
        f = E.wedge(f, {(2 * t, 2 * t + 1): 1})
    return f


def check_weil(n):
    E, om, L, Lam, Hm, S = setup(n)
    def expm_nil(M):
        R = sp.eye(E.dim); P = sp.eye(E.dim)
        for k in range(1, E.N + 2):
            P = P * M / k
            R += P
        return R
    W = expm_nil(L) * expm_nil(-Lam) * expm_nil(L)
    cnt = 0
    for a in range(n + 1):
        for A in itertools.combinations(range(n), a):
            rest = [j for j in range(n) if j not in A]
            for b in range(len(rest) + 1):
                for B in itertools.combinations(rest, b):
                    Sset = [j for j in rest if j not in B]
                    for t in range(len(Sset) + 1):
                        for T in itertools.combinations(Sset, t):
                            v = E.vec(mono(E, A, B, T))
                            comp = [j for j in Sset if j not in T]
                            vc = E.vec(mono(E, A, B, comp))
                            k0 = a + b
                            # ⋆ の単項式公式
                            c = (-1) ** (k0 * (k0 - 1) // 2) * I ** (b - a)
                            assert sp.simplify(S * v - c * vc) == sp.zeros(E.dim, 1)
                            # w の単項式公式
                            assert sp.simplify(W * v - (-1) ** t * vc) == sp.zeros(E.dim, 1)
                            # ⋆ = w Φ
                            p, q, k = a + t, b + t, a + b + 2 * t
                            Phi = (-1) ** (k * (k - 1) // 2) * I ** (q - p)
                            assert sp.simplify(S * v - W * (Phi * v)) == sp.zeros(E.dim, 1)
                            cnt += 1
    assert cnt == 4 ** n
    print(f"n={n}: 単項式 {cnt} 個で ⋆ の公式、w の公式、⋆ = wΦ を確認")
    return E, om, L, Lam, Hm, S


def type_basis(E, p, q):
    vs = []
    for Aset in itertools.combinations(range(E.n), p):
        for Bset in itertools.combinations(range(E.n), q):
            f = {(): 1}
            for a in Aset:
                f = E.wedge(f, theta(E, a))
            for b in Bset:
                f = E.wedge(f, theta(E, b, bar=True))
            vs.append(E.vec(f))
    return sp.Matrix.hstack(*vs)


def check_primitive(n):
    E, om, L, Lam, Hm, S = setup(n)
    vol = E.vec({tuple(range(E.N)): 1})
    for p in range(n + 1):
        for q in range(n + 1):
            k = p + q
            if k > n:
                continue
            Bm = type_basis(E, p, q)
            # Ker Λ ∩ Λ^{p,q}
            ker = (Lam * Bm).nullspace()
            prim = [Bm * v for v in ker]
            dimP = comb(n, p) * comb(n, q) - (comb(n, p - 1) * comb(n, q - 1) if p >= 1 and q >= 1 else 0)
            assert len(prim) == dimP, (p, q, len(prim), dimP)
            # L^{n-k+1} α = 0 ⇔ 原始的
            Lpow = L ** (n - k + 1)
            assert len((Lpow * Bm).nullspace()) == dimP
            for al in prim:
                # Λ L^r α = r(n-k-r+1) L^{r-1} α
                for r in range(1, n - k + 2):
                    lhs = Lam * (L ** r) * al
                    rhs = r * (n - k - r + 1) * (L ** (r - 1)) * al
                    assert sp.simplify(lhs - rhs) == sp.zeros(E.dim, 1)
                # Weil の公式
                for r in range(0, n - k + 1):
                    lhs = S * (L ** r) * al
                    rhs = (-1) ** (k * (k + 1) // 2) * I ** (p - q) * sp.Rational(factorial(r), factorial(n - k - r)) * (L ** (n - k - r)) * al
                    assert sp.simplify(lhs - rhs) == sp.zeros(E.dim, 1)
                # |L^r α|^2 = r!(n-k)!/(n-k-r)! |α|^2
                na = (al.H * al)[0]
                for r in range(0, n - k + 1):
                    v = (L ** r) * al
                    assert sp.simplify((v.H * v)[0] - sp.Rational(factorial(r) * factorial(n - k), factorial(n - k - r)) * na) == 0
                # 各点の Hodge–Riemann
                alf, albar = E.form(al), E.form(al.conjugate())
                prod = E.wedge(E.wedge(alf, albar), E.form(L ** (n - k) * E.vec({(): 1})))
                pv = E.vec(prod)
                val = I ** (p - q) * (-1) ** (k * (k - 1) // 2) * pv
                assert sp.simplify(val - factorial(n - k) * na * vol) == sp.zeros(E.dim, 1)
    print(f"n={n}: dim P^(p,q)、ΛL^r の公式、Weil の公式、|L^r α|^2、各点の Hodge–Riemann OK")


def check_trace(n):
    E, om, L, Lam, Hm, S = setup(n)
    # 実 (1,1) 形式 β = i Σ β_{jk̄} dz^j ∧ dz̄^k について Λβ = tr_ω β = Σ g^{k̄j} β_{jk̄} = 2 Σ β_{jj̄}
    syms = sp.symbols(f"b0:{n*n}")
    beta = {}
    f = {}
    for j in range(n):
        for k in range(n):
            term = E.wedge(theta(E, j), theta(E, k, bar=True))
            for key, c in term.items():
                f[key] = f.get(key, 0) + I * syms[j * n + k] * c
    v = Lam * E.vec(f)
    tr = 2 * sum(syms[j * n + j] for j in range(n))
    assert sp.simplify(v[E.idx[()]] - tr) == 0
    print(f"n={n}: (1,1) 形式で Λβ = tr_ω β = 2Σβ_jj̄（標準計量）OK")


def check_polymodel(mmax=7):
    x, y = sp.symbols("x y")
    for m in range(mmax + 1):
        X = lambda f: sp.expand(x * sp.diff(f, y))
        Y = lambda f: sp.expand(y * sp.diff(f, x))
        H = lambda f: sp.expand(x * sp.diff(f, x) - y * sp.diff(f, y))
        v = [y ** m]
        for r in range(m):
            v.append(X(v[-1]))
        assert X(v[m]) == 0 and Y(v[0]) == 0
        for r in range(m + 1):
            assert sp.expand(X(Y(v[r])) - Y(X(v[r])) - H(v[r])) == 0
            assert sp.expand(H(v[r]) - (2 * r - m) * v[r]) == 0
            if r >= 1:
                assert sp.expand(Y(v[r]) - r * (m - r + 1) * v[r - 1]) == 0
        def expo(op, f, s):
            out, term = f, f
            for k in range(1, m + 2):
                term = sp.expand(s * op(term) / k)
                out += term
            return sp.expand(out)
        for r in range(m + 1):
            w = expo(X, expo(Y, expo(X, v[r], 1), -1), 1)
            assert sp.expand(w - v[r].subs({x: -y, y: x}, simultaneous=True)) == 0
            assert sp.expand(w - (-1) ** r * sp.Rational(factorial(r), factorial(m - r)) * v[m - r]) == 0
    print(f"多項式モデル V(m)（m≤{mmax}）：構造定数と w v_r = (-1)^r r!/(m-r)! v_(m-r) OK")


# ---------------------------------------------------------------- Kähler 恒等式の符号（C^n、定数計量）
def check_kahler_identities(n=2):
    """係数を多項式とする形式で、[Λ,∂̄]=-i∂^*、[Λ,∂]=i∂̄^*、[L,∂̄^*]=-i∂、[L,∂^*]=i∂̄、Δ_d=2Δ_∂̄=2Δ_∂。
    形式的随伴：(dz^j∧)^* = 2ι_{∂_j}、(∂/∂z_j)^* = -∂/∂z̄_j より ∂^* = -2Σ ∂_{z̄_j} ι_{∂_j}。"""
    z = sp.symbols(f"z0:{n}")
    zb = sp.symbols(f"w0:{n}")  # z̄ を独立変数として扱う
    E = Ext(n)
    om = omega_form(E)
    Lm = E.wedge_op(om)
    Lam = Lm.H
    iz = [(E.contr(2 * j) - I * E.contr(2 * j + 1)) / 2 for j in range(n)]
    izb = [(E.contr(2 * j) + I * E.contr(2 * j + 1)) / 2 for j in range(n)]
    Wz = [E.wedge_op(theta(E, j)) for j in range(n)]
    Wzb = [E.wedge_op(theta(E, j, bar=True)) for j in range(n)]

    def apply_D(M_list, der_list, vec):
        out = sp.zeros(E.dim, 1)
        for M, der in zip(M_list, der_list):
            out += M * vec.applyfunc(der)
        return out.applyfunc(sp.expand)
    dz = [lambda f, j=j: sp.diff(f, z[j]) for j in range(n)]
    dzb = [lambda f, j=j: sp.diff(f, zb[j]) for j in range(n)]
    d_ = lambda v: apply_D(Wz, dz, v)
    db = lambda v: apply_D(Wzb, dzb, v)
    ds = lambda v: apply_D([-2 * M for M in iz], dzb, v)   # ∂^* = -2 Σ ∂_{z̄_j} ι_{∂_j}
    dbs = lambda v: apply_D([-2 * M for M in izb], dz, v)  # ∂̄^* = -2 Σ ∂_{z_j} ι_{∂̄_j}
    import random
    random.seed(1)
    mons = [z[0] ** 2 * zb[1], z[1] * zb[0] ** 2, z[0] * z[1] * zb[0] * zb[1], zb[0] ** 3, z[1] ** 2 * zb[1] ** 2]
    v = sp.zeros(E.dim, 1)
    for i in range(E.dim):
        v[i] = sum(random.randint(-2, 2) * m for m in mons)
    L_ = lambda u: (Lm * u).applyfunc(sp.expand)
    La = lambda u: (Lam * u).applyfunc(sp.expand)
    z0 = sp.zeros(E.dim, 1)
    assert (La(db(v)) - db(La(v)) + I * ds(v)).applyfunc(sp.expand) == z0
    assert (La(d_(v)) - d_(La(v)) - I * dbs(v)).applyfunc(sp.expand) == z0
    assert (L_(dbs(v)) - dbs(L_(v)) + I * d_(v)).applyfunc(sp.expand) == z0
    assert (L_(ds(v)) - ds(L_(v)) - I * db(v)).applyfunc(sp.expand) == z0
    dd = lambda u: (d_(u) + db(u))
    dds = lambda u: (ds(u) + dbs(u))
    Dd = (dd(dds(v)) + dds(dd(v))).applyfunc(sp.expand)
    Ddb = (db(dbs(v)) + dbs(db(v))).applyfunc(sp.expand)
    Dpa = (d_(ds(v)) + ds(d_(v))).applyfunc(sp.expand)
    assert (Dd - 2 * Ddb).applyfunc(sp.expand) == z0 and (Dd - 2 * Dpa).applyfunc(sp.expand) == z0
    print(f"C^{n} 定数計量：[Λ,∂̄]=-i∂*、[Λ,∂]=i∂̄*、[L,∂̄*]=-i∂、[L,∂*]=i∂̄、Δ_d=2Δ_∂̄=2Δ_∂ OK")


# ---------------------------------------------------------------- 例と問題の数値
def check_fs():
    for n in (1, 2, 3):
        w = sp.symbols(f"u0:{n}")
        wb = sp.symbols(f"v0:{n}")
        r2 = sum(w[j] * wb[j] for j in range(n))
        g = sp.Matrix(n, n, lambda j, k: sp.diff(sp.log(1 + r2), w[j], wb[k]) / (2 * sp.pi))
        det = sp.simplify(g.det())
        assert sp.simplify(det - (2 * sp.pi) ** (-n) * (1 + r2) ** (-(n + 1))) == 0
        # ω^n/n! = 2^n det g vol_0 = π^{-n}(1+|w|^2)^{-n-1} vol_0、∫_{C^n} = 1/n!
        rr = sp.symbols("r", positive=True)
        sph = 2 * sp.pi ** n / sp.factorial(n - 1)  # vol(S^{2n-1})
        integral = sp.integrate(sph * rr ** (2 * n - 1) * 2 ** n * (2 * sp.pi) ** (-n) * (1 + rr ** 2) ** (-(n + 1)), (rr, 0, sp.oo))
        assert sp.simplify(integral - sp.Rational(1, factorial(n))) == 0
    print("Fubini–Study：det g = (2π)^{-n}(1+|w|^2)^{-n-1}、∫ω_FS^n = 1（n=1,2,3）OK")


def check_hopf():
    E = Ext(2)
    x1, y1, x2, y2 = sp.symbols("x1 y1 x2 y2", real=True)
    X = [x1, y1, x2, y2]
    r2 = x1 ** 2 + y1 ** 2 + x2 ** 2 + y2 ** 2
    om0 = {(0, 1): 1, (2, 3): 1}
    omH = {k: v / r2 for k, v in om0.items()}
    def dform(f):
        out = {}
        for t, c in f.items():
            for a in range(4):
                sg, u = E.wedge_mono((a,), t)
                if sg:
                    out[u] = out.get(u, 0) + sg * sp.diff(c, X[a])
        return {k: sp.simplify(v) for k, v in out.items() if sp.simplify(v) != 0}
    dom = dform(omH)
    assert dom  # 0 でない
    theta_ = {(a,): -sp.diff(sp.log(r2), X[a]) for a in range(4)}
    rhs = E.wedge(theta_, omH)
    for key in set(dom) | set(rhs):
        assert sp.simplify(dom.get(key, 0) - rhs.get(key, 0)) == 0
    assert not dform(theta_)  # θ は閉
    print("Hopf 曲面：dω_H = θ∧ω_H、θ = -d log|z|^2 は閉、dω_H ≠ 0 OK")


def check_n2_signature():
    # 実 2 形式上の (α,β) ↦ α∧β/vol の符号 (3,3)：Λ^+ = Re/Im Λ^{2,0} ⊕ Rω、Λ^- = 実の原始的 (1,1)
    E, om, L, Lam, Hm, S = setup(2)
    idx2 = [i for i in range(E.dim) if E.deg(i) == 2]
    Q = sp.zeros(6, 6)
    for a, i in enumerate(idx2):
        for b, j in enumerate(idx2):
            sg, u = E.wedge_mono(E.basis[i], E.basis[j])
            Q[a, b] = sg if sg else 0
    ev = Q.eigenvals()
    pos = sum(m for e, m in ev.items() if e > 0)
    neg = sum(m for e, m in ev.items() if e < 0)
    assert (pos, neg) == (3, 3)
    # 原始的な (1,1) 形式は ⋆α = -α、ω と Re/Im(dz1∧dz2) は ⋆ = +1
    a11 = E.vec(E.wedge(theta(E, 0), theta(E, 1, bar=True)))
    assert S * a11 == -a11
    assert S * E.vec(om) == E.vec(om)
    a20 = E.vec(E.wedge(theta(E, 0), theta(E, 1)))
    assert S * a20 == a20
    w11 = E.vec(mono(E, [], [], [0])) - E.vec(mono(E, [], [], [1]))  # ω_1 - ω_2
    assert S * w11 == -w11
    print("n=2：実 2 形式の交叉形式の符号 (3,3)、⋆ の固有値（自己双対 = Λ^{2,0}+Λ^{0,2} 実部 ⊕ Rω）OK")


def check_problems():
    """問題 A_n2・A_lefdec・A_segre・A_curve・A_hopf の数値"""
    # A_n2 (a)
    E, om, L, Lam, Hm, S = setup(2)
    one = E.vec({(): 1})
    w = [E.vec(mono(E, [], [], [j])) for j in range(2)]
    a12 = E.vec(E.wedge(theta(E, 0), theta(E, 1, bar=True)))
    a21 = E.vec(E.wedge(theta(E, 1), theta(E, 0, bar=True)))
    for v in (a12, a21, w[0] - w[1]):
        assert Lam * v == sp.zeros(E.dim, 1)
    assert Lam * w[0] == one and Lam * E.vec(om) == 2 * one
    d22 = E.vec(E.wedge(theta(E, 1), theta(E, 1, bar=True)))
    assert sp.simplify(d22 - (-I * E.vec(om) + I * (w[0] - w[1]))) == sp.zeros(E.dim, 1)
    assert (E.vec(om).H * (w[0] - w[1]))[0] == 0
    # A_lefdec (a)：n=2,3
    for n in (2, 3):
        E, om, L, Lam, Hm, S = setup(n)
        b = E.vec(mono(E, [], [], [0])) - sp.Rational(1, n) * E.vec(om)
        assert Lam * b == sp.zeros(E.dim, 1)
        assert sp.simplify((b.H * b)[0] - (1 - sp.Rational(1, n))) == 0
    # A_lefdec (b)(c)：n=3
    E, om, L, Lam, Hm, S = setup(3)
    one = E.vec({(): 1})
    w = [E.vec(mono(E, [], [], [j])) for j in range(3)]
    w12 = E.vec(mono(E, [], [], [0, 1]))
    beta = (w[0] + w[1] - 2 * w[2]) / 3
    assert Lam * beta == sp.zeros(E.dim, 1)
    assert w12 == L * L * one / 6 + L * beta
    assert S * w12 == w[2]
    assert S * (L * L * one) == 2 * L * one and S * (L * beta) == -beta
    # A_segre (a)：|s1⊗s2|^2 = |s1|^2|s2|^2 と (c) の係数
    a0, a1, b0, b1 = sp.symbols('a0 a1 b0 b1')
    A = [a0, a1]; B = [b0, b1]
    lhs = sum((x * y) * sp.conjugate(x * y) for x in A for y in B)
    rhs = sum(x * sp.conjugate(x) for x in A) * sum(y * sp.conjugate(y) for y in B)
    assert sp.expand(lhs - rhs) == 0
    u, v = sp.symbols('u v')
    Jac = sp.Matrix([v, u, u * v]).jacobian([u, v])
    assert Jac.rank() == 2
    # A_curve (c)：g=2, d=1 の h^0(L^m)（m≥3 は h^1=0）と平面 4 次曲線の種数
    g = 2
    for m in (3, 4):
        assert m + 1 - g == m - 1  # Riemann–Roch
    assert (4 - 1) * (4 - 2) // 2 == 3 != g
    assert min(mm for mm in range(1, 20) if mm * 1 >= 2 * g + 1) == 5
    # A_hopf (c)：∫_γ θ = -log 4
    t = sp.symbols('t', real=True)
    assert sp.simplify(-sp.diff(sp.log(4 ** t), t).integrate((t, 0, 1)) + sp.log(4)) == 0
    print("問題 A_n2・A_lefdec・A_segre・A_curve・A_hopf の数値 OK")


def dim_table(n):
    rows = []
    for k in range(n + 1):
        row = []
        for p in range(k + 1):
            q = k - p
            d = comb(n, p) * comb(n, q) - (comb(n, p - 1) * comb(n, q - 1) if p >= 1 and q >= 1 else 0)
            row.append(d)
        rows.append(row)
    # Σ_k (n-k+1) dim P^k = 4^n
    tot = sum((n - k + 1) * sum(rows[k]) for k in range(n + 1))
    assert tot == 4 ** n
    return rows


if __name__ == "__main__":
    for n in (1, 2, 3):
        check_sl2(n)
    for n in (1, 2, 3):
        check_weil(n)
    for n in (1, 2, 3):
        check_primitive(n)
        check_trace(n)
    check_polymodel()
    check_kahler_identities(2)
    check_kahler_identities(3)
    check_fs()
    check_hopf()
    check_n2_signature()
    check_problems()
    for n in (2, 3, 4):
        print(f"n={n}: dim P^(p,q)（k=0..n の行、p=0..k）:", dim_table(n))
    print("すべて OK")
