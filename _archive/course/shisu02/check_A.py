"""担当 A（§1〜§3）の検算。numpy と fractions だけを使う。"""
import numpy as np
from fractions import Fraction as F

rng = np.random.default_rng(0)
ok = True


def check(name, cond):
    global ok
    print(("OK  " if cond else "NG  ") + name)
    ok = ok and bool(cond)


def wind(fun, n=20000):
    t = np.linspace(0, 2 * np.pi, n + 1)
    z = np.exp(1j * t)
    v = fun(z)
    ang = np.unwrap(np.angle(v))
    return int(round((ang[-1] - ang[0]) / (2 * np.pi)))


# ---- §1 A_toep ----
f = lambda z: (z - 0.5) * (z - 2) / z**2
check("A_toep: wind f = -1", wind(f) == -1)
for t in np.linspace(0, 1, 11):
    ft = lambda z, t=t: (z - (1 - t) / 2) * ((1 - t) * z - 2) / z**2
    zz = np.exp(1j * np.linspace(0, 2 * np.pi, 2001))
    assert np.min(np.abs(ft(zz))) > 1e-3
check("A_toep: f_t は単位円上で 0 にならない", True)
zz = np.exp(1j * np.linspace(0, 2 * np.pi, 7))
check("A_toep: f_1 = -2/z", np.allclose(((zz - 0) * (0 * zz - 2)) / zz**2, -2 / zz))
check("A_toep: conj f = (1 - z/2)(1 - 2z) on |z|=1",
      np.allclose(np.conj(f(zz)), (1 - zz / 2) * (1 - 2 * zz)))
# Ker T_f = C/(z-2): f u = z^{-2} (z-1/2)(z-2)/(z-2) = z^{-2}(z-1/2) -> Pi(...) = 0
# Fourier 係数で確かめる：u = 1/(z-2) = -1/2 sum (z/2)^m
N = 60
u = np.array([-0.5 * 0.5**m for m in range(N)])
# f u の係数：f = 1 - (5/2) z^{-1} + z^{-2}
fu = np.zeros(N + 2)
for m in range(N):
    fu[m + 2] += u[m]          # z^0 * z^m  -> index m+2 represents z^m (offset 2)
    fu[m + 1] += -2.5 * u[m]   # z^{-1} z^m
    fu[m] += u[m]              # z^{-2} z^m
nonneg = fu[2:N]  # 係数 z^0..z^{N-3}
check("A_toep: T_f(1/(z-2)) = 0（係数）", np.max(np.abs(nonneg[:N - 4])) < 1e-12)

# ---- §2 回転の補題 K_t ----
def Kt(t, z, g, h):
    c, s = np.cos(t), np.sin(t)
    R = np.array([[c, -s], [s, c]])
    return np.diag([g(z), 1]) @ R @ np.diag([1, h(z)]) @ np.linalg.inv(R)

good = True
for t in np.linspace(0, np.pi / 2, 9):
    for z in np.exp(1j * rng.uniform(0, 2 * np.pi, 5)):
        K = Kt(t, z, lambda z: z, lambda z: z)
        c, s = np.cos(t), np.sin(t)
        Kexp = np.array([[z * (c**2 + s**2 * z), z * c * s * (1 - z)], [c * s * (1 - z), s**2 + c**2 * z]])
        good &= np.allclose(K, Kexp) and np.isclose(np.linalg.det(K), z**2)
        K2 = Kt(t, z, lambda z: z, lambda z: 1 / z)
        K2exp = np.array([[c**2 * z + s**2, c * s * (z - 1)], [c * s * (1 - 1 / z), s**2 + c**2 / z]])
        good &= np.allclose(K2, K2exp) and np.isclose(np.linalg.det(K2), 1)
