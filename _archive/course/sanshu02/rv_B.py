# R-B の独立検算（check_B.py とは別実装）
# [R1] n=1、平坦でない計量 g_{1b1}=gam(x,y)、h=e^{-psi} の直線束で、定理 B:thm:BKN (a)(c) を一般の切断で記号的に確認
# [R2] 問 B_torus(a) の (2,0) 成分、[R3] Hodge 数の例、[R4] 補題 B:lem:normframe の 1 次の消去（ランダム数値）
import sympy as sp, random, itertools
x, y = sp.symbols('x y', real=True)
I = sp.I
dz  = lambda f: (sp.diff(f, x) - I*sp.diff(f, y))/2
dzb = lambda f: (sp.diff(f, x) + I*sp.diff(f, y))/2
def Mdz(M):  return M.applyfunc(dz)
def Mdzb(M): return M.applyfunc(dzb)
# 基底 [1, dz, dzb, dz^dzb]
e  = sp.zeros(4); e[1,0]=1; e[3,2]=1           # dz^ : 1->dz, dzb->dz^dzb
eb = sp.zeros(4); eb[2,0]=1; eb[3,1]=-1        # dzb^: 1->dzb, dz->dzb^dz=-dz^dzb
gam = (1 + x**2 + 2*y**2 + x*y**3)/2
psi = x**2 + 3*y**2 + x**3*y + x*y
h = sp.exp(-psi)
G = sp.diag(1, 1/gam, 1/gam, 1/gam**2) * h      # G_{BA} = <phi_A, phi_B>（対角）
Gi = G.inv()
mu = 2*gam
def adj_pt(T):      # 各点の随伴
    return Gi * T.H * G
def apply_D(M, N, R, u):   # P = M d_z + N d_zb + R
    return M*Mdz(u) + N*Mdzb(u) + R*u
def apply_Dstar(M, N, R, v):
    Rs = Gi*R.H*G - (1/mu)*Gi*(Mdzb(mu*M.H*G) + Mdz(mu*N.H*G))
    return -Gi*M.H*G*Mdzb(v) - Gi*N.H*G*Mdz(v) + Rs*v
A = -dz(psi)                                   # A = H^{-1} dH = -d psi（(1,0) 型の係数）
Z = sp.zeros(4)
Dp  = (e, Z, e*A)          # D' = e d_z + e A
Dpp = (Z, eb, Z)           # D'' = eb d_zb
Lef = I*gam*e*eb
Lam = adj_pt(Lef)
F = -dzb(A)*e*eb           # F = dbar(A dz) = d_zb A dzb^dz = -d_zb A dz^dzb
iF = I*F
rng = random.Random(3)
def rpoly():
    return sum((rng.randint(-3,3)+I*rng.randint(-3,3))*x**a*y**b for a in range(3) for b in range(3) if a+b<=2)
ok = True
for trial in range(2):
    u = sp.Matrix([rpoly() for _ in range(4)])
    D = lambda op, w: apply_D(*op, w)
    Ds = lambda op, w: apply_Dstar(*op, w)
    P = Lam*D(Dpp,u) - D(Dpp, Lam*u) + I*Ds(Dp,u)
    Q = Lam*D(Dp,u) - D(Dp, Lam*u) - I*Ds(Dpp,u)
    Lpp = D(Dpp, Ds(Dpp,u)) + Ds(Dpp, D(Dpp,u))
    Lp  = D(Dp, Ds(Dp,u)) + Ds(Dp, D(Dp,u))
    Nak = Lpp - Lp - (iF*Lam - Lam*iF)*u
    anti = D(Dp, D(Dpp,u)) + D(Dpp, D(Dp,u)) - F*u
    for name, V in [("[Lam,D'']+iD'^*", P), ("[Lam,D']-iD''^*", Q), ("Nakano", Nak), ("D'D''+D''D'-F", anti)]:
        z = all(sp.simplify(sp.expand(c)) == 0 for c in V)
        ok &= z
        print(f"[R1] trial {trial} {name}: zero = {z}")
