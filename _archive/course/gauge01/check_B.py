# ゲージ理論 第1巻 担当 B（§3〜§4）の計算の検算。python3 -W ignore check_B.py で ALL OK を表示する
import itertools, sympy as sp
from sympy import Rational as R

ok_all = True
def check(name, cond):
    global ok_all
    print(("OK  " if cond else "NG  ") + name)
    ok_all &= bool(cond)

x1,x2,x3,x4 = X = sp.symbols('x1:5', real=True)
# ---------------- 四元数（成分 (q0,q1,q2,q3) = q0+q1 i+q2 j+q3 k）----------------
def qmul(p,q):
    a0,a1,a2,a3=p; b0,b1,b2,b3=q
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
            a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
def qconj(q): return (q[0],-q[1],-q[2],-q[3])
def qadd(p,q): return tuple(a+b for a,b in zip(p,q))
def qscal(c,q): return tuple(c*a for a in q)
def qsimp(q): return tuple(sp.simplify(a) for a in q)
Z=(0,0,0,0); ONE=(1,0,0,0); I=(0,1,0,0); J=(0,0,1,0); K=(0,0,0,1)
E=[ONE,I,J,K]
def qIm(q): return (0,q[1],q[2],q[3])
def qRe(q): return q[0]

# ---------------- 四元数値の微分形式：{(i1<...<ik): quaternion} ----------------
def perm_sign(seq):
    seq=list(seq); s=1
    for i in range(len(seq)):
        for j in range(i+1,len(seq)):
            if seq[i]>seq[j]: s=-s
            elif seq[i]==seq[j]: return 0
    return s
def fadd(a,b):
    r=dict(a)
    for k,v in b.items(): r[k]=qadd(r.get(k,Z),v)
    return r
def fscal(c,a): return {k:qscal(c,v) for k,v in a.items()}
def wedge(a,b):  # 四元数の積の順序を保つ
    r={}
    for ka,va in a.items():
        for kb,vb in b.items():
            s=perm_sign(ka+kb)
            if s==0: continue
            key=tuple(sorted(ka+kb))
            r[key]=qadd(r.get(key,Z),qscal(s,qmul(va,vb)))
    return r
def dform(a):
    r={}
    for k,v in a.items():
        for i in range(4):
            if i in k: continue
            s=perm_sign((i,)+k); key=tuple(sorted((i,)+k))
            r[key]=qadd(r.get(key,Z),qscal(s,tuple(sp.diff(c,X[i]) for c in v)))
    return r
def fsimp(a): return {k:qsimp(v) for k,v in a.items() if any(sp.simplify(c)!=0 for c in v)}
def fzero(a): return all(all(sp.simplify(c)==0 for c in v) for v in a.values())
def fmap(f,a): return {k:f(v) for k,v in a.items()}
def hstar(a):  # 基礎1 命題 6.5(i)：⋆e^I = sgn(I,I^c) e^{I^c}
    r={}
    for k,v in a.items():
        kc=tuple(i for i in range(4) if i not in k)
        r[kc]=qadd(r.get(kc,Z),qscal(perm_sign(k+kc),v))
    return r
dx=[{(i,):ONE} for i in range(4)]
def qform1(qs):  # sum_a q_a dx_a
    return {(a,):qs[a] for a in range(4)}
dX={(a,):E[a] for a in range(4)}          # dx = dx1 + i dx2 + j dx3 + k dx4
dXb={(a,):qconj(E[a]) for a in range(4)}  # dx̄

# ---- [1] ρ：H → M_2(C)（H = 1·C ⊕ j·C を右 C 加群とみた左からの積）
zz,ww=sp.symbols('z w')
def rho(q):
    q0,q1,q2,q3=q
    z=q0+sp.I*q1; w=q2-sp.I*q3     # q = z + j w  （j w = j(w0+i w1) = w0 j + w1 ji = w0 j - w1 k）
    return sp.Matrix([[z,-sp.conjugate(w)],[w,sp.conjugate(z)]])
a=sp.symbols('a0:4',real=True); b=sp.symbols('b0:4',real=True)
# q = z + j w の分解の確認：z + j w を四元数で計算
def zjw(z0,z1,w0,w1): return qadd((z0,z1,0,0), qmul(J,(w0,w1,0,0)))
check("[1] q = z + j w (z=q0+i q1, w=q2-i q3)", qsimp(zjw(a[0],a[1],a[2],-a[3]))==tuple(a))
check("[1] rho は積を保つ", sp.simplify(rho(qmul(a,b))-rho(a)*rho(b))==sp.zeros(2))
check("[1] rho(i)rho(j)=rho(k)", rho(I)*rho(J)==rho(K))
check("[1] rho(k) = [[0,-i],[-i,0]]", rho(K)==sp.Matrix([[0,-sp.I],[-sp.I,0]]))
check("[1] tr rho(q) = 2 Re q", sp.simplify(rho(a).trace()-2*a[0])==0)
check("[1] det rho(q) = |q|^2", sp.simplify(rho(a).det()-sum(t**2 for t in a))==0)
check("[1] rho(q)^* = rho(q̄)", sp.simplify(rho(a).H-rho(qconj(a)))==sp.zeros(2))
ai=(0,)+a[1:]; bi=(0,)+b[1:]
check("[1] -tr(rho(a)rho(b)) = 2Re(a b̄)（a,b 純虚）", sp.simplify(-(rho(ai)*rho(bi)).trace()-2*qmul(ai,qconj(bi))[0])==0)

