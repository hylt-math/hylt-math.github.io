# ゲージ理論 第2巻 担当 B（§3〜§4）の計算の検算。python3 -I check_B.py で ALL OK を表示する
import itertools, sympy as sp
from sympy import Rational as R, I as iI

ok_all = True
def check(name, cond):
    global ok_all
    print(("OK  " if cond else "NG  ") + name)
    ok_all &= bool(cond)

# ---------------- R^4 の外積代数（基底 e_I、I は {0,1,2,3} の増加列）----------------
n = 4
basis = [I for p in range(n+1) for I in itertools.combinations(range(n), p)]
idx = {I:k for k,I in enumerate(basis)}
N = len(basis)
def deg(I): return len(I)
def perm_sign(seq):
    seq=list(seq); s=1
    for i in range(len(seq)):
        for j in range(i+1,len(seq)):
            if seq[i]>seq[j]: s=-s
            elif seq[i]==seq[j]: return 0
    return s
def ext(i):  # e^i ∧
    M = sp.zeros(N,N)
    for I in basis:
        if i in I: continue
        J = tuple(sorted((i,)+I)); M[idx[J], idx[I]] = perm_sign((i,)+I)
    return M
def iota(i):  # 内部積 ι_{e_i}
    M = sp.zeros(N,N)
    for I in basis:
        if i not in I: continue
        pos = I.index(i); J = tuple(x for x in I if x!=i)
        M[idx[J], idx[I]] = (-1)**pos
    return M
def star():
    M = sp.zeros(N,N)
    for I in basis:
        Ic = tuple(x for x in range(n) if x not in I)
        M[idx[Ic], idx[I]] = perm_sign(I+Ic)
    return M
EXT = [ext(i) for i in range(n)]; IOT = [iota(i) for i in range(n)]
c = [EXT[i]-IOT[i] for i in range(n)]      # 指数定理1 §3.7：c(v)=v∧−ι_v
ch_ = [EXT[i]+IOT[i] for i in range(n)]    # ĉ(v)=v∧+ι_v
ST = star()
eps = sp.diag(*[(-1)**deg(I) for I in basis])
m = 2
Gam = (iI**m) * c[0]*c[1]*c[2]*c[3]       # Γ = i^m c_1…c_n（指数定理1 命題 3.25）
Id = sp.eye(N)
# [1] Clifford 関係式と二つの次数づけ
check("[1] c(e_i)c(e_j)+c(e_j)c(e_i) = -2δ_ij",
      all((c[i]*c[j]+c[j]*c[i] - (-2 if i==j else 0)*Id).is_zero_matrix for i in range(n) for j in range(n)))
check("[1] Γ^2=1、ε^2=1、εΓ=Γε", (Gam*Gam-Id).is_zero_matrix and (eps*eps-Id).is_zero_matrix and (eps*Gam-Gam*eps).is_zero_matrix)
check("[1] c(e_i) は ε とも Γ とも反可換", all((c[i]*eps+eps*c[i]).is_zero_matrix and (c[i]*Gam+Gam*c[i]).is_zero_matrix for i in range(n)))
# Γ = i^{p(p-1)+m} ⋆ on Ω^p
def projdeg(p): return sp.diag(*[1 if deg(I)==p else 0 for I in basis])
check("[1] Ω^p 上 Γ = i^{p(p-1)+2}⋆（指数定理1 命題 3.25(c)、n=4）",
      all(((Gam - (iI**(p*(p-1)+2))*ST)*projdeg(p)).is_zero_matrix for p in range(5)))
signs = [sp.simplify(iI**(p*(p-1)+2)) for p in range(5)]
check("[1] 4 次元で Γ = −⋆（p=0,1,4）、+⋆（p=2,3）", signs == [-1,-1,1,1,-1])
# ⋆⋆ on Ω^p = (-1)^{p(4-p)}
check("[1] ⋆⋆ = (−1)^{p(4−p)}", all(((ST*ST - (-1)**(p*(4-p))*Id)*projdeg(p)).is_zero_matrix for p in range(5)))

# [2] 4 つの部分 E_{s,t}={ε=s, Γ=t} の次元と生成元
def eigdim(M, lam):
    return (M - lam*Id).shape[0] - (M - lam*Id).rank()
