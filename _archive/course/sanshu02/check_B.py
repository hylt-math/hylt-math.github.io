#!/usr/bin/env python3
"""三種の神器 第2巻 担当 B（§3〜§4）の検算。

規約（基礎2・基礎4）：omega = i g_{jk} dz^j ^ dzb^k、C^n の標準計量で g_{jk} = (1/2) delta、
複素形式の各点の内積は実の計量を Hermite 的に延ばしたもの（第1成分で線形）、
k 形式の内積は Gram 行列式（基礎1 §6.2）。L = omega ^、Lambda = L の各点の随伴。

1. 平坦な線形代数：e_k^dagger = 2 iota_k、[Lambda_0, eb_k] = i e_k^dagger、[Lambda_0, e_k] = -i eb_k^dagger
   （n = 2, 3）。[L,Lambda] = H も確かめる（A の A:prop:sl2 との整合）。
2. C^n（n = 2, 3）の標準計量で、具体的な多項式係数の形式に対して
   [Lambda, dbar] = -i d^*、[Lambda, d] = i dbar^*、[L, dbar^*] = -i d、[L, d^*] = i dbar、
   Delta_d = 2 Delta_dbar = 2 Delta_d'（d' = partial）、Delta_dbar = (1/2) 係数ごとの Laplacian。
3. C^2 の平坦でない Kahler 計量（ポテンシャルから）について、一般の点で
   ([Lambda, dbar] + i d^*) v = 0 を、形式的随伴の局所公式（補題 B:lem:adjform）で確かめる。
   平坦でない非 Kahler の Hermite 計量では 0 にならないことも確かめる。
4. Nakano の恒等式：C^n（n = 1, 2）の標準計量、自明直線束に h = e^{-psi} を入れて、
   Delta_dbar_E - Delta_{nabla^{1,0}} = [iF, Lambda]（F = dbar d log h = d dbar psi）を
   具体的な形式に対して確かめる。n = 2 では平坦でない Kahler 計量の一般の点でも、E 係数の Kahler 恒等式
   （B:thm:BKN(a) の前半）を 1 点のジェットで確かめる（[4']。(c) は (a)(b) から代数的に出る）。
6. 問題の数値（[P3] §3、[P4] §4）。
5. Hodge 数の勘定（CP^n、トーラス、曲線、CP^1 x CP^1）と問題の数値。
"""
import itertools, random
import sympy as sp

I = sp.I
random.seed(1)


# ---------------------------------------------------------------- 外積代数
def basis(n):
    """Lambda^*(C^n)^* の基底：0..n-1 が dz^j、n..2n-1 が dzb^j。昇順のタプル。"""
    m = 2 * n
    B = []
    for k in range(m + 1):
        B += list(itertools.combinations(range(m), k))
    return B


def wedge_mat(n, a, B, idx):
    """dz^a ^（a < n）または dzb^{a-n} ^ の行列。"""
    N = len(B)
    M = sp.zeros(N, N)
    for col, A in enumerate(B):
        if a in A:
            continue
        sign = (-1) ** sum(1 for x in A if x < a)
        newA = tuple(sorted(A + (a,)))
        M[idx[newA], col] = sign
    return M


def iota_mat(n, a, B, idx):
    """基底ベクトル（dz^a の双対）の内部積。"""
    N = len(B)
    M = sp.zeros(N, N)
    for col, A in enumerate(B):
        if a not in A:
            continue
        pos = A.index(a)
        newA = A[:pos] + A[pos + 1:]
        M[idx[newA], col] = (-1) ** pos
    return M


def gram_from_1forms(Q, B):
    """1 形式の内積行列 Q[a][b] = <dz^a, dz^b>（a,b は 0..2n-1）から k 形式の Gram 行列 G を作る。
    <x, y> = y^H G x となるように G[B_idx, A_idx] = <phi_A, phi_B>。"""
    N = len(B)
    G = sp.zeros(N, N)
    for i, A in enumerate(B):
        for j, Bb in enumerate(B):
            if len(A) != len(Bb):
                continue
            if len(A) == 0:
                val = sp.Integer(1)
            else:
                val = sp.Matrix(len(A), len(A), lambda r, c: Q[A[r]][Bb[c]]).det()
            G[j, i] = val
    return G


def dagger(M, G, Ginv):
    return Ginv * M.H * G