# ---- [2] Hodge 星（基礎1 例 6.7）と Λ±
def e2(i,j): return {(i,j):ONE}
w1p=fadd(e2(0,1),e2(2,3)); w2p=fadd(e2(0,2),fscal(-1,e2(1,3))); w3p=fadd(e2(0,3),e2(1,2))
w1m=fadd(e2(0,1),fscal(-1,e2(2,3))); w2m=fadd(e2(0,2),e2(1,3)); w3m=fadd(e2(0,3),fscal(-1,e2(1,2)))
check("[2] ⋆dx12=dx34, ⋆dx13=-dx24, ⋆dx14=dx23", hstar(e2(0,1))=={(2,3):ONE} and hstar(e2(0,2))=={(1,3):(-1,0,0,0)} and hstar(e2(0,3))=={(1,2):ONE})
check("[2] Λ+ の基底は ⋆ = +1", all(fzero(fadd(hstar(w),fscal(-1,w))) for w in [w1p,w2p,w3p]))
check("[2] Λ- の基底は ⋆ = -1", all(fzero(fadd(hstar(w),w)) for w in [w1m,w2m,w3m]))
vol4=(0,1,2,3)
check("[2] ω+_a∧ω+_b = 2δ_ab vol, ω-_a∧ω-_b = -2δ_ab vol, ω+∧ω- = 0",
      all(wedge(p,q).get(vol4,Z)[0]==(2 if i==j else 0) for i,p in enumerate([w1p,w2p,w3p]) for j,q in enumerate([w1p,w2p,w3p]))
      and all(wedge(p,q).get(vol4,Z)[0]==(-2 if i==j else 0) for i,p in enumerate([w1m,w2m,w3m]) for j,q in enumerate([w1m,w2m,w3m]))
      and all(wedge(p,q).get(vol4,Z)[0]==0 for p in [w1p,w2p,w3p] for q in [w1m,w2m,w3m]))
# δ = (-1)^{n(k+1)+1} ⋆d⋆ は n=4 で k によらず -⋆d⋆
check("[2] n=4 で (-1)^{n(k+1)+1} = -1（k=1..4）", all((-1)**(4*(k+1)+1)==-1 for k in range(1,5)))
f=[sp.Function('f%d'%i)(*X) for i in range(4)]
alpha={(i,):(f[i],0,0,0) for i in range(4)}
dstar_alpha=fscal(-1,hstar(dform(hstar(alpha))))
check("[2] -⋆d⋆(Σf_i dx_i) = -Σ∂_i f_i（基礎1 例 6.9）", sp.simplify(dstar_alpha.get((),Z)[0]+sum(sp.diff(f[i],X[i]) for i in range(4)))==0)

# ---- [3] dx̄∧dx と dx∧dx̄
lhs=wedge(dXb,dX); rhs=fscal(2,fadd(fadd(fmap(lambda v:qmul(v,I),w1m),fmap(lambda v:qmul(v,J),w2m)),fmap(lambda v:qmul(v,K),w3m)))
check("[3] dx̄∧dx = 2(i ω1- + j ω2- + k ω3-)（ASD）", fzero(fadd(lhs,fscal(-1,rhs))))
lhs=wedge(dX,dXb); rhs=fscal(-2,fadd(fadd(fmap(lambda v:qmul(v,I),w1p),fmap(lambda v:qmul(v,J),w2p)),fmap(lambda v:qmul(v,K),w3p)))
check("[3] dx∧dx̄ = -2(i ω1+ + j ω2+ + k ω3+)（SD）", fzero(fadd(lhs,fscal(-1,rhs))))
check("[3] dx∧dx = 0 の実部・dx̄∧dx は純虚", all(v[0]==0 for v in wedge(dXb,dX).values()))

# ---- 補助：|F|^2（⟨a,b⟩ = 2Re(a b̄)、2 形式の内積は基礎1）, 自己双対部分
def norm2(F):  # Σ_{I} 2|F_I|^2（正規直交基底 dx_I）
    return sum(2*sum(c**2 for c in v) for v in F.values())
def plus_part(F):  # (⟨F,ω1+⟩,⟨F,ω2+⟩,⟨F,ω3+⟩)（四元数値）
    g=lambda k: F.get(k,Z)
    return [qadd(g((0,1)),g((2,3))), qadd(g((0,2)),qscal(-1,g((1,3)))), qadd(g((0,3)),g((1,2)))]
def minus_part(F):
    g=lambda k: F.get(k,Z)
    return [qadd(g((0,1)),qscal(-1,g((2,3)))), qadd(g((0,2)),g((1,3))), qadd(g((0,3)),qscal(-1,g((1,2))))]
def curv(A): return fadd(dform(A),wedge(A,A))

xq=tuple(X); xqb=qconj(xq); r2=sum(t**2 for t in X)
# ---- [4] 標準 instanton
lam=sp.symbols('lambda',positive=True); a_=sp.symbols('c1:5',real=True)
def bpst(acen,lamb):
    xm=tuple(X[i]-acen[i] for i in range(4)); rr=sum(t**2 for t in xm)
    # A = Im((x̄-ā)dx)/(λ^2+|x-a|^2)
    return {(i,):qscal(1/(lamb**2+rr),qIm(qmul(qconj(xm),E[i]))) for i in range(4)}, rr
A0,_=bpst((0,0,0,0),1)
F0=fsimp(curv(A0))
target=fscal(1/(1+r2)**2,wedge(dXb,dX))
check("[4] F = dx̄∧dx/(1+|x|^2)^2", fzero(fadd(F0,fscal(-1,target))))
check("[4] F+ = 0", all(sp.simplify(c)==0 for q in plus_part(F0) for c in q))
check("[4] |F|^2 = 48/(1+|x|^2)^4", sp.simplify(norm2(F0)-48/(1+r2)**4)==0)
rr=sp.symbols('r',positive=True)
check("[4] ∫|F|^2 = 2π^2∫48 r^3/(1+r^2)^4 dr = 8π^2", sp.simplify(2*sp.pi**2*sp.integrate(48*rr**3/(1+rr**2)**4,(rr,0,sp.oo))-8*sp.pi**2)==0)
Aal,rra=bpst(a_,lam)
Fal=curv(Aal)
check("[4] A_{a,λ}：F = λ^2 dx̄∧dx/(λ^2+|x-a|^2)^2", fzero(fadd(Fal,fscal(-lam**2/(lam**2+rra)**2,wedge(dXb,dX)))))
# tr(F∧F) = 2Re(F∧F) = |F|^2 vol（ASD）
FF=wedge(F0,F0)
check("[4] tr(F∧F) = |F|^2 vol（ASD のとき）", sp.simplify(2*FF[vol4][0]-norm2(F0))==0)
# Im((x̄-ā)dx) の展開：⟨x,dx⟩ の部分が実部
check("[4] Re(x̄ dx) = ½ d|x|^2", all(sp.simplify(qmul(xqb,E[i])[0]-X[i])==0 for i in range(4)))