# 符号の反例：[iF,Lam] の符号を逆にすると 0 にならないこと
u = sp.Matrix([0,0,0,x+1]); 
Lpp = apply_D(*Dpp, apply_Dstar(*Dpp,u)) + apply_Dstar(*Dpp, apply_D(*Dpp,u))
Lp  = apply_D(*Dp, apply_Dstar(*Dp,u)) + apply_Dstar(*Dp, apply_D(*Dp,u))
bad = Lpp - Lp + (iF*Lam - Lam*iF)*u
print("[R1] wrong-sign Nakano nonzero:", any(sp.simplify(c)!=0 for c in bad))
# [iF,Lam] の固有値（問 B_nak1）：c = iF / omega
omega_coef = I*gam          # omega = i gam dz^dzb
c = sp.simplify((I*(-dzb(A)))/omega_coef)
comm = (iF*Lam - Lam*iF)
print("[R1] [iF,Lam] = diag(-c,0,0,c):", sp.simplify(comm - sp.diag(-c,0,0,c)) == sp.zeros(4))
print("[R1] c = 2 d_z d_zb psi / (2 gam):", sp.simplify(c - dz(dzb(psi))/gam) == 0)
# [R2] B_torus
z1, z2, zb1, zb2 = sp.symbols('z1 z2 zb1 zb2')
a,b,cc,d,ee,f = sp.symbols('a b c d e f', real=True)
dx = [sp.expand((z1+zb1)/2), sp.expand((z2+zb2)/2)]; dy = [sp.expand((z1-zb1)/(2*I)), sp.expand((z2-zb2)/(2*I))]
def wedge_coef(p, q):   # dz1^dz2 の係数（1 形式を z1,z2,zb1,zb2 の線形結合とみる）
    return sp.expand(p.coeff(z1)*q.coeff(z2) - p.coeff(z2)*q.coeff(z1))
co = a*wedge_coef(dx[0],dx[1]) + b*wedge_coef(dy[0],dy[1]) + cc*wedge_coef(dx[0],dy[1]) + d*wedge_coef(dy[0],dx[1]) + ee*wedge_coef(dx[0],dy[0]) + f*wedge_coef(dx[1],dy[1])
print("[R2] (2,0) coef = (a-b-ic-id)/4:", sp.simplify(co - (a-b-I*cc-I*d)/4) == 0)
# [R3] Hodge 数
from math import comb
ok3 = all(sum(comb(n,p)*comb(n,k-p) for p in range(0,k+1)) == comb(2*n,k) for n in range(1,6) for k in range(0,2*n+1))
q_,pg,h11 = 2,1,4
print("[R3] torus Vandermonde:", ok3, " chi(T^4)=", 2-4*q_+2*pg+h11, " chi(CP2)=", 2-0+0+1)
# [R4] 正規化された枠
import numpy as np
rs = np.random.default_rng(1)
r, n = 3, 2
C0 = rs.normal(size=(r,r))+1j*rs.normal(size=(r,r)); H0 = C0.conj().T@C0 + r*np.eye(r)
Cm = np.linalg.cholesky(H0).conj().T      # H0 = Cm^* Cm
B = [rs.normal(size=(r,r))+1j*rs.normal(size=(r,r)) for _ in range(n)]
def Hfun(zv):   # H(z) = H0 + sum z_j B_j + zbar_j B_j^* + 2 次
    M = H0 + sum(zv[j]*B[j] + np.conj(zv[j])*B[j].conj().T for j in range(n))
    Q = sum(abs(zv[j])**2 for j in range(n))*np.eye(r)
    return M + Q
Ci = np.linalg.inv(Cm)
def Hnorm(zv):  # e' = e C^{-1} gamma
    H1 = lambda w: Ci.conj().T @ Hfun(w) @ Ci
    Bj = [Ci.conj().T @ B[j] @ Ci for j in range(n)]
    gmm = np.eye(r) - sum(zv[j]*Bj[j] for j in range(n))
    return gmm.conj().T @ H1(zv) @ gmm
for eps in (1e-2, 1e-3):
    zv = eps*np.array([0.3+0.7j, -0.5+0.2j])
    print(f"[R4] |H'(z)-I|/|z|^2 at |z|~{eps}:", np.linalg.norm(Hnorm(zv)-np.eye(r))/np.linalg.norm(zv)**2)
print("RV ALL OK" if ok else "RV FAILED")
