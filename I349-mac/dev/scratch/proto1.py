"""Prototype: Taylor jets of the analytic family at eta = 0 through cc.pair and cc.EB (scratch, not of record)."""
import os, sys, time
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i349/notes/warp"))
_a = sys.argv
sys.argv = _a[:1]
import conical_closure as cc
sys.argv = _a
import sympy as sp
from sympy import QQ
from sympy.polys.fields import field

INF = 10**9
CAPREL = 30


class Ts:
    """sum d[n] eta^n known for n < prec (prec is the first exponent that is not known); n may be negative."""
    __slots__ = ("d", "prec", "K")

    def __init__(self, d, prec, K):
        self.K = K
        self.prec = prec
        self.d = {k: v for k, v in d.items() if v != 0 and k < prec}

    @staticmethod
    def const(c, K):
        return Ts({0: K(c)} if c != 0 else {}, INF, K)

    def conv(s, o):
        if isinstance(o, Ts):
            return o
        if isinstance(o, sp.Basic):
            o = sp.Rational(o)
            return Ts({0: s.K(int(o.p)) / s.K(int(o.q))} if o != 0 else {}, INF, s.K)
        if isinstance(o, int):
            return Ts({0: s.K(o)} if o else {}, INF, s.K)
        return Ts({0: o} if o != 0 else {}, INF, s.K)  # a field element

    def val(s):
        return min(s.d, default=s.prec)

    def __add__(s, o):
        o = s.conv(o)
        r = dict(s.d)
        for k, v in o.d.items():
            r[k] = r.get(k, 0) + v
        return Ts(r, min(s.prec, o.prec), s.K)
    __radd__ = __add__

    def __neg__(s):
        return Ts({k: -v for k, v in s.d.items()}, s.prec, s.K)

    def __sub__(s, o):
        return s + (-s.conv(o))

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        o = s.conv(o)
        if (not s.d and s.prec >= INF // 2) or (not o.d and o.prec >= INF // 2):
            return Ts({}, INF, s.K)
        pr = min(s.prec + o.val(), o.prec + s.val())
        r = {}
        for n1, v1 in s.d.items():
            for n2, v2 in o.d.items():
                if n1 + n2 < pr:
                    r[n1 + n2] = r.get(n1 + n2, 0) + v1 * v2
        return Ts(r, pr, s.K)
    __rmul__ = __mul__

    def __pow__(s, n):
        assert isinstance(n, int) and n >= 1
        r = s
        for _ in range(n - 1):
            r = r * s
        return r

    def lead(s):
        assert s.d, "zero series has no leading term"
        v = s.val()
        return v, s.d[v]

    def inv(s):
        v, a0 = s.lead()
        rel = min(s.prec - v, CAPREL)
        mr = Ts({n - v: -c / a0 for n, c in s.d.items() if n > v}, rel, s.K)
        out = Ts({0: s.K(1)}, rel, s.K)
        term = out
        while True:
            term = term * mr
            term = Ts(term.d, rel, s.K)
            if not term.d:
                break
            out = out + term
        return Ts({n - v: c / a0 for n, c in out.d.items()}, rel - v, s.K)

    def __truediv__(s, o):
        o = s.conv(o)
        if not o.d and o.prec >= INF // 2:
            raise ZeroDivisionError
        if len(o.d) == 1 and o.prec >= INF // 2:  # exact monomial
            (n, c), = o.d.items()
            return Ts({k - n: v / c for k, v in s.d.items()}, s.prec - n if s.prec < INF // 2 else INF, s.K)
        return s * o.inv()

    def __rtruediv__(s, o):
        return s.conv(o) * s.inv()

    def D(s):
        return Ts({n - 1: n * c for n, c in s.d.items() if n}, s.prec - 1 if s.prec < INF // 2 else INF, s.K)

    def shift(s, m):
        return Ts({n + m: c for n, c in s.d.items()}, s.prec + m if s.prec < INF // 2 else INF, s.K)

    def sqrt(s, root):
        """sqrt for a series whose leading coefficient a0 has the field element `root` with root^2 = a0 and even valuation."""
        v, a0 = s.lead()
        assert v % 2 == 0 and root * root == a0, "leading coefficient is not root^2"
        rel = min(s.prec - v, CAPREL)
        r = Ts({n - v: c / a0 for n, c in s.d.items() if n > v}, rel, s.K)
        out = Ts({0: s.K(1)}, rel, s.K)
        term = out
        k = 0
        while True:
            k += 1
            term = Ts((term * r).d, rel, s.K)
            if not term.d:
                break
            b = sp.binomial(sp.Rational(1, 2), k)
            out = out + term * (s.K(int(b.p)) / s.K(int(b.q)))
        return Ts({n + v // 2: c * root for n, c in out.d.items()}, rel + v // 2, s.K)

    def known_to(s):
        return s.prec


def Dx(f):
    return f.D() if isinstance(f, Ts) else 0


def Dr(f):
    return (-(f.D().shift(1))) if isinstance(f, Ts) else 0  # d/d rho at rho = 1 of a degree-0 function: -eta f'


def taylor_N(Nj, K, jmax, finite=True):
    """a_k of the analytic family (a_0, a_1 free = K.gens) from N = 0: order j solves linearly for a_{j+2}."""
    f, g = K.gens
    eta, F0, F1, F2 = cc.eta, cc.F0, cc.F1, cc.F2
    P = sp.Poly(Nj, eta, F0, F1, F2)
    alpha0 = sp.diff(Nj, F2).subs(eta, 0)
    a = [f, g]
    for j in range(0, jmax - 1):
        Fs = Ts({k: a[k] for k in range(len(a))}, INF, K)
        d1 = Fs.D()
        d2 = d1.D()
        # evaluate N as an exact polynomial in eta
        tot = Ts({}, INF, K)
        for (e, i0, i1, i2), c in P.terms():
            term = Ts({e: (K(int(sp.Rational(c).p)) / K(int(sp.Rational(c).q)))}, INF, K)
            for _ in range(i0):
                term = term * Fs
            for _ in range(i1):
                term = term * d1
            for _ in range(i2):
                term = term * d2
            tot = tot + term
        beta = tot.d.get(j, K(0))
        # alpha: dN/dF'' at eta = 0 as a function of (f, g, a_2); here it depends on F'' only through leading terms
        al = K.from_expr(alpha0.subs({cc.F0: sp.Symbol('f'), cc.F1: sp.Symbol('g'), cc.F2: sp.Symbol('f')*0 + 0}))
        al = al * (j + 2) * (j + 1)
        a.append(-beta / al)
    return a


if __name__ == "__main__":
    t0 = time.time()
    H = cc.hats().subs(cc.rho, 1)
    Nj = sp.expand(8 * H.det())
    print("N terms", len(sp.Poly(Nj, cc.eta, cc.F0, cc.F1, cc.F2).terms()), time.time() - t0)
    K, f, g = field("f,g", QQ)
    jmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    a = taylor_N(Nj, K, jmax)
    for k, c in enumerate(a):
        print(k, sp.factor(c.as_expr()))
    print(time.time() - t0)