# ---- [5] 無限遠：g = x/|x|
nx=sp.sqrt(r2)
g=qscal(1/nx,xq); gi=qscal(1/nx,xqb)
gidg={(i,):qsimp(qmul(gi,tuple(sp.diff(c,X[i]) for c in g))) for i in range(4)}
check("[5] g^{-1}dg = Im(x̄dx)/|x|^2（g=x/|x|）", fzero(fadd(gidg,fscal(-1,{(i,):qscal(1/r2,qIm(qmul(xqb,E[i]))) for i in range(4)}))))
# A' = g A g^{-1} + g d(g^{-1}) = -Im(dx x̄)/(|x|^2(1+|x|^2))
gdgi={(i,):qmul(g,tuple(sp.diff(c,X[i]) for c in gi)) for i in range(4)}
Ap=fadd({k:qmul(qmul(g,v),gi) for k,v in A0.items()},gdgi)
Ap_t={(i,):qscal(-1/(r2*(1+r2)),qIm(qmul(E[i],xqb))) for i in range(4)}
check("[5] g A g^{-1} + g dg^{-1} = -Im(dx x̄)/(|x|^2(1+|x|^2))", fzero(fadd(Ap,fscal(-1,Ap_t))))
# y = x^{-1} = x̄/|x|^2 での引き戻し：Im(ȳ dy)/(1+|y|^2) になる
Y=sp.symbols('y1:5',real=True); ry2=sum(t**2 for t in Y)
xofy=qscal(1/ry2,qconj(Y))  # x = y^{-1}
# A'(x) = Σ_i A'_i(x) dx_i,  dx_i = Σ_j ∂x_i/∂y_j dy_j
subsx=dict(zip(X,xofy))
Apy={}
for jj in range(4):
    tot=Z
    for ii in range(4):
        tot=qadd(tot,qscal(sp.diff(xofy[ii],Y[jj]),tuple(c.subs(subsx) for c in Ap_t[(ii,)])))
    Apy[(jj,)]=qsimp(tot)
target={(j,):qscal(1/(1+ry2),qIm(qmul(qconj(Y),E[j]))) for j in range(4)}
check("[5] y = x^{-1} で A' = Im(ȳdy)/(1+|y|^2)", all(sp.simplify(Apy[k][c]-target[k][c])==0 for k in target for c in range(4)))
Jac=sp.Matrix(4,4,lambda i,j: sp.diff(xofy[i],Y[j]))
check("[5] x ↦ x^{-1} は向きを保つ（det > 0）", sp.simplify(Jac.det()*ry2**4)==1)
check("[5] x^{-1} = x̄/|x|^2：x·x̄/|x|^2 = 1", qsimp(qmul(xq,qscal(1/r2,xqb)))==ONE)

# ---- [6] 立体射影 σ(x) = (2x, |x|^2-1)/(1+|x|^2)
sig=[2*X[i]/(1+r2) for i in range(4)]+[(r2-1)/(1+r2)]
G=sp.Matrix(4,4,lambda i,j: sum(sp.diff(s,X[i])*sp.diff(s,X[j]) for s in sig))
check("[6] σ^*g_{S^4} = 4|dx|^2/(1+|x|^2)^2", sp.simplify(G-4/(1+r2)**2*sp.eye(4))==sp.zeros(4))
check("[6] |σ| = 1", sp.simplify(sum(s**2 for s in sig)-1)==0)
# 対極からの立体射影 σ'(u) = (2u,1-|u|^2)/(1+|u|^2)、σ(x)=σ'(ȳ) with y=x^{-1}
ybar=qconj(tuple(qscal(1/r2,xqb)))  # ȳ = x/|x|^2
ru=sum(t**2 for t in ybar)
sigp=[2*ybar[i]/(1+ru) for i in range(4)]+[(1-ru)/(1+ru)]
check("[6] σ(x) = σ'(ȳ)（y = x^{-1}）", all(sp.simplify(s-t)==0 for s,t in zip(sig,sigp)))
# 体積 vol(S^4)=8π^2/3（参考）
check("[6] ∫ 16/(1+r^2)^4 dvol_R4 = 8π^2/3 = vol(S^4)", sp.simplify(2*sp.pi**2*sp.integrate(16*rr**3/(1+rr**2)**4,(rr,0,sp.oo))-sp.Rational(8,3)*sp.pi**2)==0)


# ---- [7] 't Hooft の仮設 A_φ = ½ Im(dx \overline{∇ log φ})
phi=sp.Function('phi')(*X)
def thooft(ph):
    ell=sp.log(ph)
    gradb=qconj(tuple(sum(E[bb][c]*sp.diff(ell,X[bb]) for bb in range(4)) for c in range(4)))
    return {(aa,):qscal(R(1,2),qIm(qmul(E[aa],gradb))) for aa in range(4)}
Fphi=curv(thooft(phi))
lap0=lambda h: sum(sp.diff(h,t,2) for t in X)
P=plus_part(Fphi)
check("[7] ⟨F_{A_φ},ω_m+⟩ = e_m Σ∂²φ/(2φ)（m=1,2,3）",
      all(sp.simplify(P[m][c]-(E[m+1][c]*lap0(phi)/(2*phi)))==0 for m in range(3) for c in range(4)))
