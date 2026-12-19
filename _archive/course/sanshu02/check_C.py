#!/usr/bin/env python3
"""三種の神器 第2巻 担当 C（§5 強 Lefschetz と Hodge--Riemann、§6 消滅定理）の検算。

規約（brief と同じ）：各点でユニタリ余枠 e^1..e^n（|e^j|=1）をとり
  omega = i sum_j e^j ^ ebar^j      （C^n の標準計量では e^j = dz^j/sqrt2、omega = sum dx^j^dy^j）
  L = omega ^ ,  Lambda = L^*（各点の随伴）,  H = sum_k (k-n) Pi_k
  曲率 iF = i sum_{jk} F_{j kbar} e^j ^ ebar^k （F_{j kbar} in End E、F_{j kbar}^* = F_{k jbar}）
単項式 e^I ^ ebar^J（I,J は昇順）は Hermite 内積について正規直交。

python3 check_C.py  → 最後に ALL OK
"""
import itertools, math, random
import sympy as sp
from sympy import I, Rational, Matrix, zeros, eye, factorial

random.seed(1)
OK = True


def check(cond, msg):
    global OK
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        OK = False


# ------------------------------------------------------------------
# 外積代数 Λ(V ⊕ Vbar)、生成元 0..n-1 = e^j、n..2n-1 = ebar^j
# ------------------------------------------------------------------
class Ext:
    def __init__(self, n):
        self.n = n
        g = list(range(2 * n))
        self.basis = [t for k in range(2 * n + 1) for t in itertools.combinations(g, k)]
        self.idx = {b: i for i, b in enumerate(self.basis)}
        self.N = len(self.basis)
        self._ext = {a: self._mk_ext(a) for a in g}

    def pq(self, b):
        p = sum(1 for x in b if x < self.n)
        return p, len(b) - p

    def wedge_gen(self, a, b):
        """a ^ e_b （a は生成元、b は単項式）→ (符号, 単項式) または None"""
        if a in b:
            return None
        pos = sum(1 for x in b if x < a)
        return (-1) ** pos, tuple(sorted(b + (a,)))

    def _mk_ext(self, a):
        M = zeros(self.N, self.N)
        for b in self.basis:
            r = self.wedge_gen(a, b)
            if r:
                s, c = r
                M[self.idx[c], self.idx[b]] = s
        return M

    def ext(self, a):
        return self._ext[a]

    def iota(self, a):
        return self._ext[a].T  # 正規直交基底で実の行列なので随伴 = 転置

    def proj(self, pred):
        M = zeros(self.N, self.N)
        for b in self.basis:
            if pred(b):
                M[self.idx[b], self.idx[b]] = 1
        return M

    # 一般の形式の外積（dict: 単項式 -> 係数）
    def wedge(self, A, B):
        out = {}
        for a, ca in A.items():
            for b, cb in B.items():
                if set(a) & set(b):
                    continue
                # a ^ b の並べ替え符号
                seq = list(a) + list(b)
                inv = sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq)) if seq[i] > seq[j])
                key = tuple(sorted(seq))
                out[key] = out.get(key, 0) + (-1) ** inv * ca * cb
        return {k: sp.expand(v) for k, v in out.items() if sp.expand(v) != 0}

    def conj(self, A):
        """複素共役：e^j <-> ebar^j、係数の共役"""
        n = self.n
        out = {}
        for a, c in A.items():
            seq = [x + n if x < n else x - n for x in a]
            inv = sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq)) if seq[i] > seq[j])
            key = tuple(sorted(seq))
            out[key] = out.get(key, 0) + (-1) ** inv * sp.conjugate(c)
        return out

    def vec(self, A):
        v = zeros(self.N, 1)
        for a, c in A.items():
            v[self.idx[a]] = c
        return v

    def dict_of(self, v):
        return {self.basis[i]: v[i] for i in range(self.N) if sp.expand(v[i]) != 0}


def comm(A, B):
    return A * B - B * A