class Setup:
    def __init__(self, n):
        self.n = n
        self.B = basis(n)
        self.idx = {A: i for i, A in enumerate(self.B)}
        self.N = len(self.B)
        self.E = [wedge_mat(n, k, self.B, self.idx) for k in range(n)]
        self.Eb = [wedge_mat(n, n + k, self.B, self.idx) for k in range(n)]
        self.io = [iota_mat(n, k, self.B, self.idx) for k in range(n)]
        self.iob = [iota_mat(n, n + k, self.B, self.idx) for k in range(n)]
        self.x = sp.symbols(f"x1:{n+1}", real=True)
        self.y = sp.symbols(f"y1:{n+1}", real=True)
        self.z = [self.x[k] + I * self.y[k] for k in range(n)]
        self.deg = sp.diag(*[len(A) for A in self.B])

    def dz(self, f, k):  # Wirtinger d/dz_k
        return (sp.diff(f, self.x[k]) - I * sp.diff(f, self.y[k])) / 2

    def dzb(self, f, k):
        return (sp.diff(f, self.x[k]) + I * sp.diff(f, self.y[k])) / 2

    def vdz(self, v, k):
        return v.applyfunc(lambda f: self.dz(f, k))

    def vdzb(self, v, k):
        return v.applyfunc(lambda f: self.dzb(f, k))

    def flat_gram(self):
        n = self.n
        Q = [[0] * (2 * n) for _ in range(2 * n)]
        for a in range(2 * n):
            Q[a][a] = 2  # |dz|^2 = |dzb|^2 = 2、dz と dzb は直交
        return gram_from_1forms(Q, self.B)

    def random_form(self, deg=2, rng=None):
        rng = rng or random
        n = self.n
        mons = []
        vars_ = list(self.x) + list(self.y)
        for d in range(deg + 1):
            for c in itertools.combinations_with_replacement(vars_, d):
                mons.append(sp.Mul(*c))
        v = sp.zeros(self.N, 1)
        for i in range(self.N):
            v[i] = sum((rng.randint(-3, 3) + I * rng.randint(-3, 3)) * m
                       for m in rng.sample(mons, min(4, len(mons))))
        return v


def simp(v):
    return v.applyfunc(lambda e: sp.simplify(sp.expand(e)))


def is_zero(v):
    return all(sp.simplify(sp.expand(e)) == 0 for e in v)


# ---------------------------------------------------------------- 1. 平坦な線形代数
def check_flat_algebra(n):
    S = Setup(n)
    G = S.flat_gram()
    Gi = G.inv()
    ok = True
    for k in range(n):
        ok &= dagger(S.E[k], G, Gi) == 2 * S.io[k]
        ok &= dagger(S.Eb[k], G, Gi) == 2 * S.iob[k]
    # 基底は直交、|dz^I ^ dzb^J|^2 = 2^{|I|+|J|}
    ok &= G == sp.diag(*[2 ** len(A) for A in S.B])
    L0 = sum((I / 2 * S.E[j] * S.Eb[j] for j in range(n)), sp.zeros(S.N, S.N))
    Lam0 = dagger(L0, G, Gi)
    ok &= Lam0 == sum((-2 * I * S.iob[j] * S.io[j] for j in range(n)), sp.zeros(S.N, S.N))
    for k in range(n):
        ok &= Lam0 * S.Eb[k] - S.Eb[k] * Lam0 == I * dagger(S.E[k], G, Gi)
        ok &= Lam0 * S.E[k] - S.E[k] * Lam0 == -I * dagger(S.Eb[k], G, Gi)
        ok &= L0 * S.E[k] == S.E[k] * L0
        ok &= L0 * S.Eb[k] == S.Eb[k] * L0
    H = S.deg - n * sp.eye(S.N)
    ok &= L0 * Lam0 - Lam0 * L0 == H
    ok &= H * L0 - L0 * H == 2 * L0
    print(f"[1] n={n}: flat algebra (adjoints, [Lam0,eb_k]=i e_k^+, [Lam0,e_k]=-i eb_k^+, [L,Lam]=H):", ok)
    return ok


# ---------------------------------------------------------------- 2. C^n の標準計量
def check_flat_identities(n, trials=2):
    S = Setup(n)
    G = S.flat_gram()
    Gi = G.inv()
    L0 = sum((I / 2 * S.E[j] * S.Eb[j] for j in range(n)), sp.zeros(S.N, S.N))
    Lam0 = dagger(L0, G, Gi)
    Ed = [dagger(M, G, Gi) for M in S.E]
    Ebd = [dagger(M, G, Gi) for M in S.Eb]

    d1 = lambda v: sum((S.E[k] * S.vdz(v, k) for k in range(n)), sp.zeros(S.N, 1))
    d2 = lambda v: sum((S.Eb[k] * S.vdzb(v, k) for k in range(n)), sp.zeros(S.N, 1))
    # 定数係数なので形式的随伴は -sum M_k^+ d_{kb}（補題 B:lem:adjform で G, mu が定数）
    d1s = lambda v: -sum((Ed[k] * S.vdzb(v, k) for k in range(n)), sp.zeros(S.N, 1))
    d2s = lambda v: -sum((Ebd[k] * S.vdz(v, k) for k in range(n)), sp.zeros(S.N, 1))
    ok = True
    for _ in range(trials):
        v = S.random_form(deg=3)
        ok &= is_zero(Lam0 * d2(v) - d2(Lam0 * v) + I * d1s(v))      # [Lam, dbar] = -i d^*
        ok &= is_zero(Lam0 * d1(v) - d1(Lam0 * v) - I * d2s(v))      # [Lam, d] = i dbar^*
        ok &= is_zero(L0 * d2s(v) - d2s(L0 * v) + I * d1(v))         # [L, dbar^*] = -i d
        ok &= is_zero(L0 * d1s(v) - d1s(L0 * v) - I * d2(v))         # [L, d^*] = i dbar
        Dd2 = d2(d2s(v)) + d2s(d2(v))
        Dd1 = d1(d1s(v)) + d1s(d1(v))
        dd = lambda w: d1(w) + d2(w)
        dds = lambda w: d1s(w) + d2s(w)
        Dd = dd(dds(v)) + dds(dd(v))
        ok &= is_zero(Dd - 2 * Dd2) and is_zero(Dd - 2 * Dd1)
        lap = v.applyfunc(lambda f: -sum(sp.diff(f, S.x[k], 2) + sp.diff(f, S.y[k], 2) for k in range(n)))
        ok &= is_zero(Dd2 - lap / 2)                                 # 基礎4 (18)
        ok &= is_zero(d1(d2s(v)) + d2s(d1(v)))                       # d dbar^* + dbar^* d = 0
    print(f"[2] n={n}: Kahler identities, Delta_d = 2 Delta_dbar = 2 Delta_d', Delta_dbar = Lap/2 on C^n:", ok)
    return ok


