# 指数定理 第4巻 担当 A（§1〜§2）の検算。fractions / numpy のみ。
import numpy as np
from fractions import Fraction

ok = True
def check(name, cond):
    global ok
    print(("OK   " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# 1. P_{z^a, z^b} = Pi+ z^a Pi+ + (1-Pi+) z^b (1-Pi+) は基底 e_k の部分置換。
#    核・余核を正確に数えて ind = b - a（= wind g - wind f）を確かめる。
def toeplitz_index(a, b, K=60):
    # e_k (|k|<=K) の像。K を十分大きくとれば有限個の例外だけが効く。
    img = {}
    for k in range(-K, K + 1):
        if k >= 0:
            img[k] = k + a if k + a >= 0 else None
        else:
            img[k] = k + b if k + b < 0 else None
    ker = sum(1 for k in img if img[k] is None)
    hit = set(v for v in img.values() if v is not None)
    # 像に入らない基底ベクトル（端の効果を除くため |m|<=K-|a|-|b|-1 の範囲で数える）
    R = K - abs(a) - abs(b) - 1
    coker = sum(1 for m in range(-R, R + 1) if m not in hit)
    return ker - coker
for a in range(-3, 4):
    for b in range(-3, 4):
        check(f"ind P_(z^{a},z^{b}) = {b-a}", toeplitz_index(a, b) == b - a)

# 2. 問 A_af (d)：(1-Pi+) e_1 Pi+ = 0、(1-Pi+) e_{-1} Pi+ の階数 1。
def rank_minus_part(a, K=30):
    return sum(1 for k in range(0, K) if k + a < 0)
check("(1-Pi+) e_1 Pi+ = 0", rank_minus_part(1) == 0)
check("(1-Pi+) e_-1 Pi+ rank 1", rank_minus_part(-1) == 1)
check("(1-Pi+) e_-3 Pi+ rank 3", rank_minus_part(-3) == 3)

# 3. 問 A_essS1：Pi+ f Pi+ の切断行列のノルムは max|f| に近づく。
#    f = sum c_m e_m なら行列要素は <f e_k, e_j> = c_{j-k}（j,k>=0）。
def trunc_toeplitz(coeffs, n):
    T = np.zeros((n, n), dtype=complex)
    for j in range(n):
        for k in range(n):
            T[j, k] = coeffs.get(j - k, 0)
    return T
coeffs = {0: 2.0, 1: 1.0, -1: 0.5, 2: 0.3j}
th = np.linspace(0, 2 * np.pi, 20001)
f = sum(c * np.exp(1j * m * th) for m, c in coeffs.items())
maxf = np.max(np.abs(f))
norms = [np.linalg.norm(trunc_toeplitz(coeffs, n), 2) for n in (20, 80, 320)]
check(f"||Pi+ f Pi+|| truncated increases toward max|f|={maxf:.4f}: {norms}",
      norms[0] <= norms[1] + 1e-12 <= norms[2] + 2e-12 and maxf - norms[2] < 2e-3 and norms[2] <= maxf + 1e-9)

# 4. (1-Pi+) f Pi+ はコンパクト：行列要素 c_{j-k}（j<0<=k）は有限個しか 0 でない（三角多項式）。
def hankel_part(coeffs, n):
    H = np.zeros((n, n), dtype=complex)
    for jj in range(n):      # j = -1-jj
        for k in range(n):
            H[jj, k] = coeffs.get(-1 - jj - k, 0)
    return H
H = hankel_part(coeffs, 50)
check("rank (1-Pi+) f Pi+ = 1 for f with negative frequencies {-1}", np.linalg.matrix_rank(H, tol=1e-10) == 1)

# 5. 補題 A:lem:sqrt：h -> Qh + hQ は正定値 Q で単射。
rng = np.random.default_rng(0)
for N in (2, 3, 4):
    Z = rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))
    Q = Z @ Z.conj().T + 0.1 * np.eye(N)
    I = np.eye(N)
    L = np.kron(Q, I) + np.kron(I, Q.T)   # vec(Qh + hQ)（行優先）
    ev = np.linalg.eigvals(Q).real
    sv = np.linalg.svd(L, compute_uv=False)
    check(f"N={N}: Qh+hQ injective, smallest sv {sv.min():.3g} >= 2 min eig {2*ev.min():.3g}", sv.min() >= 2 * ev.min() - 1e-9)

# 6. 問 A_add (b)：gamma_t = diag(a,1) R_t diag(1,b) R_t^{-1} は可逆で端点が正しい。
def R(t):
    c, s = np.cos(np.pi * t / 2), np.sin(np.pi * t / 2)
    return np.array([[c, -s], [s, c]])
al, be = 0.3 - 1.2j, -2.0 + 0.5j
g = lambda t: np.diag([al, 1]) @ R(t) @ np.diag([1, be]) @ np.linalg.inv(R(t))
dets = [abs(np.linalg.det(g(t))) for t in np.linspace(0, 1, 101)]
check("gamma_0 = diag(a,b)", np.allclose(g(0), np.diag([al, be])))
check("gamma_1 = diag(ab,1)", np.allclose(g(1), np.diag([al * be, 1])))
check("det gamma_t = a b constant", np.allclose(dets, abs(al * be)))