dims = {}
for s in (1,-1):
    for t in (1,-1):
        P = (Id + s*eps)/2 * (Id + t*Gam)/2
        dims[(s,t)] = P.rank()
check("[2] E_{++},E_{+-},E_{-+},E_{--} はどれも 4 次元", all(v==4 for v in dims.values()))
vol = sp.zeros(N,1); vol[idx[(0,1,2,3)]] = 1
one = sp.zeros(N,1); one[idx[()]] = 1
def vec(I): v=sp.zeros(N,1); v[idx[I]]=1; return v
# f - f vol ∈ E_{++}, f + f vol ∈ E_{+-}
check("[2] 1−vol ∈ {Γ=+1}、1+vol ∈ {Γ=−1}", (Gam*(one-vol)-(one-vol)).is_zero_matrix and (Gam*(one+vol)+(one+vol)).is_zero_matrix)
# Λ^+ basis (基礎1・ゲージ1 表 3): ω1=e12+e34, ω2=e13-e24, ω3=e14+e23 （添字は 0 始まりで 01,23 など）
wp = [vec((0,1))+vec((2,3)), vec((0,2))-vec((1,3)), vec((0,3))+vec((1,2))]
wm = [vec((0,1))-vec((2,3)), vec((0,2))+vec((1,3)), vec((0,3))-vec((1,2))]
check("[2] Λ^+ ⊂ E_{++}、Λ^- ⊂ E_{+-}", all((Gam*w-w).is_zero_matrix for w in wp) and all((Gam*w+w).is_zero_matrix for w in wm))
e1 = [vec((i,)) for i in range(4)]
check("[2] α+⋆α ∈ E_{--}、α−⋆α ∈ E_{-+}（α は 1 形式）",
      all((Gam*(a+ST*a)+(a+ST*a)).is_zero_matrix and (Gam*(a-ST*a)-(a-ST*a)).is_zero_matrix for a in e1))

# [3] 主シンボルの同一視：c(ξ)Ψ(α) = Φ(−⟨ξ,α⟩, √2(ξ∧α)^+)
xi = sp.symbols('xi0:4', real=True); al = sp.symbols('a0:4', real=True)
cxi = sum((xi[i]*c[i] for i in range(4)), sp.zeros(N,N))
alpha = sum((al[i]*e1[i] for i in range(4)), sp.zeros(N,1))
Psi = (alpha + ST*alpha)/sp.sqrt(2)
lhs = cxi*Psi
xiwal = sum((xi[i]*EXT[i] for i in range(4)), sp.zeros(N,N))*alpha
plus = (xiwal + ST*xiwal)/2
dot = sum(xi[i]*al[i] for i in range(4))
rhs = (-dot*one - (-dot)*vol)/sp.sqrt(2) + sp.sqrt(2)*plus
check("[3] c(ξ)(α+⋆α)/√2 = Φ(−⟨ξ,α⟩, √2(ξ∧α)^+)、Φ(f,ω)=(f−f vol)/√2+ω", (lhs-rhs).expand().is_zero_matrix)
# 等長性：|Φ(f,ω)|^2 = f^2 + |ω|^2、|Ψ(α)|^2 = |α|^2
f = sp.symbols('f', real=True)
Phi_f = (f*one - f*vol)/sp.sqrt(2)
check("[3] Φ・Ψ は等長", sp.simplify((Phi_f.T*Phi_f)[0]-f**2)==0 and sp.simplify((Psi.T*Psi)[0]-sum(a**2 for a in al))==0)
# もう一方の半分：E_{+-}→E_{-+}：c(ξ)(α−⋆α)/√2 = Φ'(−⟨ξ,α⟩, −√2(ξ∧α)^-)、Φ'(f,ω)=(f+f vol)/√2+ω
Psi2 = (alpha - ST*alpha)/sp.sqrt(2)
minus = (xiwal - ST*xiwal)/2
rhs2 = (-dot*one + (-dot)*vol)/sp.sqrt(2) + sp.sqrt(2)*minus
check("[3] c(ξ)(α−⋆α)/√2 = Φ'(−⟨ξ,α⟩, √2(ξ∧α)^-)、Φ'(f,ω)=(f+f vol)/√2+ω", (cxi*Psi2-rhs2).expand().is_zero_matrix)