check("A_S2line: K_t の明示式と det", good)
z = np.exp(0.7j)
check("A_S2line: K_0 = diag(z,z), K_{pi/2} = diag(z^2,1)",
      np.allclose(Kt(0, z, lambda z: z, lambda z: z), np.diag([z, z])) and
      np.allclose(Kt(np.pi / 2, z, lambda z: z, lambda z: z), np.diag([z**2, 1])))

# ---- §2 L の clutching：s1 = z s0、内側の係数 a -> 外側の係数 z a ----
for z in np.exp(1j * rng.uniform(0, 2 * np.pi, 3)) * rng.uniform(0.5, 2, 3):
    s1 = np.array([z, 1]); s0 = np.array([1, 1 / z])
    assert np.allclose(s1, z * s0)
check("L: s_1 = z s_0（E_z）", True)

# ∫ c1(L) = -1：h = |s1|^2 = 1+|z|^2、c1 = -(1/pi) dx dy/(1+r^2)^2
r = np.linspace(0, 2000, 2000001)
integrand = -(1 / np.pi) * 2 * np.pi * r / (1 + r**2) ** 2
val = np.trapezoid(integrand, r)
check(f"∫c1(L) = -1（数値 {val:.6f}）", abs(val + 1) < 1e-5)
# ∫ ch(beta) = -(1/2πi)∮ dz/z = -1
t = np.linspace(0, 2 * np.pi, 100001); zc = 3 * np.exp(1j * t)
I = np.trapezoid(1 / zc * 1j * zc, t) / (2j * np.pi)
check("∫ch(β) = -1", abs(-I + 1) < 1e-9)

# T^{1,0}CP^1：∂_z = (dw/dz) ∂_w = -z^{-2} ∂_w
z0 = 0.3 + 0.4j; eps = 1e-6
dwdz = ((1 / (z0 + eps)) - (1 / z0)) / eps
check("T CP^1 の貼り合わせ -z^{-2}", abs(dwdz + z0**-2) < 1e-4)
check("wind(-z^{-2}) = -2、-wind = 2 = χ(S^2)", wind(lambda z: -z**-2) == -2)

# 射影 p([v]) = vv*/|v|^2 と L^⊥ の枠
for _ in range(5):
    v = rng.normal(size=2) + 1j * rng.normal(size=2)
    p = np.outer(v, v.conj()) / np.vdot(v, v).real
    assert np.allclose(p @ p, p) and np.allclose(p, p.conj().T) and np.isclose(np.trace(p), 1)
zq = 0.8 - 0.3j
s = np.array([zq, 1]); tt = np.array([1, -np.conj(zq)])
check("A_proj: 射影の性質と <t,s> = 0、det(s,t) = -(1+|z|^2)",
      np.isclose(np.vdot(s, tt), 0) and np.isclose(np.linalg.det(np.array([s, tt]).T), -(1 + abs(zq) ** 2)))

# ---- §2 補題（持ち上げ）h(a,b) = I + (b-a)a*/|a|^2 の可逆性 ----
good = True
for _ in range(200):
    a = rng.normal(size=3) + 1j * rng.normal(size=3)
    d = rng.normal(size=3) + 1j * rng.normal(size=3)
    d *= rng.uniform(0, 0.999) * np.linalg.norm(a) / np.linalg.norm(d)
    b = a + d
    H = np.eye(3) + np.outer(b - a, a.conj()) / np.vdot(a, a).real
    good &= np.allclose(H @ a, b) and abs(np.linalg.det(H)) > 1e-9
check("h(a,b) a = b、可逆（|b-a|<|a|）", good)

# ---- §3 三つ組の群：M_θ の逆と M_{π/2} = ρ diag(-1,1) ----
good = True
for th in np.linspace(0, np.pi / 2, 7):
    sig = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    si = np.linalg.inv(sig); I2 = np.eye(2); Z = np.zeros((2, 2))
    c, s_ = np.cos(th), np.sin(th)
    M = np.block([[c * I2, s_ * si], [-s_ * sig, c * I2]])
    Mi = np.block([[c * I2, -s_ * si], [s_ * sig, c * I2]])
    good &= np.allclose(M @ Mi, np.eye(4))
    if np.isclose(th, np.pi / 2):
        rho = np.block([[Z, si], [sig, Z]])
        good &= np.allclose(M, rho @ np.diag([-1, -1, 1, 1]))
