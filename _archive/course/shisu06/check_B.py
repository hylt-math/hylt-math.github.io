#!/usr/bin/env python3
"""指数定理 第6巻 担当B（§3）の数値検算。numpy と標準ライブラリのみ。"""
import math, numpy as np
ok = True
def check(name, cond):
    global ok
    print(("OK   " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# 1. 補題 B:lem:ode(b)・命題 B:prop:model(a)：K^{λ,b} の評価
N = 800; h = 1.0/N; u = (np.arange(N)+0.5)*h
def Kmat(lam, b):
    U, S = np.meshgrid(u, u, indexing='ij')
    if b == 0: M = np.where(S <= U, np.exp(-lam*(U-S)), 0.0)
    else:      M = np.where(S >= U, -np.exp(-lam*(U-S)), 0.0)
    M[np.diag_indices(N)] *= 0.5        # 対角のセルは半分（中点の格子）
    return M*h
worst = {}
for lam in [0.0, 0.01, 0.3, 1.0, 2.5, 7.0, 40.0]:
    for sgn in [1, -1]:
        l = sgn*lam; b = 0 if l >= 0 else 1
        K = Kmat(l, b)
        nK = np.linalg.norm(K, 2)                   # L^2 -> L^2
        nD = np.linalg.norm(np.eye(N) - l*K, 2)     # (Kw)' = w - λ Kw
        jp = math.sqrt(1+l*l); m = 1.0 if l == 0 else min(1, 1/abs(l))
        sup = np.max(np.linalg.norm(K, axis=1)/math.sqrt(h))  # sup_u |Kw(u)| / ||w||
        N1 = np.linalg.norm(np.vstack([np.eye(N)-l*K, jp*K]), 2)**2
        worst[l] = (nK/m, jp*nK, nD, sup, N1)
check("||K|| <= min(1,1/|λ|)", all(v[0] <= 1+1e-3 for v in worst.values()))
check("<λ>||K|| <= sqrt2", all(v[1] <= math.sqrt(2)+1e-3 for v in worst.values()))
check("||(Kw)'|| <= 2||w||", all(v[2] <= 2+1e-3 for v in worst.values()))
check("sup|Kw| <= ||w||", all(v[3] <= 1+1e-3 for v in worst.values()))
check("N_1(Kw)^2 <= 6||w||^2", all(v[4] <= 6+1e-3 for v in worst.values()))

# 2. 命題 B:prop:model(b) の公式 f^{(a)} = Σ_{i<a} (-λ)^{a-1-i} w^{(i)} + (-λ)^a f  （f'+λf=w）
P = np.polynomial.polynomial
lam = 1.7; w = np.array([0.3, -1.0, 2.0, 0.5])       # w(u) 多項式
# f = e^{-λu}∫_0^u e^{λs}w(s)ds を高精度の格子で
uu = np.linspace(0, 1, 20001)
wv = P.polyval(uu, w)
integrand = np.exp(lam*uu)*wv
cum = np.concatenate([[0], np.cumsum((integrand[1:]+integrand[:-1])/2*np.diff(uu))])
f = np.exp(-lam*uu)*cum
derivs = [f]
for a in range(1, 4): derivs.append(np.gradient(derivs[-1], uu, edge_order=2))
good = True
for a in range(1, 4):
    rhs = sum((-lam)**(a-1-i)*P.polyval(uu, P.polyder(w, i) if i else w) for i in range(a)) + (-lam)**a*f
    good &= np.max(np.abs(derivs[a][50:-50]-rhs[50:-50])) < 1e-3
check("f^(a) の公式 (a=1,2,3)", good)

# 3. 問 B_halfline
for R in [1.0, 10.0, 37.0]:
    x = np.linspace(0, 3*R, 300001)
    fR = np.where(x <= R, x/R, np.where(x <= 2*R, 1.0, (3*R-x)/R))
    n2 = np.trapezoid(fR**2, x); d2 = np.trapezoid(np.gradient(fR, x)**2, x)
    check(f"halfline R={R}: ||f||^2=5R/3, ||f'||^2=2/R", abs(n2-5*R/3) < 1e-3*R and abs(d2-2/R) < 1e-3/R+1e-6)

# 4. 問 B_mode：固有値
def roots(lam, n):
    g = lambda v: v*math.cos(v)+lam*math.sin(v)
    out = []; v = 1e-9; step = 1e-3
    while len(out) < n:
        if g(v)*g(v+step) < 0:
            a, b = v, v+step
            for _ in range(60):
                c = (a+b)/2
                if g(a)*g(c) <= 0: b = c
                else: a = c
            out.append((a+b)/2)
        v += step
    return np.array(out)
def fd_eigs(lam, which, n=1500):
    hh = 1.0/n
    if which == 1:   # unknowns f_1..f_n ; f_0=0 ; ghost f_{n+1}=f_{n-1}-2hλ f_n
        M = np.zeros((n, n))
        for i in range(n):
            M[i, i] = 2/hh**2 + lam**2
            if i > 0: M[i, i-1] = -1/hh**2
            if i < n-1: M[i, i+1] = -1/hh**2
        M[n-1, n-2] = -2/hh**2; M[n-1, n-1] += 2*lam/hh
    else:            # unknowns k_0..k_{n-1}; k_n=0 ; ghost k_{-1}=k_1-2hλ k_0
        M = np.zeros((n, n))
        for i in range(n):
            M[i, i] = 2/hh**2 + lam**2
            if i > 0: M[i, i-1] = -1/hh**2
            if i < n-1: M[i, i+1] = -1/hh**2
        M[0, 1] = -2/hh**2; M[0, 0] += 2*lam/hh
    return np.sort(np.linalg.eigvals(M).real)[:5]
for lam in [0.0, 0.5, 3.0]:
    nu = roots(lam, 5); mu = nu**2+lam**2
    e1 = fd_eigs(lam, 1); e2 = fd_eigs(lam, 2)
    check(f"B_mode λ={lam}: Δ1 固有値 = ν²+λ²", np.max(np.abs(e1-mu)/mu) < 2e-3)
    check(f"B_mode λ={lam}: Δ2 固有値 = Δ1 固有値", np.max(np.abs(e2-mu)/mu) < 2e-3)
    uu = np.linspace(0, 1, 101)
    for v in nu:
        Tf = v*np.cos(v*uu)+lam*np.sin(v*uu)
        rhs = v/math.sin(v)*np.sin(v*(1-uu))
        assert np.max(np.abs(Tf-rhs)) < 1e-8
        assert abs((v/math.sin(v))**2-(v*v+lam*lam)) < 1e-6*(v*v+lam*lam)
check("B_mode: T sin νu = (ν/sin ν) sin ν(1-u), (ν/sin ν)^2 = μ", True)
check("B_mode λ=0: ν=(m+1/2)π", np.allclose(roots(0.0, 5), (np.arange(5)+0.5)*math.pi, atol=1e-6))

# 5. 例 A:ex:dbar の σ と 問 B_cigar の σ^{-1}ε = -1（基底 (1, ε)）
c_rho = np.array([[0, -1], [1, 0]], dtype=complex)    # c(∂_ρ): 1->ε, ε->-1
sigma = -c_rho                                        # σ = c(∂_u) = -c(∂_ρ)
check("σ^2=-1, σ*=-σ", np.allclose(sigma@sigma, -np.eye(2)) and np.allclose(sigma.conj().T, -sigma))
check("σ1=-ε", np.allclose(sigma@[1, 0], [0, -1]))
check("σ^{-1}ε=-1", np.allclose(np.linalg.inv(sigma)@[0, 1], [-1, 0]))

# 6. 問 B_cigar(a)：(∂̄f, φ dw̄) = (f, -2e^{-2ϕ}∂_w φ)
n = 401; xs = np.linspace(-1, 1, n); X, Y = np.meshgrid(xs, xs, indexing='ij'); d = xs[1]-xs[0]
bump = lambda r2: np.where(r2 < 0.8, np.exp(-1/np.maximum(0.8-r2, 1e-12)), 0.0)
r2 = X**2+Y**2
vphi = 0.3*np.cos(2*X)+0.2*Y**2                      # 共形因子 ϕ（任意）
f = bump(r2)*(1+X+0.5j*Y*Y)
phi = bump(r2)*(X-1j*Y+0.3*X*Y)
dx = lambda F: np.gradient(F, d, axis=0); dy = lambda F: np.gradient(F, d, axis=1)
dwbar = lambda F: 0.5*(dx(F)+1j*dy(F)); dw = lambda F: 0.5*(dx(F)-1j*dy(F))
lhs = np.sum(dwbar(f)*np.conj(phi)*2*np.exp(-2*vphi)*np.exp(2*vphi))*d*d
rhs = np.sum(f*np.conj(-2*np.exp(-2*vphi)*dw(phi))*np.exp(2*vphi))*d*d
check("B_cigar: ∂̄^*(φ dw̄) = -2e^{-2ϕ}∂_wφ", abs(lhs-rhs) < 1e-3*abs(lhs))
# 襟の上の w̄^{k+1} と A=-i d/dθ の固有値
th = np.linspace(0, 2*math.pi, 4001)[:-1]; uval = 0.37
for k in range(4):
    wb = (np.exp(-uval+1j*th).conj())**(k+1)
    assert np.allclose(wb, np.exp(-(k+1)*uval)*np.exp(-1j*(k+1)*th))
    Aw = -1j*np.gradient(wb, th[1]-th[0])
    assert np.max(np.abs(Aw[5:-5]+(k+1)*wb[5:-5])) < 1e-4
check("B_cigar: σ^{-1}g の成分の固有値 -(k+1) < 0", True)

# 7. 円柱（問 A_cyl・B_cylplus・B_cylXhat）：モードごとの数え上げ
def cyl(a, K=60):
    ks = range(-K, K+1); lam = [k+a for k in ks]
    # 核：f_k = c e^{-λu}; u=0 の条件（境界作用素 A, 固有値 λ）, u=1（境界作用素 -A, 固有値 -λ）
    kerAPS = sum(1 for l in lam if not (l >= 0) and not (-l >= 0))
    kerP = sum(1 for l in lam if not (l > 0) and not (-l > 0))
    # 余核：h_k = c e^{λu}; σ^{-1}g|_{u=0}=h（固有値 λ）, σ'^{-1}g|_{u=1}=-h（固有値 -λ）
    cokAPS = sum(1 for l in lam if not (l < 0) and not (-l < 0))   # P_{<0} が消す
    cokP = sum(1 for l in lam if not (l <= 0) and not (-l <= 0))   # P_{<=0} が消す
    h = sum(1 for l in lam if l == 0)
    return kerAPS-cokAPS, kerP-cokP, h
good = True
for a in [0, 3, -2, 0.25, -1.7]:
    iA, iP, h1 = cyl(a)
    good &= (iA == -h1) and (iP == h1) and (iP-iA == 2*h1)
check("円柱：ind APS=-h(a)、ind P>0=h(a)、差=2h(a)", good)
phi0 = np.array([1.0, 1.0]); phim = np.array([1.0, -1.0])
check("B_cylXhat: V_+ ⊥ V_-", abs(phi0@phim) < 1e-15 and np.linalg.matrix_rank(np.vstack([phi0, phim])) == 2)
# 定理 B:thm:L2(b)(c)(d) の数（葉巻・円柱）
for name, hL2p, hinfp, hL2m, hinfm, iA, iP, hh in [("cigar", 0, 1, 0, 0, 0, 1, 1), ("cylXhat", 0, 1, 0, 1, -1, 1, 2)]:
    check(f"{name}: 定理 B:thm:L2 (b)(c)(d)", iA == hL2p-hL2m-hinfm and iP == hL2p+hinfp-hL2m and hinfp+hinfm == hh)

# 8. 命題 B:prop:Delta(e) の型の目安：円柱の λ≥0 のモード（問 B_mode の固有値）で Σ(1+μ)^{-2} が収束
lam_list = np.arange(-200, 201)+0.25
mus = []
for l in lam_list:
    b = l >= 0
    nu = roots(abs(l), 40) if b else None
    if b: mus += list(nu**2+l*l)
s1 = sum((1+m)**-2.0 for m in mus); s2 = sum((1+m)**-2.0 for m in mus if m < 1e4)
check("Σ(1+μ)^{-2N}（N=1, n=2）の収束の目安", s1-s2 < 1e-2*s1)

print("ALL OK" if ok else "SOME CHECK FAILED")
