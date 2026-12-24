import sys, numpy as np
sys.path.insert(0, '/home/sprite/w290/notes/wormhole_evolution')
import ellis_spectrum as E
from scipy.special import kve
PP = dict(c=3.0, a=1.0, g=0.0, b=0.5)
def vser(P, K=40):
    v = np.zeros(K + 1)
    for amp, s in ((P['c'], P['a']), (P['g'], P['b'])):
        for k in range(0, (K - 4) // 2 + 1):
            v[4 + 2 * k] += amp * (-1) ** k * (k + 1) * s ** (2 * k)
    return v
def Vfun(P):
    return lambda l: P['c'] / (l * l + P['a'] ** 2) ** 2 + P['g'] / (l * l + P['b'] ** 2) ** 2
def start_pl(W, lfar, v, M=16):
    b = np.zeros(M + 1, complex); b[0] = 1
    for m in range(1, M + 1):
        s = sum(v[j] * b[m + 1 - j] for j in range(4, m + 2) if m + 1 - j >= 0)
        b[m] = (s - (m - 1) * m * b[m - 1]) / (2 * W * m)
    x = 1 / lfar
    S = sum(b[k] * x ** k for k in range(M + 1))
    Sp = -sum(k * b[k] * x ** (k + 1) for k in range(1, M + 1))
    return S, -W * S + Sp
def J_pl(W, par, theta, sfar, P, lm=2.0, rtol=1e-12):
    V = Vfun(P)
    f = lambda l, y: [y[1], (W * W + V(l)) * y[0]]
    s = E.path(f, [1.0 + 0j, 0j] if par == 'even' else [0j, 1.0 + 0j], 0.0, 1.0, lm, rtol)
    d = np.exp(1j * theta); lfar = lm + d * sfar
    S, Sp = start_pl(W, lfar, vser(P))
    back = E.path(f, [S, Sp], lfar, d, -sfar, rtol)
    return (s[1] * back[0] - s[0] * back[1]) * np.exp(-W * lfar)
def phi_of(W):
    p = np.arctan2(W.imag, W.real)
    return p + 2 * np.pi if p < 0 else p
def ray(W, mu=0.3, thmin=-2.4):
    th = float(np.clip(np.pi / 2 - mu - phi_of(W), thmin, 0.0))
    m = (W * np.exp(1j * th)).real
    return th, m
def Jp(P, par='even', lm=2.0, T=24, mu=0.3, thmin=-2.4):
    def f(W):
        th, m = ray(W, mu, thmin)
        assert m > 0.02 * abs(W), ('unreachable', W, th, m)
        return J_pl(W, par, th, T / m, P, lm)
    return f
def ellis_start(n, W, lfar):
    nu = (n - 1) / 2; z = W * lfar
    k0 = kve(nu, z); k1 = kve(nu - 1, z)
    A = np.sqrt(2 * z / np.pi) * k0
    dA = W * (A / (2 * z) + np.sqrt(2 * z / np.pi) * (k0 - k1 - nu / z * k0))
    return A, (n / (2 * lfar) - W) * A + dA
def J_el(n, W, par, theta, sfar, lm=2.0, rtol=1e-12, l0=0.25):
    f = E.rhs_e2(n, W * W)
    R, Rp, Y, Yp = E.frob(n, W * W, par, l0)
    s = E.path(f, [R, Rp, Y, Yp], 0.0, 1.0, lm - l0, rtol)
    d = np.exp(1j * theta)
    bg = E.path(lambda l, y: [y[1], (n - 1) * y[0] ** (1 - 2 * n)], [s[0], s[1]], lm, d, sfar, rtol)
    lfar = lm + d * sfar
    A, Ap = ellis_start(n, W, lfar)
    back = E.path(f, [bg[0], bg[1], A, Ap], lm, d, -sfar, rtol)
    Wr = s[3] * back[2] - s[2] * back[3]
    return Wr * lfar ** (n / 2) * np.exp(-W * lfar) / (s[1] ** 2 * s[0] ** n)
def Je(n, par='even', lm=2.0, T=24, mu=0.3, thmin=-2.4):
    def f(W):
        th, m = ray(W, mu, thmin)
        return J_el(n, W, par, th, T / m, lm)
    return f