# ---------------------------------------------------------------- 3. 一般の点での検算（局所公式）
def metric_setup(S, gmat):
    """g_{jk}（n x n、x,y の関数）から 1 形式の内積行列・Gram 行列・mu を作る。"""
    n = S.n
    Minv = gmat.inv()
    Q = [[0] * (2 * n) for _ in range(2 * n)]
    for j in range(n):
        for l in range(n):
            Q[j][l] = Minv[l, j]            # <dz^j, dz^l> = g^{l bar j}
            Q[n + j][n + l] = Minv[j, l]    # <dzb^j, dzb^l>
    G = gram_from_1forms(Q, S.B)
    mu = 2 ** n * gmat.det()                # vol = omega^n/n! = mu dx dy
    return G, mu


def check_general_point(n, gfun, label, expect_zero, pt, trials=2):
    """1 点 p での ([Lambda, dbar] + i d^*) v を、補題 B:lem:adjform の公式で計算する。
    p での値と 1 階微分（d/dzb_k）だけが要るので、各量を「p での値 + t * (d/dzb_k の値)」の
    1 次式（t^2 は捨てる）として厳密な有理数（複素）で計算する（重い simplify を避けるため）。"""
    S = Setup(n)
    gmat = gfun(S)
    sub = {}
    for k in range(n):
        sub[S.x[k]] = pt[2 * k]
        sub[S.y[k]] = pt[2 * k + 1]
    t = sp.Symbol("t")
    val = lambda e: sp.nsimplify(sp.expand(e.subs(sub)))
    trunc = lambda e: sp.expand(e).coeff(t, 0) + t * sp.expand(e).coeff(t, 1)
    g0 = gmat.applyfunc(val)
    ok_all = True
    rng = random.Random(7)
    vs = [S.random_form(deg=2, rng=rng) for _ in range(trials)]
    res_all = []
    for v in vs:
        vp = v.applyfunc(val)
        dvb = [S.vdzb(v, k).applyfunc(val) for k in range(n)]
        lhs = sp.zeros(S.N, 1)
        dstar = sp.zeros(S.N, 1)
        for k in range(n):
            # g の p での 1 次ジェット（d/dzb_k 方向）：g0 + t * dg
            dg = gmat.applyfunc(lambda e: val(S.dzb(e, k)))
            gt = g0 + t * dg
            g0i = g0.inv()
            git = g0i - t * g0i * dg * g0i                 # (g0 + t dg)^{-1} mod t^2
            Q = [[0] * (2 * n) for _ in range(2 * n)]
            for j in range(n):
                for l in range(n):
                    Q[j][l] = git[l, j]          # <dz^j, dz^l> = g^{l bar j}（g^{-1} の成分）
                    # <dzb^j, dzb^l> = g^{j bar l}。どちらも g^{-1} の成分の関数なので、d/dzb_k は git の t の係数
            for j in range(n):
                for l in range(n):
                    Q[n + j][n + l] = git[j, l]
            G = gram_from_1forms(Q, S.B).applyfunc(trunc)
            G0 = G.applyfunc(lambda e: e.coeff(t, 0)); dG = G.applyfunc(lambda e: e.coeff(t, 1))
            mut = trunc(2 ** n * gt.det())
            mu0 = mut.coeff(t, 0); dmu = mut.coeff(t, 1)
            # L = i sum g_{jm} E_j Eb_m、L^H = -i sum conj(g_{jm}) Eb_m^T E_j^T で conj(g_{jm}) = g_{mj}（関数として）
            LHt = sum((-I * gt[m, j] * S.Eb[m].T * S.E[j].T for j in range(n) for m in range(n)), sp.zeros(S.N, S.N))
            LH0 = LHt.applyfunc(lambda e: sp.expand(e).coeff(t, 0)); dLH = LHt.applyfunc(lambda e: sp.expand(e).coeff(t, 1))
            G0i = G0.inv()
            Lam0 = G0i * LH0 * G0
            dLam = -G0i * dG * G0i * LH0 * G0 + G0i * dLH * G0 + G0i * LH0 * dG
            if k == 0:
                lhs += Lam0 * sum((S.Eb[m] * dvb[m] for m in range(n)), sp.zeros(S.N, 1))
            lhs += -S.Eb[k] * (dLam * vp + Lam0 * dvb[k])
            dstar += -G0i * S.E[k].T * G0 * dvb[k] - G0i * (dmu * S.E[k].T * G0 + mu0 * S.E[k].T * dG) * vp / mu0
        res = (lhs + I * dstar).applyfunc(lambda e: sp.nsimplify(sp.expand(e)))
        res_all.append(res)
        z = all(e == 0 for e in res)
        ok_all &= (z == expect_zero)
    print(f"[3] n={n} {label}: ([Lam,dbar] + i d^*) v = 0 at a general point is {expect_zero}:", ok_all)
    return ok_all


