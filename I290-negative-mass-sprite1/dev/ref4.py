import mpmath as mp
def pmul(p, q):
    r = [mp.mpf(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i + j] += x * y
    return r
def pshift(p, l0):
    p = list(p); n = len(p)
    for i in range(n - 1):
        for j in range(n - 2, i - 1, -1): p[j] = p[j] + l0 * p[j + 1]
    return p
class Ref4:
    """D = 4 Ellis, Y'' - (2/l) Y' + (2l^2+1)/(1+l^2)^2 Y = W^2 Y as P Y'' + R Y' + (Q0 + W^2 Q1) Y = 0, polynomial coefficients"""
    def __init__(self, dps):
        mp.mp.dps = dps; self.dps = dps
        one = [mp.mpf(1), 0, 1]
        sq = pmul(one, one)
        self.P = pmul([0, 1], sq)                # l (1+l^2)^2
        self.R = [-2 * c for c in sq]            # -2 (1+l^2)^2
        self.Q0 = [mp.mpf(0), 1, 0, 2]           # l (2 l^2 + 1)
        self.Q1 = [-c for c in pmul([0, 1], sq)] # - l (1+l^2)^2
        self.sing = [mp.mpc(0, 0), mp.mpc(0, 1), mp.mpc(0, -1)]
        self.N = int(dps / 0.45) + 8
    def coeffs(self, W2, l0):
        Ps, Rs = pshift(self.P, l0), pshift(self.R, l0)
        Q0, Q1 = pshift(self.Q0, l0), pshift(self.Q1, l0)
        Q0 = Q0 + [0] * (len(Ps) - len(Q0)); Q1 = Q1 + [0] * (len(Ps) - len(Q1))
        return Ps, Rs, [Q0[i] + W2 * Q1[i] for i in range(len(Ps))]
    def frob(self, W, par, l0, K=90):
        W2 = W * W
        P, R, Q = self.coeffs(W2, mp.mpf(0))
        c = [mp.mpc(0)] * (K + 1)
        c[0 if par == 'even' else 3] = mp.mpc(1)
        for k in range(1, K + 1):
            if k == 3 or (par == 'odd' and k < 3): continue
            p = k - 1
            s = mp.mpc(0)
            for j in range(len(P)):
                kk = p + 2 - j
                if j != 1 and 0 <= kk <= K: s += P[j] * kk * (kk - 1) * c[kk]
            for j in range(len(R)):
                kk = p + 1 - j
                if j != 0 and 0 <= kk <= K: s += R[j] * kk * c[kk]
            for j in range(len(Q)):
                kk = p - j
                if 0 <= kk <= K: s += Q[j] * c[kk]
            c[k] = -s / (k * (k - 3))
        l0 = mp.mpf(l0)
        return mp.polyval(c[::-1], l0), mp.polyval([k * c[k] for k in range(K, 0, -1)], l0)
    def step(self, W2, l0, y, yp, h):
        Ps, Rs, Qs = self.coeffs(W2, l0)
        c = [y, yp]
        for m in range(self.N):
            s = mp.mpc(0)
            for j in range(1, len(Ps)):
                k = m - j + 2
                if k >= 2: s += Ps[j] * k * (k - 1) * c[k]
            for j in range(len(Rs)):
                k = m - j + 1
                if k >= 1: s += Rs[j] * k * c[k]
            for j in range(len(Qs)):
                if m - j >= 0: s += Qs[j] * c[m - j]
            c.append(-s / (Ps[0] * (m + 2) * (m + 1)))
        return mp.polyval(c[::-1], h), mp.polyval([k * c[k] for k in range(len(c) - 1, 0, -1)], h)
    def walk(self, W, zA, zB, y, yp, frac=0.3):
        W2 = W * W; z = mp.mpc(zA)
        while True:
            dz = zB - z; dist = abs(dz)
            if dist == 0: break
            d = min(abs(z - s) for s in self.sing)
            hs = min(frac * d, dist, 1.5 / abs(W))
            h = dz / dist * hs
            y, yp = self.step(W2, z, y, yp, h); z = z + h
            if hs == dist: break
        return y, yp
    def J(self, W, theta, lm=5, par='even', l0=0.3):
        mp.mp.dps = self.dps
        W = mp.mpc(W); T = self.dps * 1.3 + 6
        yin = self.frob(W, par, l0)
        yin = self.walk(W, mp.mpf(l0), mp.mpf(lm), *yin)
        d = mp.expjpi(mp.mpf(theta) / mp.pi)
        sfar = T / (W * d).real
        lfar = lm + d * sfar
        M = int(1.9 * abs(W * lfar)) + 2
        v = {4 + 2 * k: (-1) ** k * (k + 3) for k in range(M + 4)}
        b = [mp.mpc(1)]
        for m in range(1, M + 1):
            s = sum(v.get(j, 0) * b[m + 1 - j] for j in range(4, m + 2))
            b.append((s - (m - 1) * m * b[m - 1]) / (2 * W * m))
        x = 1 / lfar
        S = sum(b[k] * x ** k for k in range(M + 1))
        Sp = -sum(k * b[k] * x ** (k + 1) for k in range(1, M + 1))
        Y0 = lfar * S; Y1 = S + lfar * (-W * S + Sp)
        yo, ypo = self.walk(W, lfar, mp.mpc(lm), Y0, Y1)
        r0 = mp.sqrt(1 + mp.mpf(lm) ** 2); r0p = lm / r0
        return (yin[1] * yo - yin[0] * ypo) * mp.exp(-W * lfar) / (r0p ** 2 * r0 ** 2)