# η 行列（ω_m+ = Σ_{a<b} η^m_ab dx_ab）と σ_ab = Im(e_a ē_b) = -Σ e_m η^m_ab
def etam(pairs):
    M=sp.zeros(4)
    for (i,j,s) in pairs: M[i,j]=s; M[j,i]=-s
    return M
eta=[etam([(0,1,1),(2,3,1)]), etam([(0,2,1),(1,3,-1)]), etam([(0,3,1),(1,2,1)])]
check("[7] (η^m)^2 = -1", all(e*e==-sp.eye(4) for e in eta))
check("[7] η^1η^2 = -η^3, η^2η^3 = -η^1, η^3η^1 = -η^2", eta[0]*eta[1]==-eta[2] and eta[1]*eta[2]==-eta[0] and eta[2]*eta[0]==-eta[1])
check("[7] σ_ab = Im(e_a ē_b) = -Σ_m e_m η^m_ab",
      all(qIm(qmul(E[aa],qconj(E[bb])))==tuple(-sum(E[m+1][c]*eta[m][aa,bb] for m in range(3)) for c in range(4)) for aa in range(4) for bb in range(4)))
# A_φ の成分：A_a = ½ Σ_b σ_ab ℓ_b
# k=1：φ = 1 + λ^2/|x-a|^2 は A_{a,λ} を g=(x-a)/|x-a| でゲージ変換したもの
xm=tuple(X[i]-a_[i] for i in range(4)); rxa=sum(t**2 for t in xm)
phi1=1+lam**2/rxa
Ath=thooft(phi1)
gg=qscal(1/sp.sqrt(rxa),xm); ggi=qscal(1/sp.sqrt(rxa),qconj(xm))
Aal,_=bpst(a_,lam)
Agauge=fadd({k:qmul(qmul(gg,v),ggi) for k,v in Aal.items()},{(i,):qmul(gg,tuple(sp.diff(c,X[i]) for c in ggi)) for i in range(4)})
check("[7] φ=1+λ^2/|x-a|^2：A_φ = g A_{a,λ} g^{-1} + g d g^{-1}（g=(x-a)/|x-a|）",
      all(sp.simplify(Ath[k][c]-Agauge[k][c])==0 for k in Ath for c in range(4)))
# 除去の恒等式：ψ = 1 + |y|^2 τ のとき ȳ dy ∇̄ψ y/|y|^2 = 2τ ȳ dy + ȳ dy ∇̄τ y
tau=sp.Function('tau')(*X)
psi=1+r2*tau
gradb_psi=qconj(tuple(sum(E[bb][c]*sp.diff(psi,X[bb]) for bb in range(4)) for c in range(4)))
gradb_tau=qconj(tuple(sum(E[bb][c]*sp.diff(tau,X[bb]) for bb in range(4)) for c in range(4)))
okr=True
for aa in range(4):
    lhs=qscal(1/r2,qmul(qmul(qmul(xqb,E[aa]),gradb_psi),xq))
    rhs=qadd(qscal(2*tau,qmul(xqb,E[aa])),qmul(qmul(qmul(xqb,E[aa]),gradb_tau),xq))
    okr&=all(sp.simplify(l-r_)==0 for l,r_ in zip(lhs,rhs))
check("[7] ȳ dy ∇̄ψ y/|y|^2 = 2τ ȳdy + ȳ dy ∇̄τ y（ψ=1+|y|^2τ）", okr)
check("[7] ∇̄(|y|^2) = 2ȳ", qconj(tuple(sum(E[bb][c]*sp.diff(r2,X[bb]) for bb in range(4)) for c in range(4)))==qscal(2,xqb))
# 反転：ψ(y)=φ(y^{-1}) なら \overline{∇_xφ} = -y \overline{∇_yψ} y（x = y^{-1}）
ph2=sp.Function('phi2')
Yq=tuple(Y)
xofy=qscal(1/ry2,qconj(Yq))
psiY=ph2(*xofy)
grad_ybar=qconj(tuple(sum(E[bb][c]*sp.diff(psiY,Y[bb]) for bb in range(4)) for c in range(4)))
Xs=sp.symbols('u1:5',real=True)
grad_xbar=qconj(tuple(sum(E[bb][c]*sp.diff(ph2(*Xs),Xs[bb]) for bb in range(4)) for c in range(4)))
grad_xbar=tuple(c.subs(dict(zip(Xs,xofy))) for c in grad_xbar)
rhs=qscal(-1,qmul(qmul(Yq,grad_ybar),Yq))
check("[7] \\overline{∇_xφ} = -y \\overline{∇_yψ} y", all(sp.simplify((l-r_).doit())==0 for l,r_ in zip(grad_xbar,rhs)))
# A_φ の y 座標での形 = g^{-1} A_ψ g, g = y/|y|（数値の φ で確かめる）
ph_test=1+2/((X[0]-1)**2+X[1]**2+X[2]**2+X[3]**2)+3/(X[0]**2+(X[1]+1)**2+X[2]**2+(X[3]-2)**2)
Ax=thooft(ph_test)
subsx=dict(zip(X,xofy))
Ay={}
for jj in range(4):
    tot=Z
    for ii in range(4):
        tot=qadd(tot,qscal(sp.diff(xofy[ii],Y[jj]),tuple(c.subs(subsx) for c in Ax[(ii,)])))
    Ay[(jj,)]=tot
psi_t=ph_test.subs(subsx)
ellp=sp.log(psi_t)
gradb=qconj(tuple(sum(E[bb][c]*sp.diff(ellp,Y[bb]) for bb in range(4)) for c in range(4)))
Apsi={(aa,):qscal(R(1,2),qIm(qmul(E[aa],gradb))) for aa in range(4)}
gy=qscal(1/sp.sqrt(ry2),Yq); gyi=qscal(1/sp.sqrt(ry2),qconj(Yq))
pt={Y[0]:R(1,3),Y[1]:R(-2,5),Y[2]:R(1,7),Y[3]:R(3,4)}
okinv=True
for k in Ay:
    lhs=[sp.N(c.subs(pt)) for c in Ay[k]]
    rhs=[sp.N(c.subs(pt)) for c in qmul(qmul(gyi,Apsi[k]),gy)]
    okinv&=all(abs(l-r_)<1e-12 for l,r_ in zip(lhs,rhs))