def kahler_metric(S):
    # ポテンシャル phi = |z|^2/2 + |z1|^4/4 + |z1 z2|^2/2 + Re(z1^2 zb2)/3、g_{jk} = d_j d_kb phi
    z1, z2 = S.z
    zb1, zb2 = sp.conjugate(z1), sp.conjugate(z2)
    phi = (z1 * zb1 + z2 * zb2) / 2 + (z1 * zb1) ** 2 / 4 + z1 * zb1 * z2 * zb2 / 2 + (z1 ** 2 * zb2 + zb1 ** 2 * z2) / 6
    phi = sp.expand(phi)
    return sp.Matrix(2, 2, lambda j, k: sp.expand(S.dz(S.dzb(phi, k), j)))


def nonkahler_metric(S):
    z1, z2 = S.z
    return sp.Matrix([[sp.Rational(1, 2), 0], [0, sp.Rational(1, 2) + sp.expand(z1 * sp.conjugate(z1))]])


# ---------------------------------------------------------------- 4. Nakano の恒等式
def check_nakano(n, psi_fun, gfun=None, trials=1):
    S = Setup(n)
    if gfun is None:
        G0 = S.flat_gram(); G0i = G0.inv(); mu = sp.Integer(1)
        gmat = sp.eye(n) / 2
    else:
        gmat = gfun(S)
        G0, mu = metric_setup(S, gmat)
        G0 = G0.applyfunc(sp.simplify); G0i = G0.inv().applyfunc(sp.simplify)
    psi = psi_fun(S)
    w = sp.exp(-psi)
    G = G0 * w
    Gi = G0i / w
    Lz = sum((I * gmat[j, k] * S.E[j] * S.Eb[k] for j in range(n) for k in range(n)), sp.zeros(S.N, S.N))
    Lam = (G0i * Lz.H * G0).applyfunc(sp.simplify)   # e^{-psi} は打ち消し合う
    A = [-S.dz(psi, k) for k in range(n)]           # A = d log h = -d psi
    Mstar = lambda M, k: (G0i * M.H * G0)            # 各点の随伴（重みは打ち消し合う）

    def Dp(v):
        return sum((S.E[k] * (S.vdz(v, k) + A[k] * v) for k in range(n)), sp.zeros(S.N, 1))

    def Dpp(v):
        return sum((S.Eb[k] * S.vdzb(v, k) for k in range(n)), sp.zeros(S.N, 1))

    def adjoint(Ms, Ns, R, v):
        """P = sum M_k d_k + sum N_k d_kb + R の形式的随伴（補題 B:lem:adjform）。"""
        out = sp.zeros(S.N, 1)
        for k in range(n):
            if Ms[k] is not None:
                X = mu * Ms[k].H * G
                out += -Gi * Ms[k].H * G * S.vdzb(v, k) - Gi * X.applyfunc(lambda e: S.dzb(e, k)) * v / mu
            if Ns[k] is not None:
                X = mu * Ns[k].H * G
                out += -Gi * Ns[k].H * G * S.vdz(v, k) - Gi * X.applyfunc(lambda e: S.dz(e, k)) * v / mu
        if R is not None:
            out += Gi * R.H * G * v
        return out

    RA = sum((A[k] * S.E[k] for k in range(n)), sp.zeros(S.N, S.N))
    Dps = lambda v: adjoint([S.E[k] for k in range(n)], [None] * n, RA, v)
    Dpps = lambda v: adjoint([None] * n, [S.Eb[k] for k in range(n)], None, v)
    F = sum((S.dz(S.dzb(psi, k), j) * S.E[j] * S.Eb[k] for j in range(n) for k in range(n)), sp.zeros(S.N, S.N))
    iF = I * F
    ok = True
    for _ in range(trials):
        v = S.random_form(deg=2)
        lhs = Dpp(Dpps(v)) + Dpps(Dpp(v)) - Dp(Dps(v)) - Dps(Dp(v))
        rhs = iF * (Lam * v) - Lam * (iF * v)
        ok &= is_zero(lhs - rhs)
        # Kahler 恒等式（E 係数）
        ok &= is_zero(Lam * Dpp(v) - Dpp(Lam * v) + I * Dps(v))
        ok &= is_zero(Lam * Dp(v) - Dp(Lam * v) - I * Dpps(v))
        # D'^2 = 0、D'D'' + D''D' = F^
        ok &= is_zero(Dp(Dp(v)))
        ok &= is_zero(Dp(Dpp(v)) + Dpp(Dp(v)) - F * v)
    tag = "flat base" if gfun is None else "Kahler base"
    print(f"[4] n={n} ({tag}), h=e^(-psi): Delta'' - Delta' = [iF, Lambda], E-Kahler identities, D'^2=0, D'D''+D''D'=F:", ok)
    return ok