# [4] 特性類：Â·ch_ε = e、Â·ch_Γ = Π y/tanh(y/2) = 4 + p1/3 + …
y1,y2,t = sp.symbols('y1 y2 t')
Ahat = sp.Mul(*[(y/2)/sp.sinh(y/2) for y in (y1,y2)])
chG = sp.Mul(*[sp.exp(y/2)+sp.exp(-y/2) for y in (y1,y2)])
chE = sp.Mul(*[sp.exp(y/2)-sp.exp(-y/2) for y in (y1,y2)])
def ser(expr, order=6):
    e = expr.subs({y1:t*y1, y2:t*y2})
    return sp.expand(sp.series(e, t, 0, order).removeO().subs(t,1))
check("[4] Â·ch_ε(Λ/S) = y1 y2（= Euler 形式、次数 4 だけ）", sp.simplify(ser(Ahat*chE,6) - y1*y2)==0)
sG = ser(Ahat*chG, 6)
p1 = y1**2+y2**2
low = sum(term for term in sp.Add.make_args(sG) if sp.Poly(term, y1, y2).total_degree() <= 2)
check("[4] Â·ch_Γ(Λ/S) の次数 4 以下の部分 = 4 + p1/3（次数 2 の部分は 0）", sp.expand(low - 4 - p1/3)==0)
check("[4] y/tanh(y/2) = 2 + y^2/6 − y^4/360 + …", sp.simplify(sp.series(t/sp.tanh(t/2), t, 0, 6).removeO() - (2 + t**2/6 - t**4/360))==0)
# ねじれ：次数 4 の部分
r_, ch1s, ch2s, P1, sdeg = sp.symbols('r ch1 ch2 P1 s')
prod_ = sp.expand((4 + sdeg**2*P1/3)*(r_ + sdeg*ch1s + sdeg**2*ch2s))
check("[4] [(4+p1/3)(r+ch1+ch2)]_4 = r p1/3 + 4 ch2", sp.expand(prod_.coeff(sdeg,2) - (r_*P1/3 + 4*ch2s))==0)
# ind D_A = -1/2(3χ + 3σ - 16k) = 8k - 3(χ+σ)/2
chi, sig, k, b1, bp, bm = sp.symbols('chi sigma k b1 bp bm')
indeps = 3*chi
indG = 3*sig + 4*(-4*k)
indDA = -sp.Rational(1,2)*(indeps+indG)
check("[4] ind D_A = −(3χ+3σ−16k)/2 = 8k − 3(χ+σ)/2", sp.expand(indDA - (8*k - sp.Rational(3,2)*(chi+sig)))==0)
chi4 = 2 - 2*b1 + bp + bm; sig4 = bp - bm
check("[4] (χ+σ)/2 = 1 − b1 + b+", sp.expand((chi4+sig4)/2 - (1-b1+bp))==0)
# tr(ad X ad Y) = 4 tr(XY)（ゲージ1 補題 2.11(b)）を su(2) で再確認
s1 = sp.Matrix([[iI,0],[0,-iI]]); s2 = sp.Matrix([[0,1],[-1,0]]); s3 = sp.Matrix([[0,iI],[iI,0]])
B = [s1,s2,s3]
def coords(Mx):
    a = sp.symbols('u0:3'); eqs = (a[0]*s1+a[1]*s2+a[2]*s3 - Mx)
    sol = sp.solve(list(eqs), a, dict=True)[0]; return [sol[x] for x in a]
def adm(X):
    return sp.Matrix([coords(X*b-b*X) for b in B]).T