check("[7] ι^*A_φ = g^{-1} A_ψ g（g=y/|y|、数値の点で）", okinv)
# Chern–Simons：h=ȳ のとき S^3 上 tr((h^{-1}dh)^3) = 12 vol、∫ = 24π^2
# 点 y=1 で h^{-1}dh = -(Maurer–Cartan) on Im H：(a∧a∧a)(i,j,k) = Σ sgn σ e_σ1 e_σ2 e_σ3
tot=Z
for perm in itertools.permutations(range(3)):
    s=perm_sign(perm); vs=[ [I,J,K][p] for p in perm]
    tot=qadd(tot,qscal(s,qmul(qmul(vs[0],vs[1]),vs[2])))
check("[7] Maurer–Cartan：(θ∧θ∧θ)(i,j,k) = -6（四元数）, tr = -12", tot==(-6,0,0,0))
# S^3 の各点 p で tr((y dȳ)^3)(v1,v2,v3) = 12 det(p,v1,v2,v3)（＝12 vol_{S^3}(v1,v2,v3)）を有理点で確かめる
def h_inv_dh_eval(p,v): return qmul(p,qconj(v))   # h^{-1}dh(v) = y v̄（|y|=1）
def trcube(p,vs):
    t=Z
    for perm in itertools.permutations(range(3)):
        m=qmul(qmul(h_inv_dh_eval(p,vs[perm[0]]),h_inv_dh_eval(p,vs[perm[1]])),h_inv_dh_eval(p,vs[perm[2]]))
        t=qadd(t,qscal(perm_sign(perm),m))
    return 2*t[0]
okc=True
for p in [(R(1,2),R(1,2),R(1,2),R(1,2)),(R(3,5),R(4,5),0,0),(R(2,7),R(3,7),R(6,7),0),(R(1,3),R(2,3),R(2,3),0)]:
    pv=sp.Matrix(p)
    for trial in [((1,2,0,-1),(0,1,3,1),(2,-1,1,0)),((1,0,0,0),(0,1,0,0),(0,0,1,1))]:
        vs=[]
        for w in trial:   # 接ベクトルに射影
            wv=sp.Matrix(w); wv=wv-(wv.dot(pv))*pv; vs.append(tuple(wv))
        lhs=sp.simplify(trcube(p,vs)); rhs=12*sp.Matrix([list(p)]+[list(v) for v in vs]).det()
        okc&=sp.simplify(lhs-rhs)==0
check("[7] S^3 上 tr((h^{-1}dh)^3) = 12 vol（h(y)=ȳ）、よって ∫ = 12·2π^2 = 24π^2", okc)


# ---- [8] ADHM
def qinv(q):
    n=sum(c**2 for c in q); return qscal(1/n,qconj(q))
def mat_conjT(M): return [[qconj(M[i][j]) for i in range(len(M))] for j in range(len(M[0]))]
def matmul(M,N):
    return [[ (lambda s: s)(sum_q([qmul(M[i][l],N[l][j]) for l in range(len(N))])) for j in range(len(N[0]))] for i in range(len(M))]
def sum_q(lst):
    t=Z
    for q in lst: t=qadd(t,q)
    return t
def adhm_conn(w):  # w: 縦ベクトル（四元数のリスト）, A = Im(w^* dw)/|w|^2
    n2=sum(sum(c**2 for c in q) for q in w)
    A={}
    for aa in range(4):
        tot=sum_q([qmul(qconj(q),tuple(sp.diff(c,X[aa]) for c in q)) for q in w])
        A[(aa,)]=qscal(1/n2,qIm(tot))
    return A
# k=1：Δ = (λ ; x̄-ā)、核の元 w = (-(x-a), λ)
Ak1=adhm_conn([qscal(-1,xm),(lam,0,0,0)])
check("[8] k=1 の ADHM：A = Im((x̄-ā)dx)/(λ^2+|x-a|^2) = A_{a,λ}", all(sp.simplify(Ak1[k][c]-Aal[k][c])==0 for k in Ak1 for c in range(4)))
# k=2：Δ = a - b x̄,  a = [[λ1,λ2],[-ā1,0],[0,-ā2]], b = [[0,0],[-1,0],[0,-1]]
l1,l2=R(1),R(2); A1=(R(1),R(0),R(1,2),R(0)); A2=(R(-1),R(1),R(0),R(1,3))
amat=[[(l1,0,0,0),(l2,0,0,0)],[qscal(-1,qconj(A1)),Z],[Z,qscal(-1,qconj(A2))]]
bmat=[[Z,Z],[(-1,0,0,0),Z],[Z,(-1,0,0,0)]]
Delta=[[qadd(amat[i][j],qscal(-1,qmul(bmat[i][j],xqb))) for j in range(2)] for i in range(3)]
DD=matmul(mat_conjT(Delta),Delta)
check("[8] k=2 の例：Δ^*Δ は実行列", all(sp.simplify(c)==0 for row in DD for q in row for c in q[1:]))
# 核：λ1 w0 + (x-a1) w1 = 0, λ2 w0 + (x-a2) w2 = 0
w=[ONE, qscal(-l1,qinv(tuple(X[i]-A1[i] for i in range(4)))), qscal(-l2,qinv(tuple(X[i]-A2[i] for i in range(4))))]
DTw=matmul(mat_conjT(Delta),[[q] for q in w])
check("[8] k=2：Δ^* w = 0", all(sp.simplify(c)==0 for row in DTw for q in row for c in q))
Ak2=adhm_conn(w); Fk2=curv(Ak2)
pts=[{X[0]:R(1,3),X[1]:R(1,5),X[2]:R(-1,2),X[3]:R(2,3)},{X[0]:R(-2),X[1]:R(1,7),X[2]:R(3,2),X[3]:R(-1,4)}]
P2=plus_part(Fk2)
check("[8] k=2：F+ = 0（2 点で数値）", all(abs(sp.N(c.subs(pt)))<1e-12 for pt in pts for q in P2 for c in q))
# F = v^* b f dx̄∧dx b^* v（v = w/|w|、f = (Δ^*Δ)^{-1}）
ok8=True
for pt in pts:
    n2=sum(sum(c**2 for c in q) for q in w)
    v=[tuple(sp.N((c/sp.sqrt(n2)).subs(pt)) for c in q) for q in w]
    fm=sp.Matrix(2,2,lambda i,j: DD[i][j][0]).subs(pt).inv()
    bTv=[sum_q([qmul(qconj(bmat[l][i]),v[l]) for l in range(3)]) for i in range(2)]
    dd=wedge(dXb,dX)
    pred={}
    for key,val in dd.items():
        tot=Z
        for i in range(2):
            for j in range(2):
                tot=qadd(tot,qscal(fm[i,j],qmul(qmul(qconj(bTv[i]),val),bTv[j])))
        pred[key]=tot
    for key in pred:
        ok8&=all(abs(sp.N(Fk2.get(key,Z)[c].subs(pt))-pred[key][c])<1e-10 for c in range(4))