check("補題（三つ組の逆元）：M_θ^{-1} と M_{π/2} = ρ diag(-1,1)", good)
# 系 (c)：[[0,τ],[σ,0]] = diag(τσ,1) ρ
sig = rng.normal(size=(2, 2)); tau = rng.normal(size=(2, 2)); Z = np.zeros((2, 2)); I2 = np.eye(2)
rho = np.block([[Z, np.linalg.inv(sig)], [sig, Z]])
check("系（三つ組の合成）：[[0,τ],[σ,0]] = diag(τσ,1)ρ",
      np.allclose(np.block([[Z, tau], [sig, Z]]), np.block([[tau @ sig, Z], [Z, I2]]) @ rho))

# ---- §3 A_K1S1：T_f の核と余核 ----
# 打ち切った係数ベクトル（次数 < N）で T_f = [[S,1],[0,S]]、T_f^* = [[S*,0],[1,S*]]
N = 40
S = np.diag(np.ones(N - 1), -1)  # 右シフト（打ち切り）
Tf = np.block([[S, np.eye(N)], [np.zeros((N, N)), S]])
Tfs = Tf.T  # 実行列なので随伴 = 転置
# Ker T_f^*：S* u1 = 0, u1 + S* u2 = 0。(1, -z) と (0, 1) を確かめる
e = lambda k: np.eye(N)[k]
v1 = np.concatenate([e(0), -e(1)]); v2 = np.concatenate([np.zeros(N), e(0)])
check("A_K1S1: (1,-z), (0,1) ∈ Ker T_f^*", np.allclose(Tfs @ v1, 0) and np.allclose(Tfs @ v2, 0))
# Ker T_f = 0：打ち切りの上 2N 行のうち最後の行を除いた部分の階数
A = Tf[:, :]  # 打ち切った T_f は出力の次数 N で切れるので、次数 < N-1 の入力で単射を確認
sub = np.concatenate([np.arange(N - 1), N + np.arange(N - 1)])
check("A_K1S1: T_f は（次数 < N-1 で）単射", np.linalg.matrix_rank(Tf[:, sub]) == 2 * (N - 1))
check("A_K1S1: wind det f = 2", wind(lambda z: z * z) == 2)

# ---- §3 A_triple：z^2 - t/4 は |z|=1 で 0 にならず、wind = 2 ----
check("A_triple: wind(z^2-1/4) = 2", wind(lambda z: z**2 - 0.25) == 2)
check("A_triple: wind(conj z) = -1", wind(lambda z: np.conj(z)) == -1)
check("A_triple: wind det diag(z, conj z) = 0", wind(lambda z: z * np.conj(z) + 0j) == 0)

# ---- §2 GL_n の連結性：det(zg+(1-z)I) は z の多項式（次数 ≤ n）----
g = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
zs = rng.normal(size=6) + 1j * rng.normal(size=6)
vals = [np.linalg.det(zz * g + (1 - zz) * np.eye(3)) for zz in zs]
coef = np.polyfit(zs[:4], vals[:4], 3)
check("det(zg+(1-z)I) は 3 次以下の多項式", np.allclose(np.polyval(coef, zs[4:]), vals[4:]))

# ---- 回転数の加法性（有理数での簡単な検算）----
check("wind(z^3 z^{-1}) = 2", wind(lambda z: z**3 / z) == 2)
check("Fraction 検算：x_k = k x_1 の漸化式",
      all(F(k) == 2 * F(k - 1) - F(k - 2) for k in range(2, 10)))

print("ALL OK" if ok else "SOME CHECK FAILED")
