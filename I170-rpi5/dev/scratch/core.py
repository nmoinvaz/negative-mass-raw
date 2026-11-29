"""dev core for #170 (will become part of notes/warp/planar_equal_limits.py)"""
import numpy as np
from numpy.polynomial import chebyshev as Cheb
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp


def _f(y):
    y = np.asarray(y, float)
    out = np.zeros_like(y)
    m = y > 0
    out[m] = np.exp(-1.0 / y[m])
    return out


def _df(y):
    y = np.asarray(y, float)
    out = np.zeros_like(y)
    m = y > 0
    out[m] = np.exp(-1.0 / y[m]) / y[m] ** 2
    return out


def S(x):
    a, b = _f(x), _f(1 - np.asarray(x, float))
    return a / (a + b)


def dS(x):
    x = np.asarray(x, float)
    a, b, da, db = _f(x), _f(1 - x), _df(x), _df(1 - x)
    return (da * b + a * db) / (a + b) ** 2


class Prof:
    """H(p) = sum of terms; each term (kind, amp, c, w, k):
       'step'  amp * S((p-c)/w)
       'bump'  amp * S(u) S(1-u) T_k(2u-1), u = (p-c)/w"""

    def __init__(self, terms):
        self.terms = list(terms)

    def __call__(self, p):
        p = np.asarray(p, float)
        out = np.zeros_like(p)
        for kind, amp, c, w, k in self.terms:
            u = (p - c) / w
            if kind == "step":
                out += amp * S(u)
            else:
                out += amp * S(u) * S(1 - u) * Cheb.chebval(2 * u - 1, [0] * k + [1])
        return out

    def d(self, p):
        p = np.asarray(p, float)
        out = np.zeros_like(p)
        for kind, amp, c, w, k in self.terms:
            u = (p - c) / w
            if kind == "step":
                out += amp * dS(u) / w
            else:
                Tk = Cheb.chebval(2 * u - 1, [0] * k + [1])
                dTk = Cheb.chebval(2 * u - 1, Cheb.chebder([0] * k + [1])) if k > 0 else 0.0 * u
                su, s1 = S(u), S(1 - u)
                out += amp / w * (dS(u) * s1 * Tk - su * dS(1 - u) * Tk + su * s1 * 2 * dTk)
        return out

    def hull(self):
        lo = min(c for _, a, c, w, _k in self.terms if a != 0)
        hi = max(c + w for _, a, c, w, _k in self.terms if a != 0)
        return lo, hi

    def total(self):
        return sum(a for kind, a, c, w, k in self.terms if kind == "step")


def gl_nodes(lo, hi, panels, order=10):
    x, w = leggauss(order)
    e = np.linspace(lo, hi, panels + 1)
    s = np.concatenate([(e[i] + e[i + 1]) / 2 + (e[i + 1] - e[i]) / 2 * x for i in range(panels)])
    ww = np.concatenate([(e[i + 1] - e[i]) / 2 * w for i in range(panels)])
    return s, ww


R2 = np.sqrt(2.0)


def geodesics(H, J, s, tgrid, rtol=1e-12, atol=1e-13, phi=False):
    """normal geodesics of S0 = {p+q=-2}. state per geodesic: p, q, w=1/pdot, A, At [, Phi=int H'J dp].
    returns dict of arrays [n, nt]."""
    n = len(s)
    p0 = -1 - s / R2
    q0 = -1 + s / R2
    nv = 6 if phi else 5
    y0 = np.concatenate([p0, q0, R2 * np.ones(n), np.ones(n), np.zeros(n)] + ([np.zeros(n)] if phi else []))

    def rhs(t, Y):
        p, q, w, A = Y[:n], Y[n:2 * n], Y[2 * n:3 * n], Y[3 * n:4 * n]
        Hv, Hp, Jv, Jp = H(p), H.d(p), J(q), J.d(q)
        e = np.exp(-2 * Hv * Jv)
        out = [1 / w, w * e / 2, 2 * Hp * Jv, Y[4 * n:5 * n], 2 * Hp * Jp * e * A]
        if phi:
            out.append(Hp * Jv / w)
        return np.concatenate(out)

    sol = solve_ivp(rhs, (0, float(tgrid[-1])), y0, method="DOP853", t_eval=tgrid, rtol=rtol, atol=atol)
    assert sol.success, sol.message
    Y = sol.y.reshape(nv, n, len(tgrid))
    d = dict(p=Y[0], q=Y[1], w=Y[2], A=Y[3], At=Y[4], nfev=sol.nfev)
    if phi:
        d["Phi"] = Y[5]
    return d


def band(H, J, margin=0.05):
    a_H, b_H = H.hull()
    a_J, b_J = J.hull()
    return (a_J - b_H) / R2 - margin, (b_J - a_H) / R2 + margin


def Lprime(H, J, tgrid, panels, order=10, rtol=1e-12, atol=1e-13):
    lo, hi = band(H, J)
    s, w = gl_nodes(lo, hi, panels, order)
    G = geodesics(H, J, s, tgrid, rtol, atol)
    e = np.exp(-2 * H(G["p"]) * J(G["q"]))
    K = 2 * H.d(G["p"]) * J.d(G["q"]) * e
    out = dict(Lp=(G["At"] * w[:, None]).sum(0), Lpp=(K * G["A"] * w[:, None]).sum(0),
               live=(np.abs(K) * G["A"] * w[:, None]).sum(0), Amin=G["A"].min(), nfev=G["nfev"], G=G, s=s, wq=w)
    return out