check("[4] tr(ad X ad Y) = 4 tr(XY)（su(2)）", all(sp.simplify((adm(X)*adm(Y)).trace() - 4*(X*Y).trace())==0 for X in B for Y in B))
# ch2(ad P ⊗ C) = −(1/8π^2)tr(adF∧adF) = −4·(1/8π^2)tr(F∧F) → ∫ch2 = −4k
# 一般の複素 V：ind_C = −r(χ+σ)/2 − 2∫ch2(V)
rr, chv = sp.symbols('rr chv')
indV = -sp.Rational(1,2)*(rr*chi + rr*sig + 4*chv)
check("[4] V=ad P⊗C（r=3、∫ch2=−4k）で ind = 8k−3(χ+σ)/2", sp.expand(indV.subs({rr:3, chv:-4*k}) - (8*k - sp.Rational(3,2)*(chi+sig)))==0)
e2 = sp.symbols('e2')  # e^2 = -k
ind_triv = indV.subs({rr:1, chv:0})
ind_L2 = indV.subs({rr:1, chv:(2)**2*e2/2})   # ch2(L^2) = (2e)^2/2
check("[4] 自明係数：ind = −(χ+σ)/2 = −(1−b1+b+)", sp.expand(ind_triv.subs({chi:chi4, sig:sig4}) + (1-b1+bp))==0)
check("[4] L^2 係数（複素）：ind = 4k − (1−b1+b+)（e^2=−k）", sp.expand(ind_L2.subs({chi:chi4, sig:sig4, e2:-k}) - (4*k-(1-b1+bp)))==0)
check("[4] 実の合計：(−(1−b1+b+)) + 2(4k−(1−b1+b+)) = 8k − 3(1−b1+b+)",
      sp.expand(-(1-b1+bp) + 2*(4*k-(1-b1+bp)) - (8*k-3*(1-b1+bp)))==0)


# ---------------- [5] 計量の変分と Λ^± の動き（§4.2）----------------
# 2 形式を Λ^2 の標準基底 e^{ij}（i<j）の係数ベクトルで表す
pairs = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def levi(*ix): return perm_sign(ix)
def star2(G):
    """定数計量 G での Λ^2 上の ⋆（6×6 行列）：(⋆α)_{kl} = ½√det G α^{ij} ε_{ijkl}"""
    Gi = G.inv(); sq = sp.sqrt(G.det())
    M = sp.zeros(6,6)
    for col,(a,b) in enumerate(pairs):
        A = sp.zeros(4,4); A[a,b]=1; A[b,a]=-1
        Aup = Gi*A*Gi.T
        for row,(k_,l_) in enumerate(pairs):
            M[row,col] = sp.Rational(1,2)*sq*sum(Aup[i,j]*levi(i,j,k_,l_) for i in range(4) for j in range(4))
    return M
S0 = star2(sp.eye(4))
P_ = sp.Matrix([[1,0,0,0,0,1],[0,1,0,0,-1,0],[0,0,1,1,0,0]]).T   # ω^+_1,ω^+_2,ω^+_3（列）
M_ = sp.Matrix([[1,0,0,0,0,-1],[0,1,0,0,1,0],[0,0,1,-1,0,0]]).T  # ω^-_1,ω^-_2,ω^-_3
check("[5] 標準計量で ⋆ω^±_m = ±ω^±_m", (S0*P_-P_).is_zero_matrix and (S0*M_+M_).is_zero_matrix)
def rho(Bm):
    """Bm∈gl(4) の Λ^2 への微分としての作用：ρ(B)e^i = Σ_j B_ij e^j"""
    M = sp.zeros(6,6)
    for col,(a,b) in enumerate(pairs):
        v = {}
        for j in range(4):
            for (x,y,coef) in ((j,b,Bm[a,j]),(a,j,Bm[b,j])):
                if x==y or coef==0: continue
                sgn = 1 if x<y else -1
                key = pairs.index((min(x,y),max(x,y)))
                v[key] = v.get(key,0) + sgn*coef
        for key,val in v.items(): M[key,col] += val
    return M