check("[8] F = v^* b f dx̄∧dx b^* v（2 点で数値）", ok8)
# 無限遠：Δ'(y) = Δ(y^{-1}) ȳ = -b + a ȳ
# a ȳ - b と Δ(x)ȳ の一致（x = y^{-1}、x̄ = ȳ^{-1}）
ok9=True
for i in range(3):
    for j in range(2):
        lhs=qmul(qadd(amat[i][j],qscal(-1,qmul(bmat[i][j],qinv(qconj(tuple(Y)))))),qconj(tuple(Y)))
        rhs=qadd(qmul(amat[i][j],qconj(tuple(Y))),qscal(-1,bmat[i][j]))
        ok9&=all(sp.simplify(l-r_)==0 for l,r_ in zip(lhs,rhs))
check("[8] Δ(y^{-1}) ȳ = a ȳ - b", ok9)
# |w|^2 = φ（'t Hooft の φ）になる：この例は 't Hooft の解と関係
check("[8] この k=2 の例で |w|^2 = 1+λ1^2/|x-a1|^2+λ2^2/|x-a2|^2", sp.simplify(sum(sum(c**2 for c in q) for q in w)-(1+l1**2/sum((X[i]-A1[i])**2 for i in range(4))+l2**2/sum((X[i]-A2[i])**2 for i in range(4))))==0)

# ---- [9] Kähler 曲面の線形代数（C^2、z1 = x1+i x2、z2 = x3+i x4、向きは複素向き dx1dx2dx3dx4）
cI=sp.I
def cform(d): return d
# 複素係数の 2 形式を {(i,j): 複素数} で表す
def cwedge1(u,v):  # u,v: 1 形式の係数ベクトル（長さ 4）
    r={}
    for i in range(4):
        for j in range(4):
            if i==j: continue
            s=perm_sign((i,j)); key=tuple(sorted((i,j)))
            r[key]=r.get(key,0)+s*u[i]*v[j]
    return {k:sp.expand(v_) for k,v_ in r.items()}
dz1=[1,cI,0,0]; dz2=[0,0,1,cI]; dz1b=[1,-cI,0,0]; dz2b=[0,0,1,-cI]
def cstar(F):
    r={}
    for k,v in F.items():
        kc=tuple(i for i in range(4) if i not in k); r[kc]=r.get(kc,0)+perm_sign(k+kc)*v
    return r
def is_eig(F,s): G=cstar(F); return all(sp.simplify(G.get(k,0)-s*F.get(k,0))==0 for k in set(G)|set(F))
om=fadd(e2(0,1),e2(2,3))
omega={(0,1):1,(2,3):1}
check("[9] Kähler 形式 ω = (i/2)(dz1∧dz̄1+dz2∧dz̄2) = dx12+dx34", all(sp.simplify(cwedge1(dz1,dz1b).get(k,0)*cI/2+cwedge1(dz2,dz2b).get(k,0)*cI/2-omega.get(k,0))==0 for k in [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]))
check("[9] ω は自己双対", is_eig(omega,1))
dz12=cwedge1(dz1,dz2)
check("[9] dz1∧dz2 = ω2+ + i ω3+（自己双対）", is_eig(dz12,1) and sp.simplify(dz12[(0,2)]-1)==0 and sp.simplify(dz12[(1,3)]+1)==0 and sp.simplify(dz12[(0,3)]-cI)==0 and sp.simplify(dz12[(1,2)]-cI)==0)
check("[9] dz̄1∧dz̄2 も自己双対", is_eig(cwedge1(dz1b,dz2b),1))
# Λ^{1,1}_0 = ω に直交する (1,1) 形式：dz1∧dz̄2, dz2∧dz̄1, dz1∧dz̄1 - dz2∧dz̄2 は反自己双対
check("[9] dz1∧dz̄2, dz2∧dz̄1, dz1∧dz̄1-dz2∧dz̄2 は反自己双対",
      is_eig(cwedge1(dz1,dz2b),-1) and is_eig(cwedge1(dz2,dz1b),-1) and is_eig({k:cwedge1(dz1,dz1b).get(k,0)-cwedge1(dz2,dz2b).get(k,0) for k in [(0,1),(2,3)]},-1))