def check_E_kahler_point(n, gfun, psi_fun, pt, trials=2):
    """定理 B:thm:BKN(a) の前半を、平坦でない Kahler 計量と h = e^{-psi} の直線束について 1 点で確かめる。
    正規座標も正規化された枠も使わず、補題 B:lem:adjform の一般の公式で随伴を計算する。
    1 点での値は計量・重みの 1 階微分までで決まるので、各量を p での値と d/dz_k、d/dzb_k の値で持つ。"""
    S = Setup(n)
    gmat = gfun(S)
    psi = psi_fun(S)
    sub = {}
    for k in range(n):
        sub[S.x[k]] = pt[2 * k]
        sub[S.y[k]] = pt[2 * k + 1]
    val = lambda e: sp.nsimplify(sp.expand(e.subs(sub)))
    def gram_of(gi):
        """1 形式の内積は g^{-1} の成分（<dz^j,dz^l> = g^{l bar j}、<dzb^j,dzb^l> = g^{j bar l}）。"""
        Q = [[0] * (2 * n) for _ in range(2 * n)]
        for j in range(n):
            for l in range(n):
                Q[j][l] = gi[l, j]
                Q[n + j][n + l] = gi[j, l]
        return gram_from_1forms(Q, S.B)
    t = sp.Symbol("t")
    trunc = lambda e: (lambda ee: (ee.coeff(t, 0), ee.coeff(t, 1)))(sp.expand(e))
    g0 = gmat.applyfunc(val)
    w0 = sp.exp(-val(psi))
    def jet(direction):
        """direction = ('z', k) または ('zb', k)。G、mu*w、Lambda、L^H の (値, 微分) を返す。"""
        D = S.dz if direction[0] == 'z' else S.dzb
        k = direction[1]
        dg = gmat.applyfunc(lambda e: val(D(e, k)))
        gt = g0 + t * dg
        g0i = g0.inv()
        G = gram_of(g0i - t * g0i * dg * g0i)
        G0 = G.applyfunc(lambda e: sp.expand(e).coeff(t, 0)); dG = G.applyfunc(lambda e: sp.expand(e).coeff(t, 1))
        mu0, dmu = trunc(2 ** n * gt.det())
        dpsi = val(D(psi, k))
        # mu * w の微分：(mu w)' = (mu' - mu psi') w
        mw0 = mu0 * w0; dmw = (dmu - mu0 * dpsi) * w0
        LHt = sum((-I * gt[m, j] * S.Eb[m].T * S.E[j].T for j in range(n) for m in range(n)), sp.zeros(S.N, S.N))
        LH0 = LHt.applyfunc(lambda e: sp.expand(e).coeff(t, 0)); dLH = LHt.applyfunc(lambda e: sp.expand(e).coeff(t, 1))
        G0i = G0.inv()
        Lam0 = G0i * LH0 * G0
        dLam = -G0i * dG * G0i * LH0 * G0 + G0i * dLH * G0 + G0i * LH0 * dG
        return dict(G0=G0, G0i=G0i, dG=dG, mw0=mw0, dmw=dmw, dpsi=dpsi, Lam0=Lam0, dLam=dLam)
    Jz = [jet(('z', k)) for k in range(n)]
    Jzb = [jet(('zb', k)) for k in range(n)]
    G0, G0i, Lam0 = Jz[0]['G0'], Jz[0]['G0i'], Jz[0]['Lam0']
    A = [-val(S.dz(psi, k)) for k in range(n)]           # A = d log h = -d psi（(1,0) 型）
    Abar = [sp.conjugate(a_) for a_ in A]
    ok = True
    rng = random.Random(11)
    for _ in range(trials):
        v = S.random_form(deg=2, rng=rng)
        vp = v.applyfunc(val)
        dv = [S.vdz(v, k).applyfunc(val) for k in range(n)]
        dvb = [S.vdzb(v, k).applyfunc(val) for k in range(n)]
        # [Lambda, D''] v、D'' = sum Eb_k d_kb
        LDpp = sum((Lam0 * S.Eb[k] * dvb[k] - S.Eb[k] * (Jzb[k]['dLam'] * vp + Lam0 * dvb[k]) for k in range(n)), sp.zeros(S.N, 1))
        # D'^* v：M_k = E_k、R = sum A_k E_k。重み w は G0^{-1} (.) G0 で打ち消し合い、微分の項にだけ残る
        Dps = sp.zeros(S.N, 1)
        for k in range(n):
            J = Jzb[k]
            Dps += -G0i * S.E[k].T * G0 * dvb[k]
            Dps += -G0i * (J['dmw'] * S.E[k].T * G0 + J['mw0'] * S.E[k].T * J['dG']) * vp / J['mw0']
            Dps += Abar[k] * G0i * S.E[k].T * G0 * vp
        P = (LDpp + I * Dps).applyfunc(lambda e: sp.nsimplify(sp.expand(e)))
        ok &= all(e == 0 for e in P)
        # [Lambda, D'] v、D' = sum E_k (d_k + A_k)
        LDp = sum((Lam0 * S.E[k] * (dv[k] + A[k] * vp) - S.E[k] * (Jz[k]['dLam'] * vp + Lam0 * dv[k] + A[k] * Lam0 * vp)
                   for k in range(n)), sp.zeros(S.N, 1))
        Dpps = sp.zeros(S.N, 1)
        for k in range(n):
            J = Jz[k]
            Dpps += -G0i * S.Eb[k].T * G0 * dv[k]
            Dpps += -G0i * (J['dmw'] * S.Eb[k].T * G0 + J['mw0'] * S.Eb[k].T * J['dG']) * vp / J['mw0']
        Q = (LDp - I * Dpps).applyfunc(lambda e: sp.nsimplify(sp.expand(e)))
        ok &= all(e == 0 for e in Q)
    print(f"[4'] n={n}: E-Kahler identities [Lam,D'']=-i D'^*, [Lam,D']=i D''^* at a general point (non-flat Kahler, h=e^-psi):", ok)
    return ok