Bsym = sp.Matrix(4,4, sp.symbols('b0:16'))
trB = Bsym.trace()
check("[5] ρ(B)⋆ = ⋆(tr B − ρ(B^T))（Λ^2 上、一般の B）", (rho(Bsym)*S0 - S0*(trB*sp.eye(6) - rho(Bsym.T))).expand().is_zero_matrix)
hs = sp.symbols('h0:10')
Hsym = sp.Matrix([[hs[0],hs[1],hs[2],hs[3]],[hs[1],hs[4],hs[5],hs[6]],[hs[2],hs[5],hs[7],hs[8]],[hs[3],hs[6],hs[8],hs[9]]])
H0 = Hsym - Hsym.trace()/4*sp.eye(4)
RH = rho(H0)
check("[5] H 対称・トレース 0 なら ρ(H)⋆ = −⋆ρ(H)", (RH*S0 + S0*RH).expand().is_zero_matrix)
check("[5] ρ(H) は Λ^2 の標準内積で対称", (RH - RH.T).expand().is_zero_matrix)
# ρ(H)Λ^- ⊂ Λ^+：Λ^- の像を Λ^+ 基底で表す 3×3 行列
coef_plus = lambda v: [sp.expand((P_[:,m].T*v)[0]/2) for m in range(3)]
Tmat = sp.Matrix([[coef_plus(RH*M_[:,col])[m] for col in range(3)] for m in range(3)])
check("[5] ρ(H)ω^-_l は Λ^+ に入る", all(sp.expand((RH*M_[:,col] - P_*Tmat[:,col]))==sp.zeros(6,1) for col in range(3)))
# S^2_0 (9 次元) → Hom(Λ^-,Λ^+) (9 次元) の線形写像の階数
H0vars = [hs[i] for i in range(10)]
lin = sp.Matrix([[sp.diff(Tmat[i,j], hv) for hv in H0vars] for i in range(3) for j in range(3)])
check("[5] H ↦ ρ(H)|Λ^- : S^2_0 → Hom(Λ^-,Λ^+) は同型（階数 9、核はスカラー）", lin.rank()==9)
# 実際の計量 g_t = 1 + tH で σ_t を求め、t=0 での微分が ½ρ(H_0)|Λ^- であることを確かめる（具体的な H で）
tt = sp.symbols('tt')
Hnum = sp.Matrix([[1,2,0,-1],[2,-3,1,0],[0,1,2,1],[-1,0,1,5]])
Gt = sp.eye(4) + tt*Hnum
St = star2(Gt)
# Λ^-_t ∋ φ + σ_t φ （φ∈Λ^-_0）を解く：σ_t は 3×3 行列 X、(St+1)(M_ + P_ X) = 0
# 1 次まで：X = tt X1 + O(tt^2)
X1 = sp.Matrix(3,3, sp.symbols('z0:9'))
St1 = St.applyfunc(lambda e: sp.series(e, tt, 0, 2).removeO())
E1 = ((St1 + sp.eye(6))*(M_ + P_*(tt*X1))).applyfunc(lambda e: sp.expand(e).coeff(tt,1))
solX = sp.solve(list(E1), list(X1), dict=True)[0]
X1v = X1.subs(solX)
H0num = Hnum - Hnum.trace()/4*sp.eye(4)
RHn = rho(H0num)
pred = sp.Matrix([[coef_plus(RHn*M_[:,col])[m] for col in range(3)] for m in range(3)])/2
check("[5] g_t=1+tH で σ̇ = ½ρ(H_0)|Λ^-（具体例で、トレース部分は効かない）", (X1v - pred).expand().is_zero_matrix)
# ⋆̇ = ρ(H_0)⋆
Sdot = St.applyfunc(lambda e: sp.diff(e, tt).subs(tt,0))
check("[5] ⋆̇ = ρ(H_0)⋆（Λ^2 上、具体例）", (Sdot - RHn*S0).expand().is_zero_matrix)
# 共形な変分（H=単位）では ⋆̇=0
tp = sp.symbols('tp', positive=True)
Sc = star2(sp.eye(4)*(1+tp)).applyfunc(lambda e: sp.simplify(e))
check("[5] 共形変分 g_t=(1+t)g で Λ^2 上の ⋆ は不変", (Sc - S0).is_zero_matrix)
# ρ: gl(4) → End(Λ^2) は単射
Bvars = list(Bsym)
linB = sp.Matrix([[sp.diff(e, bv) for bv in Bvars] for e in rho(Bsym)])
check("[5] ρ: gl(4) → End(Λ^2) は単射（階数 16）", linB.rank()==16)

# ---------------- [6] 点ごとの代数：⟨ω,τF⟩ = ⟨τ, Ω F^T⟩ ----------------
Om = sp.Matrix(3,3, sp.symbols('o0:9')); Fm = sp.Matrix(3,3, sp.symbols('f0:9')); tau = sp.Matrix(3,3, sp.symbols('q0:9'))
lhs6 = sum((Om[:,a].T*(tau*Fm[:,a]))[0] for a in range(3))
rhs6 = sum(tau[i,j]*(Om*Fm.T)[i,j] for i in range(3) for j in range(3))
check("[6] Σ_a⟨ω_a, τF_a⟩ = ⟨τ, ΩF^T⟩（Frobenius）", sp.expand(lhs6-rhs6)==0)
# rank(Ω)+rank(F) ≤ 3 when ΩF^T=0：例
Om_ex = sp.Matrix([[1,0,0],[0,0,0],[2,0,0]]); F_ex = sp.Matrix([[0,1,0],[0,0,1],[0,3,1]])
check("[6] ΩF^T=0 の例で rank Ω + rank F ≤ 3", (Om_ex*F_ex.T).is_zero_matrix and Om_ex.rank()+F_ex.rank()<=3)