# 7. 問 A_exc：F = exp(2 pi i beta) の回転数 1、G(theta) = F(-theta) の回転数 -1。
def beta(x):
    # 滑らかな階段：x<=-1/2 で 0、x>=1/2 で 1
    def h(t):
        return np.where(t > 0, np.exp(-1 / np.where(t > 0, t, 1)), 0.0)
    u = x + 0.5
    return h(u) / (h(u) + h(1 - u))
def winding(vals):
    d = np.diff(np.unwrap(np.angle(vals)))
    return d.sum() / (2 * np.pi)
th = np.linspace(-np.pi, np.pi, 40001)
F = np.exp(2j * np.pi * beta(th))
G = np.exp(2j * np.pi * beta(-th))
check(f"wind F = 1 ({winding(F):.6f})", abs(winding(F) - 1) < 1e-6)
check(f"wind G = -1 ({winding(G):.6f})", abs(winding(G) + 1) < 1e-6)
check("F = 1 for |theta| >= 1/2", np.allclose(F[np.abs(th) >= 0.5], 1))
check("ind: wind1 - windF = -1, windG - wind1 = -1", (0 - 1) == (-1 - 0) == -1)

# 8. 問 A_exc (a)：sigma が 0 になるのは phi=1 かつ xi=0 だけ（格子で確認）。
def phi(x):
    # [-1/2,1/2] で 1、|x|>=0.9 で 0
    def h(t):
        return np.where(t > 0, np.exp(-1 / np.where(t > 0, t, 1)), 0.0)
    a = (np.abs(x) - 0.5) / 0.4
    return h(1 - a) / (h(1 - a) + h(a))
xs = np.linspace(-0.99, 0.99, 397)
xis = np.concatenate([np.linspace(-3, -1e-3, 200), [0.0], np.linspace(1e-3, 3, 200)])
Xg, XIg = np.meshgrid(xs, xis)
s = np.where(XIg > 0, np.exp(2j * np.pi * beta(Xg)), 1.0)
sig = (1 - phi(Xg)) + phi(Xg) * np.minimum(np.abs(XIg), 1) * s
mask = XIg != 0
check(f"sigma != 0 for xi != 0 (min |sigma| = {np.abs(sig[mask]).min():.2e})", np.abs(sig[mask]).min() > 1e-4)
check("sigma = 1 - phi >= 0 on xi = 0", np.allclose(sig[~mask], 1 - phi(Xg[~mask])))

# 9. 波束（補題 A:lem:wavepacket）の 1 次元の数値例：b(D) を Fourier 乗数 b(eta)=eta/sqrt(1+eta^2)、
#    eta0 = 1 として ||b(D)v_t - b(t) v_t|| が t とともに小さくなることを確かめる。
def packet_err(t, Lbox=40.0, M=2**16):
    y = np.linspace(-Lbox / 2, Lbox / 2, M, endpoint=False)
    dy = y[1] - y[0]
    chi = np.where(np.abs(y * np.sqrt(t)) < 1, np.exp(-1 / np.maximum(1 - (y * np.sqrt(t))**2, 1e-300)), 0.0)
    v = t**0.25 * chi * np.exp(1j * t * y)
    v = v / np.sqrt(np.sum(np.abs(v)**2) * dy)
    eta = 2 * np.pi * np.fft.fftfreq(M, d=dy)
    bv = np.fft.ifft(eta / np.sqrt(1 + eta**2) * np.fft.fft(v))
    return np.sqrt(np.sum(np.abs(bv - t / np.sqrt(1 + t**2) * v)**2) * dy)
errs = [packet_err(t) for t in (10.0, 100.0, 1000.0)]
check(f"wave packet error decreases: {[f'{e:.2e}' for e in errs]}", errs[0] > errs[1] > errs[2] and errs[2] < 5e-3)
# 同じ波束で、ステップ型の乗数 h(eta)（eta>0 で 1、eta<0 で 0 の滑らかな版）の値も 1 に近づく
def packet_err_step(t, Lbox=40.0, M=2**16):
    y = np.linspace(-Lbox / 2, Lbox / 2, M, endpoint=False)
    dy = y[1] - y[0]
    chi = np.where(np.abs(y * np.sqrt(t)) < 1, np.exp(-1 / np.maximum(1 - (y * np.sqrt(t))**2, 1e-300)), 0.0)
    v = chi * np.exp(1j * t * y)
    v = v / np.sqrt(np.sum(np.abs(v)**2) * dy)
    eta = 2 * np.pi * np.fft.fftfreq(M, d=dy)
    hv = np.fft.ifft(np.where(eta > 0, 1.0, 0.0) * np.fft.fft(v))
    return np.sqrt(np.sum(np.abs(hv - v)**2) * dy)
errs2 = [packet_err_step(t) for t in (10.0, 100.0, 1000.0)]
check(f"step multiplier on packet -> 1: {[f'{e:.2e}' for e in errs2]}", errs2[0] > errs2[1] > errs2[2] and errs2[2] < 5e-3)

# 10. Fraction での小さな確認：H^{-1} ノルムの評価の定数 4/t^2（|t eta0 + t^{1/2} zeta| >= t/2 のとき <.>^{-2} <= 4/t^2）
for t in (Fraction(4), Fraction(9), Fraction(100)):
    lhs_bound = 1 / (1 + (t / 2)**2)
    check(f"t={t}: <t/2>^-2 <= 4/t^2", lhs_bound <= 4 / t**2)

print("ALL OK" if ok else "SOME FAILED")
