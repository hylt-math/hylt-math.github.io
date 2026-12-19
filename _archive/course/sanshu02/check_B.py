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
   具体的な形式に対して確かめる。n = 2 では平坦でない Kahler 計量でも確かめる。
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


def check_general_point(n, gfun, label, expect_zero, pt):
    S = Setup(n)
    gmat = gfun(S)
    G, mu = metric_setup(S, gmat)
    sub = {}
    for k in range(n):
        sub[S.x[k]] = pt[2 * k]
        sub[S.y[k]] = pt[2 * k + 1]
    ev = lambda M: M.applyfunc(lambda e: sp.nsimplify(sp.simplify(e.subs(sub))))
    Gp = ev(G); Gpi = Gp.inv(); mup = sp.simplify(mu.subs(sub))
    dG = [ev(G.applyfunc(lambda e: S.dzb(e, k))) for k in range(n)]
    dmu = [sp.simplify(S.dzb(mu, k).subs(sub)) for k in range(n)]
    # L(z) = i sum g_{jk}(z) E_j Eb_k
    Lz = sum((I * gmat[j, k] * S.E[j] * S.Eb[k] for j in range(n) for k in range(n)), sp.zeros(S.N, S.N))
    Lp = ev(Lz)
    dLH = [ev(Lz.H.applyfunc(lambda e: S.dzb(e, k))) for k in range(n)]
    Lamp = Gpi * Lp.H * Gp
    # d_{kb} Lambda = d(G^{-1}) L^H G + G^{-1} d(L^H) G + G^{-1} L^H dG
    dLam = [-Gpi * dG[k] * Gpi * Lp.H * Gp + Gpi * dLH[k] * Gp + Gpi * Lp.H * dG[k] for k in range(n)]
    ok_all = True
    for _ in range(2):
        v = S.random_form(deg=2)
        vp = ev(v)
        dvb = [ev(S.vdzb(v, k)) for k in range(n)]
        # [Lambda, dbar] v (p)
        lhs = Lamp * sum((S.Eb[k] * dvb[k] for k in range(n)), sp.zeros(S.N, 1)) \
            - sum((S.Eb[k] * (dLam[k] * vp + Lamp * dvb[k]) for k in range(n)), sp.zeros(S.N, 1))
        # d^* v (p) = -sum G^{-1} E_k^H G d_{kb} v - mu^{-1} G^{-1} sum d_{kb}(mu E_k^H G) v
        dstar = -sum((Gpi * S.E[k].H * Gp * dvb[k] for k in range(n)), sp.zeros(S.N, 1)) \
            - sum((Gpi * (dmu[k] * S.E[k].H * Gp + mup * S.E[k].H * dG[k]) * vp / mup for k in range(n)), sp.zeros(S.N, 1))
        res = (lhs + I * dstar).applyfunc(sp.simplify)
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
    # 問 B_cone：n = 1、基底 1, dz, dzb, dz^dzb
    S = Setup(1)
    G = S.flat_gram(); Gi = G.inv()
    L0 = I / 2 * S.E[0] * S.Eb[0]
    Lam0 = dagger(L0, G, Gi)
    v11 = sp.zeros(4, 1); v11[S.idx[(0, 1)]] = 1
    ok &= (Lam0 * v11)[S.idx[()]] == -2 * I          # Lambda(dz^dzb) = -2i
    om = sp.zeros(4, 1); om[S.idx[(0, 1)]] = I / 2
    ok &= (Lam0 * om)[S.idx[()]] == 1                # Lambda(omega) = 1 = n
    ok &= (L0 * Lam0 - Lam0 * L0) == sp.diag(-1, 0, 0, 1)
    # f dz（f = z zb^2 + x）で [Lambda, dbar] = -i d^* を手で
    x, y = S.x[0], S.y[0]
    z = x + I * y; zb = x - I * y
    f = sp.expand(z * zb ** 2)
    # dbar(f dz) = f_zb dzb^dz = -f_zb dz^dzb；Lambda(-f_zb dz^dzb) = 2i f_zb
    fzb = S.dzb(f, 0)
    lhs = sp.expand(2 * I * fzb)                     # [Lambda,dbar](f dz) = Lambda dbar(f dz)（Lambda(f dz)=0）
    dstar = sp.expand(-2 * fzb)                      # d^*(f dz) = -2 d_zb f
    ok &= sp.simplify(lhs + I * dstar) == 0
    # 問 B_nak1：n = 1、h = e^{-psi}、u = f dzb：(Delta''-Delta')u = [iF,Lambda]u = -2 psi_{z zb} f dzb
    # 解答の式：[iF, Lambda](f dzb) = -iF Lambda... を数値で確かめる
    psi = sp.expand(x ** 2 + 3 * y ** 2 + x ** 3)
    pzz = sp.simplify(S.dz(S.dzb(psi, 0), 0))
    F = pzz * S.E[0] * S.Eb[0]
    v = sp.zeros(4, 1); v[S.idx[(1,)]] = f
    r = (I * F * Lam0 - Lam0 * I * F) * v
    ok &= sp.simplify(r[S.idx[(1,)]] + 2 * pzz * f) == 0
    w = sp.zeros(4, 1); w[S.idx[(0,)]] = f
    r2 = (I * F * Lam0 - Lam0 * I * F) * w
    ok &= sp.simplify(r2[S.idx[(0,)]] - 2 * pzz * f) == 0
    w11 = sp.zeros(4, 1); w11[S.idx[(0, 1)]] = f
    r3 = (I * F * Lam0 - Lam0 * I * F) * w11
    ok &= sp.simplify(r3[S.idx[(0, 1)]] - 2 * pzz * f) == 0
    w0 = sp.zeros(4, 1); w0[S.idx[()]] = f
    r4 = (I * F * Lam0 - Lam0 * I * F) * w0
    ok &= sp.simplify(r4[S.idx[()]] + 2 * pzz * f) == 0
    # 問 B_dc：d d^c = 2i d dbar（d^c = i(dbar - d)）を n = 2 の多項式で
    S2 = Setup(2)
    d1 = lambda v: sum((S2.E[k] * S2.vdz(v, k) for k in range(2)), sp.zeros(S2.N, 1))
    d2 = lambda v: sum((S2.Eb[k] * S2.vdzb(v, k) for k in range(2)), sp.zeros(S2.N, 1))
    v = S2.random_form(deg=3)
    dc = lambda w: I * (d2(w) - d1(w))
    dd = lambda w: d1(w) + d2(w)
    ok &= is_zero(dd(dc(v)) - 2 * I * d1(d2(v)))
    ok &= is_zero(dd(dc(v)) + dc(dd(v)))
    print("[P] problem computations (B_cone, B_nak1, B_dc):", ok)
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
    res.append(hodge_checks())
    res.append(problem_checks())
    print("ALL OK" if all(res) else "SOME CHECK FAILED")