# ---------------- [7] 可約点：重さ・次元・錐 ----------------
lam = sp.symbols('lam')
w = sp.symbols('w')
u = sp.diag(lam, 1/lam)
Xo = sp.Matrix([[0, w],[-sp.conjugate(w), 0]])
check("[7] Ad(diag(λ,λ̄)) は L^2 成分 w に λ^2 倍で作用（|λ|=1）", sp.simplify((u*Xo*u.inv())[0,1] - lam**2*w)==0)
# k=1、b1=b+=0：H^1 の複素次元 3、実 6、商の次元 5
d = lambda kk, B1, BP: 8*kk - 3*(1-B1+BP)
check("[7] b1=b+=0、k=1：dim_C H^1 = 4k−1 = 3、6−1 = 5 = d(1)", (4*1-1)==3 and 2*3-1==d(1,0,0))
check("[7] e^2=−2（k=2）の可約点：ℂ^7/U(1)、14−1 = 13 = d(2)", 2*(4*2-1)-1==d(2,0,0))
# ---------------- [8] 次元公式の例 ----------------
table = {'S4':(0,0,0),'CP2':(0,1,0),'CP2bar':(0,0,1),'S2xS2':(0,1,1),'K3':(0,3,19),'T4':(4,3,3),'CP2#CP2bar':(0,1,1)}
check("[8] S^4：d(k)=8k−3、d(1)=5、d(2)=13", d(1,0,0)==5 and d(2,0,0)==13)
check("[8] CP^2・S^2×S^2：d(k)=8k−6、d(1)=2", d(1,0,1)==2)
check("[8] K3：d(k)=8k−12、d(1)=−4、d(2)=4、d(3)=12", (d(1,0,3),d(2,0,3),d(3,0,3))==(-4,4,12))
check("[8] T^4：d(k)=8k", d(1,4,3)==8)
# χ, σ からの計算と一致
for name,(B1,BP,BM) in table.items():
    chi_ = 2-2*B1+BP+BM; sig_ = BP-BM
    assert sp.Rational(3,2)*(chi_+sig_) == 3*(1-B1+BP)
check("[8] 各例で 3(χ+σ)/2 = 3(1−b1+b+)", True)
# K3：χ=24、σ=−16
check("[8] K3：χ=24、σ=−16 から b+=3、b−=19", (2+3+19)==24 and 3-19==-16)
# 偶奇：d(k) が偶数 ⟺ 1−b1+b+ が偶数 ⟺ b+−b1 が奇数
check("[8] d(k) ≡ 1−b1+b+ (mod 2)", all((d(kk,B1,BP)-(1-B1+BP))%2==0 for kk in range(1,4) for B1 in range(4) for BP in range(4)))
# nCP^2 # m CP^2bar
check("[8] nCP^2#mCP^2bar（b1=0、b+=n）：d(k)=8k−3(1+n)", all(d(kk,0,nn)==8*kk-3*(1+nn) for kk in range(1,4) for nn in range(5)))
# ---------------- [9] CP^2 # CP^2bar の壁 ----------------
# H^2 = Zh ⊕ Zf、h^2=1、f^2=−1、H^+_g = R(h + s f)（|s|<1）。e = m h + n f が壁 ⟺ Q(e, h+sf) = m − n s = 0
walls = {}
for kk in range(1,11):
    sols = [(mm,nn) for mm in range(-12,13) for nn in range(-12,13) if nn*nn-mm*mm==kk]
    walls[kk] = sorted(set(sp.Rational(mm,nn) for (mm,nn) in sols if nn!=0))