# ω∧ω = 2 vol
check("[9] ω∧ω = 2 vol", wedge(om,om)[vol4][0]==2)
# ボゴモルニー：x4 方向に不変な A = A' + Φ dx4 の ASD は F' = -⋆_3 d_{A'}Φ
Phi=[sp.Function('P%d'%c)(x1,x2,x3) for c in range(4)]
Ac=[[sp.Function('a%d%d'%(i,c))(x1,x2,x3) for c in range(4)] for i in range(3)]
Abog={(i,):tuple(Ac[i]) for i in range(3)}; Abog[(3,)]=tuple(Phi)
Fb=curv(Abog)
# F' = Σ_{i<j≤3} F_ij dx_ij,  (d_{A'}Φ)_i = F_{i4}
Pm=plus_part(Fb)
# 独立に計算：d_{A'}Φ = Σ_a (∂_aΦ + [A_a,Φ]) dx_a、F' = dA' + A'∧A'（R^3）、⋆_3 dx1=dx23, ⋆_3 dx2=-dx13, ⋆_3 dx3=dx12
dPhi=[qadd(tuple(sp.diff(c,X[aa]) for c in Phi),qadd(qmul(tuple(Ac[aa]),tuple(Phi)),qscal(-1,qmul(tuple(Phi),tuple(Ac[aa]))))) for aa in range(3)]
Ap3={(i_,):tuple(Ac[i_]) for i_ in range(3)}
Fp3=curv(Ap3)
star_dPhi={(1,2):dPhi[0],(0,2):qscal(-1,dPhi[1]),(0,1):dPhi[2]}
bog=[qadd(Fp3.get(k,Z),star_dPhi[k]) for k in [(0,1),(0,2),(1,2)]]   # F' + ⋆_3 dΦ（Bogomolny ⇔ これが 0）
# ASD の 3 成分が Bogomolny の 3 成分と一致：⟨F,ω1+⟩ = (F'+⋆dΦ)_12、⟨F,ω2+⟩ = (F'+⋆dΦ)_13、⟨F,ω3+⟩ = (F'+⋆dΦ)_23
check("[9] Bogomolny：F+ = 0 ⇔ F_{A'} = -⋆_3 d_{A'}Φ（成分の一致）",
      all(sp.simplify(Pm[m][c]-bog[m][c])==0 for m in range(3) for c in range(4)))


# ---- [10] 追加：A_{a,λ} の無限遠での形、'tHooft = ADHM、k=1 の ADHM の分類
Aal,_=bpst(a_,lam)
nx=sp.sqrt(r2); hq=qscal(1/nx,xqb); hqi=qscal(1/nx,xq)   # h = x̄/|x|、s_∞ = s_0 h
Ainf=fadd({k:qmul(qmul(hqi,v),hq) for k,v in Aal.items()},{(i,):qmul(hqi,tuple(sp.diff(c,X[i]) for c in hq)) for i in range(4)})
# 先に x 座標で A_∞ = Im((a x̄ - λ^2-|a|^2) dx x̄)/(|x|^2(λ^2+|x-a|^2)) を確かめる
cc=lam**2+sum(t**2 for t in a_)
Ainf_x={(i,):qscal(1/(r2*(lam**2+sum((X[j]-a_[j])**2 for j in range(4)))),qIm(qmul(qadd(qmul(a_,xqb),(-cc,0,0,0)),qmul(E[i],xqb)))) for i in range(4)}
check("[10] h^{-1}A_{a,λ}h + h^{-1}dh = Im((a x̄ - c) dx x̄)/(|x|^2(λ^2+|x-a|^2))（c=λ^2+|a|^2）", all(sp.simplify(Ainf[k][c_]-Ainf_x[k][c_])==0 for k in Ainf for c_ in range(4)))
xofy=qscal(1/ry2,qconj(tuple(Y))); subsx=dict(zip(X,xofy))
Ainfy={}
for jj in range(4):
    tot=Z
    for ii in range(4):
        tot=qadd(tot,qscal(sp.diff(xofy[ii],Y[jj]),tuple(c_.subs(subsx) for c_ in Ainf[(ii,)])))
    Ainfy[(jj,)]=tot
den=lam**2*ry2+sum(c_**2 for c_ in qadd(ONE,qscal(-1,qmul(tuple(Y),a_))))
tgt={(j,):qscal(1/den,qIm(qmul(qadd(qscal(cc,qconj(tuple(Y))),qscal(-1,a_)),E[j]))) for j in range(4)}
check("[10] y 座標で A_∞ = Im((cȳ - a)dy)/(λ^2|y|^2+|1-ya|^2)", all(sp.simplify(Ainfy[k][c_]-tgt[k][c_])==0 for k in tgt for c_ in range(4)))
check("[10] x\\overline{(x-a)}... : |x|^2 - xā - (λ^2+|x-a|^2) = a x̄ - c", qsimp(qadd(qadd((r2,0,0,0),qscal(-1,qmul(xq,qconj(a_)))),(-(lam**2+sum((X[j]-a_[j])**2 for j in range(4))),0,0,0)))==qsimp(qadd(qmul(a_,xqb),(-cc,0,0,0))))
# 't Hooft = ADHM（k=2 の例）：Im(w^*dw)/|w|^2 = A_φ
phi_k2=1+l1**2/sum((X[i]-A1[i])**2 for i in range(4))+l2**2/sum((X[i]-A2[i])**2 for i in range(4))
Ath2=thooft(phi_k2)
check("[10] k=2：ADHM の接続 = 't Hooft の A_φ", all(sp.simplify(Ak2[k][c_]-Ath2[k][c_])==0 for k in Ak2 for c_ in range(4)))
# \overline{q^{-1}} d(q^{-1}) = -dq q̄/|q|^4
qv=xq
okq=True
for i in range(4):
    dqinv=tuple(sp.diff(c_,X[i]) for c_ in qinv(qv))
    lhs=qmul(qconj(qinv(qv)),dqinv); rhs=qscal(-1/r2**2,qmul(E[i],xqb))
    okq&=all(sp.simplify(l-r_)==0 for l,r_ in zip(lhs,rhs))