# ---------------------------------------------------------------- 5. Hodge 数
def hodge_checks():
    from math import comb
    ok = True
    for n in range(1, 6):
        # CP^n
        h = [[1 if p == q else 0 for q in range(n + 1)] for p in range(n + 1)]
        for k in range(2 * n + 1):
            bk = sum(h[p][k - p] for p in range(n + 1) if 0 <= k - p <= n)
            ok &= bk == (1 if k % 2 == 0 else 0)
        # トーラス
        for k in range(2 * n + 1):
            ok &= sum(comb(n, p) * comb(n, k - p) for p in range(n + 1) if 0 <= k - p <= n) == comb(2 * n, k)
        for p in range(n + 1):
            for q in range(n + 1):
                ok &= comb(n, p) * comb(n, q) == comb(n, q) * comb(n, p) == comb(n, n - p) * comb(n, n - q)
    # CP^1 x CP^1：h^{0,0}=h^{1,1}... (h^{1,1} = 2)、b = (1,0,2,0,1)
    h = {(0, 0): 1, (1, 1): 2, (2, 2): 1}
    b = [sum(v for (p, q), v in h.items() if p + q == k) for k in range(5)]
    ok &= b == [1, 0, 2, 0, 1]
    # 曲面のトーラス（n=2）：ダイヤモンド 1;2,2;1,4,1;2,2;1、b=(1,4,6,4,1)
    d = {(p, q): comb(2, p) * comb(2, q) for p in range(3) for q in range(3)}
    ok &= [sum(v for (p, q), v in d.items() if p + q == k) for k in range(5)] == [1, 4, 6, 4, 1]
    ok &= d[(1, 1)] == 4 and d[(2, 0)] == 1
    # 曲面の符号数 sigma = sum (-1)^q h^{p,q}（C の式の確認用）：トーラス 0、CP^2 で 1
    sig = sum((-1) ** q * v for (p, q), v in d.items())
    ok &= sig == 0
    print("[5] Hodge numbers (CP^n, tori, CP^1 x CP^1):", ok)
    return ok