check("[9] k=1：e=±f だけ、壁は s=0", walls[1]==[0])
check("[9] k=2：e^2=−2 となる e はない", walls[2]==[])
check("[9] k=3：e=±(h±2f)、壁は s=±1/2", walls[3]==[-sp.Rational(1,2), sp.Rational(1,2)])
check("[9] k=4：e=±2f、壁は s=0", walls[4]==[0])
check("[9] k=5：e=±(2h±3f)、壁は s=±2/3", walls[5]==[-sp.Rational(2,3), sp.Rational(2,3)])
# n^2-m^2=k の解は有限個（|n|≤(k+1)/2）
check("[9] n^2−m^2=k の整数解は有限個（(n−m)(n+m)=k）", all(all(abs(nn)<=(kk+1)//2+1 for (mm,nn) in [(a,b) for a in range(-12,13) for b in range(-12,13) if b*b-a*a==kk]) for kk in range(1,11)))
# 負定値格子：e^2=−1 の元（−I_n で 2n 個、組で n）
for nn in range(1,5):
    cnt = sum(1 for v in itertools.product(range(-2,3), repeat=nn) if -sum(x*x for x in v)==-1)
    assert cnt == 2*nn
check("[9] −I_n で e^2=−1 の元は ±(基底) の 2n 個（n=1..4）", True)

# ---------------- [10] 射影の Fredholm 性（有限次元の例）----------------
import random
random.seed(1)
def randmat(r_,c_): return sp.Matrix(r_,c_, lambda i,j: random.randint(-3,3))
Lm = randmat(4,3)*randmat(3,6)   # L: R^6→R^4、階数 3
Mm = randmat(4,2)
Tm = Lm.row_join(Mm)
kerT = Tm.nullspace()
proj = sp.Matrix.hstack(*[v[6:,:] for v in kerT]) if kerT else sp.zeros(2,0)
dimker_pi = len(kerT) - proj.rank()
check("[10] T=L+M 全射のとき dim Ker π = dim Ker L、dim Coker π = dim Coker L",
      Tm.rank()==4 and dimker_pi == 6-Lm.rank() and (2-proj.rank()) == (4-Lm.rank()))

# ---------------- [11] 問題の解答の検算（solB.tex）----------------
# 問 B_index：(b) 最小の k、(c) 't Hooft との差
check("[11] B_index(b)：K3 で d(k)≥0 の最小 k=2（d=4）、CP^2 で k=1（d=2）",
      min(kk for kk in range(1,10) if d(kk,0,3)>=0)==2 and min(kk for kk in range(1,10) if d(kk,0,1)>=0)==1)
check("[11] B_index(c)：S^4、d(1)=5=4+1、d(2)−5·2=3", d(1,0,0)==4+1 and d(2,0,0)-10==3)
# 問 B_halves：ind D_2 = (ind D_ε − ind D_τ)/2 → ind(d*⊕d^-) = −r(χ−σ)/2 + 2∫ch2
indD2 = sp.Rational(1,2)*(rr*chi - (rr*sig + 4*chv))
check("[11] B_halves(a)：−ind D_2 = −r(1−b1+b−) + 2∫ch2",
      sp.expand(-indD2.subs({chi:chi4, sig:sig4}) - (-rr*(1-b1+bm) + 2*chv))==0)
check("[11] B_halves(b)：r=3、∫ch2=−4k で −8k−3(1−b1+b−)",
      sp.expand((-rr*(1-b1+bm)+2*chv).subs({rr:3, chv:-4*k}) - (-8*k-3*(1-b1+bm)))==0)
# X̄：k ↦ −k、b+ ↔ b− で d_X̄(−k) と一致
check("[11] B_halves(b)：X̄ の次元公式 8(−k)−3(1−b1+b+(X̄)) と一致",
      sp.expand(8*(-k) - 3*(1-b1+bm) - (-8*k-3*(1-b1+bm)))==0)
check("[11] B_halves(c)：自明係数で b1 − (1+b−) = −(1−b1+b−)", sp.expand(b1-(1+bm) + (1-b1+bm))==0)
# 問 B_redcx：(a) 錐の次元
check("[11] B_redcx(a)：2(4k−1)−1 = 8k−3 = d(k)（b1=b+=0）", all(2*(4*kk-1)-1==d(kk,0,0) for kk in range(1,8)))
check("[11] B_redcx(b)：−I_1 で e^2=−1、e^2=−4 の組はそれぞれ 1 つ",
      len([mm for mm in range(1,10) if mm*mm==1])==1 and len([mm for mm in range(1,10) if mm*mm==4])==1)
# 問 B_sigma：g = λ^2 dx1^2 + …
lm = sp.symbols('lambda', positive=True)
Sg = star2(sp.diag(lm**2,1,1,1)).applyfunc(sp.simplify)
# Λ^-_g の生成元（pairs の順：01,02,03,12,13,23）
gens = [sp.Matrix([lm,0,0,0,0,-1]), sp.Matrix([0,lm,0,0,1,0]), sp.Matrix([0,0,lm,-1,0,0])]
check("[11] B_sigma(a)：λdx12−dx34、λdx13+dx24、λdx14−dx23 は ⋆_g=−1", all((Sg*v + v).applyfunc(sp.simplify).is_zero_matrix for v in gens))
check("[11] B_sigma(a)：⋆_g dx12 = λ^{-1}dx34、⋆_g dx34 = λ dx12", sp.simplify(Sg[5,0]-1/lm)==0 and sp.simplify(Sg[0,5]-lm)==0)
mu = (lm-1)/(lm+1)
check("[11] B_sigma(b)：生成元 = (λ+1)/2·(ω^-_m + μω^+_m)",
      all(sp.simplify(gens[mm] - (lm+1)/2*(M_[:,mm] + mu*P_[:,mm])).is_zero_matrix for mm in range(3)))
muv = sp.symbols('mu')
check("[11] B_sigma(b)：λ=(1+μ)/(1−μ) で μ が戻る", sp.simplify(mu.subs(lm,(1+muv)/(1-muv)) - muv)==0)
tq = sp.symbols('t_q')
dmu = sp.diff(mu.subs(lm, sp.sqrt(1+tq)), tq).subs(tq,0)
Hd = sp.diag(1,0,0,0); Hd0 = Hd - Hd.trace()/4*sp.eye(4)
pred11 = sp.Matrix([[coef_plus(rho(Hd0)*M_[:,col])[mm] for col in range(3)] for mm in range(3)])/2
check("[11] B_sigma(c)：dμ/dt = 1/4 = ½ρ(H_0) の対角成分（H=diag(1,0,0,0)）",
      sp.simplify(dmu - sp.Rational(1,4))==0 and (pred11 - sp.Rational(1,4)*sp.eye(3)).is_zero_matrix)
# 問 B_walls：H^+ = R(h+sf)、射影 P_+(h) = (h+sf)/(1−s^2)、s = −Q(P_+h, f)/Q(P_+h, h)
ss = sp.symbols('s')
Qm = sp.diag(1,-1)
v = sp.Matrix([1, ss]); hv = sp.Matrix([1,0]); fv = sp.Matrix([0,1])
Pp = (hv.T*Qm*v)[0]/(v.T*Qm*v)[0]*v
check("[11] B_walls(c)：s = −Q(P_+h,f)/Q(P_+h,h)", sp.simplify(-(Pp.T*Qm*fv)[0]/(Pp.T*Qm*hv)[0] - ss)==0)
check("[11] B_walls(b)：Q(mh+nf, h+sf) = m − ns", sp.expand((sp.Matrix([sp.Symbol('m'),sp.Symbol('n')]).T*Qm*v)[0] - (sp.Symbol('m')-sp.Symbol('n')*ss))==0)
# 問 B_nondeg：(b) 標準 instanton の V_F は 3 次元、(c) 可約なら 1 次元
Fmat = sp.eye(3)*2   # ⟨F, ω^-_n⟩ の qu_a 成分（正の関数倍を除く）：2δ_na
Omy = sp.Matrix(3,3,sp.symbols('y0:9'))
solO = sp.solve(list(Omy*Fmat.T), list(Omy), dict=True)[0]
check("[11] B_nondeg(b)：V_F = Im H（行列の階数 3）→ ΩF^T=0 なら Ω=0", Fmat.rank()==3 and Omy.subs(solO).is_zero_matrix)
Fred = sp.Matrix([[1,0,0],[0,0,0],[0,0,0]])*sp.Symbol('phi')   # 可約：su(2) の対角方向だけ
Om_red = sp.Matrix([[0,1,0],[0,0,2],[0,3,0]])                   # L^2 成分（非対角方向）だけ
check("[11] B_nondeg(c)：可約なら rank V_F ≤ 1 で、L^2 成分の ω は M=0", Fred.rank()<=1 and (Om_red*Fred.T).is_zero_matrix)

print("ALL OK" if ok_all else "SOME NG")