check("[10] \\overline{q^{-1}} d(q^{-1}) = -dq q̄/|q|^4", okq)
# k=1 の ADHM の分類：N=(0;-1)、M=(p;q) なら w = (-p̄^{-1}(x+q̄)p̄, p̄) は核の元、接続は u^{-1}A_{a,λ}u（u=p̄/|p|、a=-q̄、λ=|p|）
pp=(R(1),R(2),R(-1),R(1,2)); qq=(R(1,3),R(0),R(1),R(-2))
w1=[qscal(-1,qmul(qmul(qinv(qconj(pp)),qadd(xq,qconj(qq))),qconj(pp))), qconj(pp)]
Mk=[[pp],[qq]]; Nk=[[Z],[(-1,0,0,0)]]
Dk=[[qadd(Mk[i][0],qscal(-1,qmul(Nk[i][0],xqb)))] for i in range(2)]
check("[10] k=1：Δ^* w = 0", all(sp.simplify(c_)==0 for c_ in sum_q([qmul(qconj(Dk[i][0]),w1[i]) for i in range(2)])))
Aw=adhm_conn(w1)
npp=sp.sqrt(sum(t**2 for t in pp)); uu=qscal(1/npp,qconj(pp))
acen=qscal(-1,qconj(qq))
Aref,_=bpst(acen,npp)
pt={X[0]:R(1,3),X[1]:R(1,5),X[2]:R(-1,2),X[3]:R(2,3)}
check("[10] k=1：A = u^{-1} A_{a,λ} u（a=-q̄、λ=|p|、u=p̄/|p|）",
      all(abs(sp.N((Aw[k][c_]-qmul(qmul(qinv(uu),Aref[k]),uu)[c_]).subs(pt)))<1e-12 for k in Aw for c_ in range(4)))
# 問 B_scale：B_r(a) 内のエネルギー 8π^2(1-3t^2+2t^3), t = λ^2/(λ^2+r^2)
rr_,ss=sp.symbols('rr ss',positive=True)
Ein=sp.integrate(2*sp.pi**2*48*lam**4*ss**3/(lam**2+ss**2)**4,(ss,0,rr_))
tt=lam**2/(lam**2+rr_**2)
check("[10] ∫_{B_r}|F_{a,λ}|^2 = 8π^2(1-3t^2+2t^3)", sp.simplify(Ein-8*sp.pi**2*(1-3*tt**2+2*tt**3))==0)
# Im(x̄dx) の成分
imxdx=[qIm(qmul(xqb,E[i])) for i in range(4)]
# i 成分：x1dx2 - x2dx1 - x3dx4 + x4dx3、j 成分：x1dx3 - x3dx1 + x2dx4 - x4dx2、k 成分：x1dx4 - x4dx1 - x2dx3 + x3dx2
comp_i=[-x2,x1,x4,-x3]; comp_j=[-x3,-x4,x1,x2]; comp_k=[-x4,x3,-x2,x1]
check("[10] Im(x̄dx) の成分表", all(imxdx[a][1]==comp_i[a] and imxdx[a][2]==comp_j[a] and imxdx[a][3]==comp_k[a] for a in range(4)))
# 反インスタントン：Im(x dx̄)/(1+|x|^2) の曲率は dx∧dx̄/(1+|x|^2)^2（SD）
Aanti={(i,):qscal(1/(1+r2),qIm(qmul(xq,qconj(E[i])))) for i in range(4)}
Fanti=curv(Aanti)
check("[10] 反 instanton：F = dx∧dx̄/(1+|x|^2)^2、F- = 0", fzero(fadd(Fanti,fscal(-1/(1+r2)**2,wedge(dX,dXb)))) and all(sp.simplify(c_)==0 for q in minus_part(Fanti) for c_ in q))
# 共役 κ(x)=x̄ で引き戻すと：κ^*A = Im(x d x̄)/(1+|x|^2)
check("[10] κ(x)=x̄ は向きを逆にする（det = -1）", sp.Matrix(4,4,lambda i,j: sp.diff(xqb[i],X[j])).det()==-1)


# ---- [11] 問 B_cp2：∫_{CP^2} ω_FS^2 = 1（基礎2 式 (13) と命題 1.17）
w1_,w2_=sp.symbols('w1 w2'); W=[w1_,w2_]; Wb=[sp.conjugate(w1_),sp.conjugate(w2_)]
nw=w1_*Wb[0]+w2_*Wb[1]
gmat=sp.Matrix(2,2,lambda j,l: (sp.KroneckerDelta(j,l)/(1+nw)-Wb[j]*W[l]/(1+nw)**2)/(2*sp.pi))
check("[11] det(g_{j l̄}) = (1/4π^2)(1+|w|^2)^{-3}", sp.simplify(gmat.det()-1/(4*sp.pi**2*(1+nw)**3))==0)
check("[11] ∫ (2/π^2)(1+r^2)^{-3} dvol_{R^4} = 1", sp.simplify(2/sp.pi**2*2*sp.pi**2*sp.integrate(rr**3/(1+rr**2)**3,(rr,0,sp.oo))-1)==0)


# ---- [12] 't Hooft の k=2：|F|^2 = -½ □□ log φ（2 点で数値）と、極ごとの寄与 8π^2（境界項の計算）
lapz=lambda h: sum(sp.diff(h,t,2) for t in X)
L2=lapz(lapz(sp.log(phi_k2))); nF=norm2(Fk2)
check("[12] k=2：|F|^2 = -½ □□ log φ（2 点で数値）", all(abs(sp.N((nF+L2/2).subs(pt)))<1e-10 for pt in pts))
rho_=sp.symbols('rho',positive=True)
radial_lap=lambda f: sp.diff(f,rho_,2)+3*sp.diff(f,rho_)/rho_
inner=radial_lap(-2*sp.log(rho_))           # □(-log|y|^2) = -4/ρ^2
flux=-sp.diff(inner,rho_)*2*sp.pi**2*rho_**3  # Ω の外向き法線は極に向かう（-∂_ρ）
check("[12] 極での境界項：-½∫_{S_ε}∂_n(□ℓ) = 8π^2（ℓ ≈ -log|y|^2）", sp.simplify(-sp.Rational(1,2)*flux-8*sp.pi**2)==0)

print("ALL OK" if ok_all else "SOME NG")