# ---------------------------------------------------------------- 問題の数値
def problem_checks():
    ok = True
    # ---- 問 B_cone：n = 1、基底 1, dz, dzb, dz^dzb
    S = Setup(1)
    G = S.flat_gram(); Gi = G.inv()
    L0 = I / 2 * S.E[0] * S.Eb[0]
    Lam0 = dagger(L0, G, Gi)
    v11 = sp.zeros(4, 1); v11[S.idx[(0, 1)]] = 1
    ok &= (Lam0 * v11)[S.idx[()]] == -2 * I          # Lambda(dz^dzb) = -2i
    om = sp.zeros(4, 1); om[S.idx[(0, 1)]] = I / 2
    ok &= (Lam0 * om)[S.idx[()]] == 1                # Lambda(omega) = 1 = n
    ok &= (L0 * Lam0 - Lam0 * L0) == sp.diag(-1, 0, 0, 1)
    x, y = S.x[0], S.y[0]
    z = x + I * y; zb = x - I * y
    f = sp.expand(z * zb ** 2 + x * y ** 3)
    dz1 = lambda v: S.E[0] * S.vdz(v, 0)
    dzb1 = lambda v: S.Eb[0] * S.vdzb(v, 0)
    dstar = lambda v: -2 * S.io[0] * S.vdzb(v, 0)     # (B:eq:flatadj)
    for slot, expect in (((0,), 2 * I * S.dzb(f, 0)), ((1,), 0)):
        u = sp.zeros(4, 1); u[S.idx[slot]] = f
        comm = Lam0 * dzb1(u) - dzb1(Lam0 * u)
        ok &= is_zero(comm + I * dstar(u))
        ok &= sp.simplify(comm[S.idx[()]] - expect) == 0
    # ---- 問 B_nak1：n = 1、h = e^{-psi}、iF = c omega、c = 2 psi_{z zb}
    psi = sp.expand(x ** 2 + 3 * y ** 2 + x ** 3)
    pzz = sp.simplify(S.dz(S.dzb(psi, 0), 0))
    F = pzz * S.E[0] * S.Eb[0]                         # F = d dbar psi
    c = 2 * pzz
    comm = I * F * Lam0 - Lam0 * I * F
    for slot, factor in (((), -c), ((0,), 0), ((1,), 0), ((0, 1), c)):
        u = sp.zeros(4, 1); u[S.idx[slot]] = f
        r = comm * u
        ok &= sp.simplify(r[S.idx[slot]] - factor * f) == 0 and all(sp.simplify(r[i]) == 0 for i in range(4) if i != S.idx[slot])
    # ---- 問 B_dc：n = 2、標準計量
    S2 = Setup(2)
    G2 = S2.flat_gram(); G2i = G2.inv()
    Ed = [dagger(M, G2, G2i) for M in S2.E]; Ebd = [dagger(M, G2, G2i) for M in S2.Eb]
    L2 = sum((I / 2 * S2.E[j] * S2.Eb[j] for j in range(2)), sp.zeros(S2.N, S2.N))
    Lam2 = dagger(L2, G2, G2i)
    d1 = lambda v: sum((S2.E[k] * S2.vdz(v, k) for k in range(2)), sp.zeros(S2.N, 1))
    d2 = lambda v: sum((S2.Eb[k] * S2.vdzb(v, k) for k in range(2)), sp.zeros(S2.N, 1))
    d1s = lambda v: -sum((Ed[k] * S2.vdzb(v, k) for k in range(2)), sp.zeros(S2.N, 1))
    d2s = lambda v: -sum((Ebd[k] * S2.vdz(v, k) for k in range(2)), sp.zeros(S2.N, 1))
    dc = lambda w: I * (d2(w) - d1(w))
    dcs = lambda w: -I * d2s(w) + I * d1s(w)             # (dc)^* = -i dbar^* + i d^*
    dd = lambda w: d1(w) + d2(w)
    dds = lambda w: d1s(w) + d2s(w)
    v = S2.random_form(deg=3)
    ok &= is_zero(dd(dc(v)) - 2 * I * d1(d2(v)))
    ok &= is_zero(dd(dc(v)) + dc(dd(v)))
    ok &= is_zero(dc(dc(v)))
    ok &= is_zero(dc(dcs(v)) + dcs(dc(v)) - dd(dds(v)) - dds(dd(v)))   # Delta_{dc} = Delta_d
    ok &= is_zero(L2 * dds(v) - dds(L2 * v) - dc(v))                    # [L, d^*] = dc
    ok &= is_zero(Lam2 * dd(v) - dd(Lam2 * v) + dcs(v))                 # [Lambda, d] = -(dc)^*
    g = sp.zeros(S2.N, 1); g[S2.idx[()]] = sp.expand(S2.z[0] ** 2 * sp.conjugate(S2.z[1]) * S2.x[1] + S2.y[0] ** 3)
    lapd = dd(dds(g)) + dds(dd(g))
    ok &= is_zero(lapd + Lam2 * dd(dc(g)))                               # Delta_d f = -Lambda d dc f
    ok &= is_zero(lapd + 2 * I * Lam2 * d1(d2(g)))
    lap0 = g.applyfunc(lambda e: -sum(sp.diff(e, S2.x[k], 2) + sp.diff(e, S2.y[k], 2) for k in range(2)))
    ok &= is_zero(lapd - lap0)
    # Lambda(dz^j ^ dzb^k) = -2i delta_jk
    for j in range(2):
        for k in range(2):
            w = sp.zeros(S2.N, 1); w[S2.idx[(j, 2 + k)]] = 1
            ok &= (Lam2 * w)[S2.idx[()]] == (-2 * I if j == k else 0)
    print("[P3] section-3 problems (B_cone, B_nak1, B_dc):", ok)
    return ok


