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
class Ref5:
    """D = 5, r0 as the variable: (r^6 - r^2) Y'' - (3 r^5 - r) Y' + (3 r^4 - 1 - W^2 r^6) Y = 0"""
    def __init__(self, dps):
        mp.mp.dps = dps; self.dps = dps
        self.P = [0, 0, -1, 0, 0, 0, 1]
        self.R = [0, 1, 0, 0, 0, -3]
        self.Q0 = [-1, 0, 0, 0, 3]
        self.Q1 = [0, 0, 0, 0, 0, 0, -1]
        self.sing = [mp.mpc(x) for x in (0, 1, -1, 1j, -1j)]
        self.N = int(dps / 0.45) + 8
    def coeffs(self, W2, r0):
        pad = lambda p, n: [mp.mpf(c) for c in p] + [mp.mpf(0)] * (n - len(p))
        n = 7
        Ps, Rs = pshift(pad(self.P, n), r0), pshift(pad(self.R, n), r0)
        Q0, Q1 = pshift(pad(self.Q0, n), r0), pshift(pad(self.Q1, n), r0)
        return Ps, Rs, [Q0[i] + W2 * Q1[i] for i in range(n)]
    def throat(self, W, par, r1, K=70):
        P, R, Q = self.coeffs(W * W, mp.mpf(1))
        sg = mp.mpf(0) if par == 'even' else mp.mpf(3) / 2
        c = [mp.mpc(0)] * (K + 1); c[0] = mp.mpc(1)
        for k in range(1, K + 1):
            p = k - 1
            s = mp.mpc(0)
            for j in range(len(P)):
                kk = p + 2 - j
                if j != 1 and 0 <= kk <= K: s += P[j] * (sg + kk) * (sg + kk - 1) * c[kk]
            for j in range(len(R)):
                kk = p + 1 - j
                if j != 0 and 0 <= kk <= K: s += R[j] * (sg + kk) * c[kk]
            for j in range(len(Q)):
                kk = p - j
                if 0 <= kk <= K: s += Q[j] * c[kk]
            lead = P[1] * (sg + k) * (sg + k - 1) + R[0] * (sg + k)
            c[k] = -s / lead
        h = mp.mpf(r1) - 1
        y = h ** sg * mp.polyval(c[::-1], h)
        yp = sum((sg + k) * c[k] * h ** (sg + k - 1) for k in range(K + 1))
        return y, yp
    def step(self, W2, r0, y, yp, h):
        Ps, Rs, Qs = self.coeffs(W2, r0)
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
    def J(self, W, theta, rm=3, par='odd', r1=1.25):
        mp.mp.dps = self.dps
        W = mp.mpc(W); T = self.dps * 1.3 + 6
        yin = self.throat(W, par, r1)
        yin = self.walk(W, mp.mpf(r1), mp.mpf(rm), *yin)
        d = mp.expjpi(mp.mpf(theta) / mp.pi)
        sfar = T / (W * d).real
        rfar = rm + d * sfar
        Y0 = mp.mpc(1); Y1 = mp.mpf(3) / (2 * rfar) - W
        yo, ypo = self.walk(W, rfar, mp.mpc(rm), Y0, Y1)
        return (yin[1] * yo - yin[0] * ypo) * mp.exp(-W * rfar) * rfar ** (-mp.mpf(3) / 2)
