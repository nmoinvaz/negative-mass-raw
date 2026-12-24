"""independent route: mpmath Taylor stepping, asymptotic-series start in mp; shares only the potential's formula"""
import mpmath as mp
def mul(p, q):
    r = [mp.mpf(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i + j] += x * y
    return r
def shift(p, l0):
    p = list(p); n = len(p)
    for i in range(n - 1):
        for j in range(n - 2, i - 1, -1):
            p[j] = p[j] + l0 * p[j + 1]
    return p
class Ref:
    def __init__(self, c, a, g, b, dps):
        mp.mp.dps = dps; self.dps = dps
        self.c, self.a, self.g, self.b = (mp.mpf(str(x)) for x in (c, a, g, b))
        la = [self.a ** 2, 0, 1]; lb = [self.b ** 2, 0, 1]
        la2, lb2 = mul(la, la), mul(lb, lb)
        self.Pol = mul(la2, lb2)
        self.Q0 = [self.c * lb2[i] + self.g * la2[i] for i in range(5)]
        self.sing = [mp.mpc(0, s * x) for s in (1, -1) for x in (self.a, self.b)]
        self.N = int(dps / 0.45) + 8
    def step(self, W2, l0, u, up, h):
        Ps = shift(self.Pol, l0); Qs = shift(self.Q0, l0) + [0] * (len(self.Pol) - len(self.Q0))
        Qs = [W2 * Ps[i] + Qs[i] for i in range(len(Ps))]
        co = [u, up]
        for m in range(self.N):
            s = mp.mpf(0)
            for j in range(1, len(Ps)):
                k = m - j + 2
                if k >= 2: s += Ps[j] * k * (k - 1) * co[k]
            for j in range(len(Qs)):
                if m - j >= 0: s -= Qs[j] * co[m - j]
            co.append(-s / (Ps[0] * (m + 2) * (m + 1)))
        uu = mp.polyval(co[::-1], h)
        uup = mp.polyval([k * co[k] for k in range(len(co) - 1, 0, -1)], h)
        return uu, uup
    def walk(self, W2, zA, zB, u, up, frac=0.3):
        z = mp.mpc(zA)
        while True:
            dz = zB - z; dist = abs(dz)
            if dist == 0: break
            d = min(abs(z - s) for s in self.sing)
            hs = min(frac * d, dist, 1.5 / abs(self.W))
            h = dz / dist * hs
            u, up = self.step(W2, z, u, up, h)
            z = z + h
            if hs == dist: break
        return u, up
    def J(self, W, theta, T=None, lm=2, par='even'):
        mp.mp.dps = self.dps
        W = mp.mpc(W); self.W = W; T = T or (self.dps * 1.3 + 6)
        W2 = W * W
        uin = (mp.mpc(1), mp.mpc(0)) if par == 'even' else (mp.mpc(0), mp.mpc(1))
        uin = self.walk(W2, mp.mpc(0), mp.mpc(lm), *uin)
        d = mp.expjpi(mp.mpf(theta) / mp.pi)
        sfar = T / (W * d).real
        lfar = lm + d * sfar
        M = int(1.9 * abs(W * lfar)) + 2
        v = {}
        for k in range(0, M + 4):
            v[4 + 2 * k] = (-1) ** k * (k + 1) * (self.c * self.a ** (2 * k) + self.g * self.b ** (2 * k))
        b = [mp.mpc(1)]
        for m in range(1, M + 1):
            s = sum(v.get(j, 0) * b[m + 1 - j] for j in range(4, m + 2))
            b.append((s - (m - 1) * m * b[m - 1]) / (2 * W * m))
        x = 1 / lfar
        S = sum(b[k] * x ** k for k in range(M + 1))
        Sp = -sum(k * b[k] * x ** (k + 1) for k in range(1, M + 1))
        ou, oup = self.walk(W2, lfar, mp.mpc(lm), S, -W * S + Sp)
        return (uin[1] * ou - uin[0] * oup) * mp.exp(-W * lfar)