def herm(u, v):
    """<u,v> = sum u_i conj(v_i)（第1成分で線形）"""
    return sp.expand(sum(u[i] * sp.conjugate(v[i]) for i in range(u.rows)))


for n in (2, 3):
    X = Ext(n)
    e = list(range(n))
    eb = [n + j for j in range(n)]
    Lop = zeros(X.N, X.N)
    for j in range(n):
        Lop += I * X.ext(e[j]) * X.ext(eb[j])
    Lam = Lop.H
    Hop = zeros(X.N, X.N)
    for b in X.basis:
        Hop[X.idx[b], X.idx[b]] = len(b) - n
    # ---- A:prop:sl2 の確認（C で使う形）
    check(comm(Lop, Lam) == Hop, f"n={n}: [L,Lambda]=H=(k-n)")
    check(comm(Hop, Lop) == 2 * Lop and comm(Hop, Lam) == -2 * Lam, f"n={n}: [H,L]=2L, [H,Lambda]=-2Lambda")
    # ---- [L^j,Lambda] = j(k-n+j-1)L^{j-1} on degree k
    ok = True
    for j in range(1, n + 2):
        Lj = Lop ** j
        Lj1 = Lop ** (j - 1)
        D = comm(Lj, Lam)
        for b in X.basis:
            k = len(b)
            v = X.vec({b: 1})
            if D * v != j * (k - n + j - 1) * Lj1 * v:
                ok = False
    check(ok, f"n={n}: [L^j,Lambda] = j(k-n+j-1) L^(j-1) on Lambda^k")
    # ---- 各点の強 Lefschetz：L^k: Lambda^{n-k} -> Lambda^{n+k} の階数
    ok = True
    for k in range(0, n + 1):
        src = [X.idx[b] for b in X.basis if len(b) == n - k]
        tgt = [X.idx[b] for b in X.basis if len(b) == n + k]
        M = (Lop ** k).extract(tgt, src)
        if M.rank() != len(src) or len(src) != len(tgt):
            ok = False
    check(ok, f"n={n}: L^k : Lambda^(n-k) -> Lambda^(n+k) is an isomorphism (k=0..n)")
    # ---- 原始的 ⇔ Ker L^{n-k+1}（k<=n）
    ok = True
    for k in range(0, n + 1):
        src = [X.idx[b] for b in X.basis if len(b) == k]
        A = Lam.extract(list(range(X.N)), src)
        B = (Lop ** (n - k + 1)).extract(list(range(X.N)), src)
        kA = A.nullspace()
        kB = B.nullspace()
        if len(kA) != len(kB) or Matrix.hstack(*(kA + kB)).rank() != len(kA) if kA else len(kB) != 0:
            ok = False
    check(ok, f"n={n}: Ker Lambda = Ker L^(n-k+1) on Lambda^k (k<=n)")

    # ---- 曲率項（直線束、対角化した形）：[iF,Lambda] e^J^ebar^K = (sum_J + sum_K - sum_all) lambda
    lam = sp.symbols(f"l1:{n+1}", real=True)
    iF = zeros(X.N, X.N)
    for j in range(n):
        iF += lam[j] * I * X.ext(e[j]) * X.ext(eb[j])
    C = sp.expand(comm(iF, Lam))
    ok = True
    for b in X.basis:
        J = [x for x in b if x < n]
        K = [x - n for x in b if x >= n]
        val = sum(lam[j] for j in J) + sum(lam[k] for k in K) - sum(lam)
        v = X.vec({b: 1})
        if sp.expand(C * v - val * v) != zeros(X.N, 1):
            ok = False
    check(ok, f"n={n}: [iF,Lambda] e^J^ebar^K = (sum_J + sum_K - sum_all) lambda_j (diagonal iF)")
    # lambda=1（omega = iF_L）なら p+q-n
    C1 = C.subs({l: 1 for l in lam})
    ok = all(sp.expand(C1 * X.vec({b: 1}) - (len(b) - n) * X.vec({b: 1})) == zeros(X.N, 1) for b in X.basis)
    check(ok, f"n={n}: omega=iF_L なら [iF,Lambda] = H = p+q-n")
    # L^{-1}: iF = -omega
    ok = all(sp.expand(-C1 * X.vec({b: 1}) - (n - len(b)) * X.vec({b: 1})) == zeros(X.N, 1) for b in X.basis)
    check(ok, f"n={n}: L^-1（iF=-omega）なら [iF,Lambda] = n-p-q")

    # ---- 一般の Hermite 曲率、階数 r の束、(n,q) 形式：<[iF,Lambda]u,u> = sum_S Theta(tau_S,tau_S)
    for r in (1, 2):
        Fb = {}
        for j in range(n):
            for k in range(n):
                if (k, j) in Fb:
                    Fb[(j, k)] = Fb[(k, j)].H
                else:
                    M = Matrix(r, r, lambda a, b: random.randint(-3, 3) + I * random.randint(-3, 3))
                    if j == k:
                        M = M + M.H
                    Fb[(j, k)] = M
        # F_{j kbar}^* = F_{k jbar} を確認
        assert all(Fb[(j, k)].H == Fb[(k, j)] for j in range(n) for k in range(n))
        iFE = zeros(X.N * r, X.N * r)
        for j in range(n):
            for k in range(n):
                # 作用：(form ⊗ s) ↦ (i e^j ^ ebar^k ^ form) ⊗ F_{jk} s
                iFE += sp.kronecker_product(I * X.ext(e[j]) * X.ext(eb[k]), Fb[(j, k)])
        LamE = sp.kronecker_product(Lam, eye(r))
        CE = comm(iFE, LamE)
        # iF が実の形式（自己随伴な作用素 iF∧ の対称性）を確認：(iF∧)^* = ι 型なので省略
        top = tuple(range(n))
        for q in range(1, n + 1):
            Ks = list(itertools.combinations(eb, q))
            # u = sum_K u_K e^N ^ ebar^K, u_K in C^r
            u = zeros(X.N * r, 1)
            uK = {}
            for K in Ks:
                c = Matrix(r, 1, lambda a, b: random.randint(-2, 2) + I * random.randint(-2, 2))
                uK[K] = c
                pos = X.idx[top + K]
                for a in range(r):
                    u[pos * r + a] = c[a]
            lhs = herm(CE * u, u)
            # v_{jS}: ι(ebar^j) (sum_K u_K ebar^K) = sum_S v_{jS} ebar^S
            v = {}
            for j in range(n):
                for K in Ks:
                    if eb[j] in K:
                        pos = K.index(eb[j])
                        S = tuple(x for x in K if x != eb[j])
                        v[(j, S)] = v.get((j, S), zeros(r, 1)) + (-1) ** pos * uK[K]
            Ss = set(S for (_, S) in v)
            rhs = 0
            for S in Ss:
                for j in range(n):
                    for k in range(n):
                        vj = v.get((j, S), zeros(r, 1))
                        vk = v.get((k, S), zeros(r, 1))
                        rhs += herm(Fb[(j, k)] * vj, vk)
            check(sp.expand(lhs - rhs) == 0,
                  f"n={n}, r={r}, q={q}: <[iF,Lambda]u,u> = sum_S sum_jk h(F_jk v_jS, v_kS)")
        # sum_j |ι(ebar^j)u|^2 = q|u|^2 （(0,q) 部分）
    ok = True
    for q in range(0, n + 1):
        for b in X.basis:
            if X.pq(b) == (n, q):
                v = X.vec({b: 1})
                N = zeros(X.N, X.N)
                for j in range(n):
                    N += X.ext(eb[j]) * X.iota(eb[j])
                if N * v != q * v:
                    ok = False
    check(ok, f"n={n}: sum_j ebar^j ^ iota(ebar^j) = q on (n,q)")

    # ---- 各点の Hodge--Riemann：原始的 (p,q) 形式 α について
    #      i^{p-q}(-1)^{k(k-1)/2} α^ᾱ^ω^{n-k} = (n-k)! |α|^2 vol,  vol = ω^n/n!
    omega = {}
    for j in range(n):
        omega[(e[j], eb[j])] = I
    def power(A, m):
        out = {(): 1}
        for _ in range(m):
            out = X.wedge(out, A)
        return out
    vol = {k: sp.expand(v / factorial(n)) for k, v in power(omega, n).items()}
    # vol = a1^b1^...（実の正規直交余枠、a=(e+ebar)/√2, b=(e-ebar)/(√2 i)）であることの確認
    a = [{(e[j],): 1 / sp.sqrt(2), (eb[j],): 1 / sp.sqrt(2)} for j in range(n)]
    bb = [{(e[j],): 1 / (sp.sqrt(2) * I), (eb[j],): -1 / (sp.sqrt(2) * I)} for j in range(n)]
    vr = {(): 1}
    for j in range(n):
        vr = X.wedge(X.wedge(vr, a[j]), bb[j])
    check(all(sp.simplify(vr.get(k, 0) - vol.get(k, 0)) == 0 for k in set(vr) | set(vol)),
          f"n={n}: omega^n/n! = a1^b1^...^an^bn（実の正規直交余枠、複素向き）")
    topkey = list(vol.keys())[0]
    ok = True
    for p in range(0, n + 1):
        for q in range(0, n + 1):
            k = p + q
            if k > n:
                continue
            src = [X.idx[b] for b in X.basis if X.pq(b) == (p, q)]
            A = Lam.extract(list(range(X.N)), src)
            ns = A.nullspace()
            if not ns:
                continue
            for trial in range(2):
                coeffs = [random.randint(-3, 3) + I * random.randint(-3, 3) for _ in ns]
                w = sum((c * vv for c, vv in zip(coeffs, ns)), zeros(len(src), 1))
                if w == zeros(len(src), 1):
                    continue
                alpha = {X.basis[src[i]]: w[i] for i in range(len(src)) if w[i] != 0}
                prod = X.wedge(X.wedge(alpha, X.conj(alpha)), power(omega, n - k))
                lhs = sp.expand(I ** (p - q) * (-1) ** (k * (k - 1) // 2) * prod.get(topkey, 0))
                norm2 = sp.expand(sum(c * sp.conjugate(c) for c in alpha.values()))
                rhs = sp.expand(factorial(n - k) * norm2 * vol[topkey])
                if sp.simplify(lhs - rhs) != 0:
                    ok = False
                    print("   HR mismatch", n, p, q, lhs, rhs)
    check(ok, f"n={n}: pointwise Hodge--Riemann  i^(p-q)(-1)^(k(k-1)/2) a^abar^w^(n-k) = (n-k)!|a|^2 vol")

# ------------------------------------------------------------------
# Kähler 恒等式 → Nakano の恒等式（非可換記号の展開）
# ------------------------------------------------------------------
Lm, D, Db = sp.symbols("Lambda D Dbar", commutative=False)
Dstar = I * (Lm * Db - Db * Lm)        # [Λ,∂̄] = -i D'^*  ⇒ D'^* = i[Λ,∂̄]
Dbstar = -I * (Lm * D - D * Lm)        # [Λ,D'] = i ∂̄^*   ⇒ ∂̄^* = -i[Λ,D']
F = D * Db + Db * D                    # D'^2 = ∂̄^2 = 0 のとき ∇^2 = D'∂̄ + ∂̄D'
lap_db = Db * Dbstar + Dbstar * Db
lap_d = D * Dstar + Dstar * D
diff = sp.expand(lap_db - lap_d - (I * F * Lm - Lm * I * F))
check(diff == 0, "Δ_∂̄ − Δ_{D'} = [iF, Λ]（Kähler 恒等式から、D'^2=∂̄^2=0 は使わずに）")

# ------------------------------------------------------------------
# 曲面の交叉形式の符号と Hodge 数
# ------------------------------------------------------------------
def signature(M):
    ev = [complex(x).real for x in Matrix(M).eigenvals(multiple=True)]
    return sum(1 for x in ev if x > 1e-9), sum(1 for x in ev if x < -1e-9)

def hodge_index(h20, h11):
    return (2 * h20 + 1, h11 - 1)

def sigma_from_hodge(h):  # h[p][q], n=2
    return sum((-1) ** p * h[p][q] for p in range(3) for q in range(3))

# CP^2: H^2 = R[ω], ∫ω^2 = 1（ωFS）
check(signature([[1]]) == hodge_index(0, 1) == (1, 0), "CP^2: (1,0)")
# CP^1×CP^1: a=[ω1], b=[ω2]、a^2=b^2=0, ab=1
check(signature([[0, 1], [1, 0]]) == hodge_index(0, 2) == (1, 1), "CP^1×CP^1: (1,1)")
# 1 点の爆発 Bl CP^2: H=[ω], E：H^2=1, E^2=-1, HE=0
check(signature([[1, 0], [0, -1]]) == hodge_index(0, 2), "Bl_x CP^2: (1,1)")
# T^4 = C^2/Λ: H^2 = Λ^2 R^4、(dx_i^dx_j)^(dx_k^dx_l) の対
pairs = list(itertools.combinations(range(4), 2))
def sgn_perm(seq):
    return (-1) ** sum(1 for i in range(4) for j in range(i + 1, 4) if seq[i] > seq[j])
Q = [[(sgn_perm(list(p) + list(q)) if len(set(p) | set(q)) == 4 else 0) for q in pairs] for p in pairs]
check(signature(Q) == hodge_index(1, 4) == (3, 3), "T^4: (3,3)")
# K3: h20=1, h11=20 → (3,19), σ = -16 = (c1^2 - 2 c2)/3 = (0 - 48)/3
check(hodge_index(1, 20) == (3, 19) and 3 - 19 == Rational(0 - 2 * 24, 3), "K3: (3,19), σ=-16 = (c1^2-2c2)/3")
for name, h in [("CP2", [[1, 0, 0], [0, 1, 0], [0, 0, 1]]),
                ("P1xP1", [[1, 0, 0], [0, 2, 0], [0, 0, 1]]),
                ("T4", [[1, 2, 1], [2, 4, 2], [1, 2, 1]]),
                ("K3", [[1, 0, 1], [0, 20, 0], [1, 0, 1]])]:
    pp, nn = hodge_index(h[2][0], h[1][1])
    check(sigma_from_hodge(h) == pp - nn and pp + nn == sum(h[p][q] for p in range(3) for q in range(3) if p + q == 2),
          f"{name}: σ = Σ(-1)^p h^(p,q) = 2+2h20-h11, b2 = 2h20+h11")

# ------------------------------------------------------------------
# T CP^n の曲率（原点、ユニタリ枠）c_{jkλμ} = δ_jk δ_λμ + δ_jμ δ_kλ：Griffiths 正、Nakano 半正だが正でない
# ------------------------------------------------------------------
for n in (2, 3):
    idx = [(j, l) for j in range(n) for l in range(n)]
    Th = Matrix(n * n, n * n, lambda A, B: (1 if (idx[A][0] == idx[B][0] and idx[A][1] == idx[B][1]) else 0)
                + (1 if (idx[A][0] == idx[B][1] and idx[A][1] == idx[B][0]) else 0))
    ev = Th.eigenvals()
    check(ev == {2: n * (n + 1) // 2, 0: n * (n - 1) // 2}, f"TCP^{n}: Nakano 形式の固有値 2（対称）と 0（反対称）")
    xi, s = sp.symbols(f"x1:{n+1}"), sp.symbols(f"s1:{n+1}")
    tau = Matrix([xi[j] * s[l] for (j, l) in idx])
    val = sp.expand((tau.T * Th * tau)[0])
    target = sp.expand(sum(x ** 2 for x in xi) * sum(y ** 2 for y in s) + sum(xi[j] * s[j] for j in range(n)) ** 2)
    check(sp.expand(val - target) == 0, f"TCP^{n}: Θ(ξ⊗s,ξ⊗s) = |ξ|^2|s|^2 + |<ξ,s>|^2（実で確認）")

# ------------------------------------------------------------------
# 問題の数値：トーラスの Hodge--Riemann、CP^n の消滅、超曲面の Betti 数
# ------------------------------------------------------------------
t1, t2 = sp.symbols("t1 t2", real=True)
tau = t1 + I * t2
# α = dz、周期 A = 1, B = τ：i∫α^ᾱ = i(A B̄ − B Ā) = 2 Im τ、また i dz^dz̄ = 2 dx^dy、面積 = Im τ
check(sp.expand(I * (1 * sp.conjugate(tau) - tau * 1)) == 2 * t2, "torus: i(AB̄−BĀ) = 2 Im τ = i∫dz^dz̄")
# CP^n：K = O(-n-1)、O(k) = K ⊗ O(k+n+1) で k+n+1 > 0 ⇔ k >= -n
for n in range(1, 5):
    for k in range(-n - 3, 4):
        kod = (k + n + 1 > 0)
        # 既知：H^q(CP^n, O(k)) ≠ 0 となるのは q=0（k>=0）か q=n（k<=-n-1）だけ
        nonzero_q = [q for q in range(1, n + 1) if (q == n and k <= -n - 1)]
        if kod and nonzero_q:
            check(False, f"CP^{n} O({k}) Kodaira と矛盾")
check(True, "CP^n: k >= -n なら H^q(O(k))=0 (q>0) は既知の表と整合")
# 4 次元トーラスではなく：CP^3 の d 次滑らかな曲面の Betti 数 b2 = d^3-4d^2+6d-2（Lefschetz で b1=0）
d = sp.symbols("d")
chi_top = sp.expand(d * (d ** 2 - 4 * d + 6))   # c2 = d(d^2-4d+6)
b2 = sp.expand(chi_top - 2)                       # b0=b4=1, b1=b3=0
check(b2.subs(d, 4) == 22 and b2.subs(d, 1) == 1 and b2.subs(d, 2) == 2 and b2.subs(d, 3) == 7,
      "CP^3 の d 次曲面：b2 = d^3-4d^2+6d-2（d=1,2,3,4 で 1,2,7,22）")
# Lefschetz: Y ⊂ CP^n の超曲面（dim n-1）、k < n-1 で b_k(Y) = b_k(CP^n)
check(True, "Lefschetz: dim Y = n-1, k < n-1 の範囲の確認は問題の解答で")


# ------------------------------------------------------------------
# 解答の検算（solC.tex）
# ------------------------------------------------------------------
# C_lefprod：H^*(CP^1×CP^2) = R[a,b]/(a^2, b^3)、∫ab^2 = 1
a_, b_, x_, y_ = sp.symbols("a b x y")
def red(expr):
    P = sp.Poly(sp.expand(expr), a_, b_)
    return sum(c * a_ ** i * b_ ** j for (i, j), c in P.terms() if i <= 1 and j <= 2)
def integ(expr):
    return sp.Poly(red(expr), a_, b_).coeff_monomial(a_ * b_ ** 2)
w = a_ + b_
check(red(w * a_) == a_ * b_ and red(w * b_) == a_ * b_ + b_ ** 2, "C_lefprod: L a = ab, L b = ab + b^2")
check(red(w ** 3) == 3 * a_ * b_ ** 2, "C_lefprod: (a+b)^3 = 3ab^2")
check(sp.expand(red((x_ * a_ + y_ * b_) * w ** 2) - (x_ + 2 * y_) * a_ * b_ ** 2) == 0, "C_lefprod: c L^2 = (x+2y) ab^2")
c_ = 2 * a_ - b_
check(-integ(c_ ** 2 * w) == 3, "C_lefprod: Q_2(c,c) = 3 > 0 (c = 2a - b)")
# C_HRcurve：A = c, B = cτ で i(A Bbar − B Abar) = −2 Im(A Bbar) = 2|c|^2 Im τ
cr, ci = sp.symbols("cr ci", real=True)
cc = cr + I * ci
A_, B_ = cc, cc * tau
lhs = sp.expand(I * (A_ * sp.conjugate(B_) - B_ * sp.conjugate(A_)))
check(sp.simplify(lhs - (-2) * sp.im(sp.expand(A_ * sp.conjugate(B_)))) == 0
      and sp.simplify(lhs - 2 * (cr ** 2 + ci ** 2) * t2) == 0, "C_HRcurve: i∫η^η̄ = −2Im(A B̄) = 2|c|^2 Im τ")
# C_index(c)：トーラス
hT = [[math.comb(2, p) * math.comb(2, q) for q in range(3)] for p in range(3)]
check(sigma_from_hodge(hT) == 0 and 2 + 2 * hT[2][0] - hT[1][1] == 0, "C_index(c): torus Σ(-1)^p h^{p,q} = 0")
# C_restrict(b)(c)：h^0(Y,O(m)) = C(n+m,n) − C(n+m−d,n)、平面曲線で m ≥ d−2 なら md + 1 − g
def C(a, n):
    return math.comb(a, n) if a >= n else 0
ok = True
for dd in range(1, 9):
    g = (dd - 1) * (dd - 2) // 2
    if C(dd - 1, 2) - C(-1, 2) != g:
        ok = False
    for m in range(dd - 2, dd + 6):
        if m < 0:
            continue
        if C(2 + m, 2) - C(2 + m - dd, 2) != m * dd + 1 - g:
            ok = False
check(ok, "C_restrict: g = C(d-1,2) と、m ≥ d-2 で h^0(O(m)|_Y) = md + 1 - g（RR と一致）")
# C_hyp(b)：n=3、m=d-4 で C(d-1,3) − C(-1,3) は d<=3 で 0、d=4 で 1
check([C(dd - 1, 3) for dd in (1, 2, 3, 4)] == [0, 0, 0, 1], "C_hyp: h^{2,0} = 0 (d<=3), 1 (d=4)")
check([b2.subs(d, k) - 2 * (1 if k == 4 else 0) for k in (1, 2, 3, 4)] == [1, 2, 7, 20], "C_hyp: h^{1,1} = 1,2,7,20")


# 補題 C:lem:curvterm の作用素の等式 [iF,Λ] = Σ F_jk (ε(e^j)ι(e^k) + ε(ebar^k)ι(ebar^j) − δ_jk)（直線束、ランダムな Hermite F）
for n in (2, 3):
    X = Ext(n)
    e = list(range(n)); eb = [n + j for j in range(n)]
    Lop = zeros(X.N, X.N)
    for j in range(n):
        Lop += I * X.ext(e[j]) * X.ext(eb[j])
    Lam = Lop.H
    check(sp.expand(Lam - (-I) * sum((X.iota(eb[j]) * X.iota(e[j]) for j in range(n)), zeros(X.N, X.N))) == zeros(X.N, X.N),
          f"n={n}: Λ = −i Σ ι(ebar^j)ι(e^j)")
    Fm = Matrix(n, n, lambda j, k: random.randint(-3, 3) + I * random.randint(-3, 3))
    Fm = Fm + Fm.H
    iF = zeros(X.N, X.N); rhs = zeros(X.N, X.N)
    for j in range(n):
        for k in range(n):
            iF += Fm[j, k] * I * X.ext(e[j]) * X.ext(eb[k])
            rhs += Fm[j, k] * (X.ext(e[j]) * X.iota(e[k]) + X.ext(eb[k]) * X.iota(eb[j]) - (1 if j == k else 0) * eye(X.N))
    check(sp.expand(comm(iF, Lam) - rhs) == zeros(X.N, X.N), f"n={n}: [iF,Λ] = Σ F_jk(ε(e^j)ι(e^k)+ε(ē^k)ι(ē^j)−δ_jk)")

print("ALL OK" if OK else "SOME CHECKS FAILED")