def problem_checks_4():
    ok = True
    # ---- 問 B_torus：実 2 形式の (2,0) 成分
    a, b, c, d, e, f = sp.symbols("a b c d e f", real=True)
    S = Setup(2)
    # dx^j = (dz^j + dzb^j)/2、dy^j = (dz^j - dzb^j)/(2i) を 1 形式のベクトル（dz1, dz2, dzb1, dzb2 の係数）で
    dx = [sp.Matrix([1 if t == j else 0 for t in range(4)]) / 2 + sp.Matrix([1 if t == 2 + j else 0 for t in range(4)]) / 2 for j in range(2)]
    dy = [(sp.Matrix([1 if t == j else 0 for t in range(4)]) - sp.Matrix([1 if t == 2 + j else 0 for t in range(4)])) / (2 * I) for j in range(2)]
    def wedge(u, w):
        out = sp.zeros(S.N, 1)
        for p_ in range(4):
            for q_ in range(4):
                if p_ == q_:
                    continue
                A = (p_, q_)
                sign = 1 if p_ < q_ else -1
                out[S.idx[tuple(sorted(A))]] += sign * u[p_] * w[q_]
        return out
    alpha = (a * wedge(dx[0], dx[1]) + b * wedge(dy[0], dy[1]) + c * wedge(dx[0], dy[1])
             + d * wedge(dy[0], dx[1]) + e * wedge(dx[0], dy[0]) + f * wedge(dx[1], dy[1]))
    ok &= sp.simplify(alpha[S.idx[(0, 1)]] - (a - b - I * c - I * d) / 4) == 0
    ok &= sp.simplify(alpha[S.idx[(2, 3)]] - sp.conjugate((a - b - I * c - I * d) / 4)) == 0
    # omega_0 = dx1^dy1 + dx2^dy2 = (i/2) sum dz^dzb
    om = wedge(dx[0], dy[0]) + wedge(dx[1], dy[1])
    ok &= sp.simplify(om[S.idx[(0, 2)]] - I / 2) == 0 and sp.simplify(om[S.idx[(1, 3)]] - I / 2) == 0
    # (1,1) の整数類の格子：a=b、c=-d、e、f の 4 つ → 階数 4 = h^{1,1}
    from math import comb
    ok &= comb(2, 1) * comb(2, 1) == 4
    # ---- 問 B_ddbar(c)：半正定値 (b_jk) について Lambda(i b_jk dz^j ^ dzb^k) = 2 tr b（標準計量）
    G2 = S.flat_gram(); G2i = G2.inv()
    L2 = sum((I / 2 * S.E[j] * S.Eb[j] for j in range(2)), sp.zeros(S.N, S.N))
    Lam2 = dagger(L2, G2, G2i)
    rng = random.Random(3)
    for _ in range(3):
        M = sp.Matrix(2, 2, lambda r, s_: rng.randint(-3, 3) + I * rng.randint(-3, 3))
        B = M * M.H                                      # 半正定値 Hermite
        beta = sp.zeros(S.N, 1)
        for j in range(2):
            for k in range(2):
                beta[S.idx[(j, 2 + k)]] = I * B[j, k]
        val = (Lam2 * beta)[S.idx[()]]
        ok &= sp.simplify(val - 2 * B.trace()) == 0 and B.trace() >= 0
    # ---- 例 B:ex:hodgepn(4)：曲面の Euler 標数
    for (q, pg, h11, chi) in ((2, 1, 4, 0), (0, 0, 1, 3)):
        b = [1, 2 * q, 2 * pg + h11, 2 * q, 1]
        ok &= sum((-1) ** k * b[k] for k in range(5)) == chi == 2 - 4 * q + 2 * pg + h11
    print("[P4] section-4 problems (B_torus, B_ddbar, surface chi):", ok)
    return ok


if __name__ == "__main__":
    res = []
    for n in (1, 2, 3):
        res.append(check_flat_algebra(n))
    for n in (1, 2):
        res.append(check_flat_identities(n))
    res.append(check_flat_identities(3, trials=1))
    pt = [sp.Rational(1, 3), -sp.Rational(1, 2), sp.Rational(1, 4), sp.Rational(1, 5)]
    res.append(check_general_point(2, kahler_metric, "Kahler (potential)", True, pt))
    res.append(check_general_point(2, nonkahler_metric, "non-Kahler", False, pt))
    psi1 = lambda S: S.x[0] ** 2 + 3 * S.y[0] ** 2 + S.x[0] ** 3 * S.y[0]
    res.append(check_nakano(1, psi1, trials=2))
    psi2 = lambda S: S.x[0] ** 2 + 2 * S.y[1] ** 2 + S.x[0] * S.x[1] + S.y[0] ** 2 * S.x[1]
    res.append(check_nakano(2, psi2))
    res.append(check_E_kahler_point(2, kahler_metric, psi2, pt))
    res.append(hodge_checks())
    res.append(problem_checks())
    res.append(problem_checks_4())
    print("ALL OK" if all(res) else "SOME CHECK FAILED")
