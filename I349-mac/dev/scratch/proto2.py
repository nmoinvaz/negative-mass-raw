"""Prototype 2: O+- Laurent series at eta = 0 through cc.pair and cc.EB."""
import os, sys, time, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proto1 import *


def eval_poly(P, Fs, d1, d2, K):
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
    return tot


def O_pair(a, K, root_w=None):
    """a: Taylor coefficients list of F (a_0.. a_n); F known through eta^n (prec n+1)."""
    H = cc.hats().subs(cc.rho, 1)
    Fs = Ts({k: c for k, c in enumerate(a)}, len(a), K)
    d1, d2 = Fs.D(), Fs.D().D()
    class M3:
        def __init__(self, e): self.e = e
        def __getitem__(self, ij): return self.e[ij]
    R3 = M3({(i, j): eval_poly(sp.Poly(H[i, j], cc.eta, cc.F0, cc.F1, cc.F2), Fs, d1, d2, K) for i in range(3) for j in range(3)})
    pr = cc.pair(R3)
    one, zero = Ts.const(1, K), Ts.const(0, K)
    L2 = [x if isinstance(x, Ts) else (one if x == 1 else zero) for x in pr["L2"]]
    L1 = [x if isinstance(x, Ts) else (one if x == 1 else zero) for x in pr["L1"]]
    w2 = pr["w2"]
    E, B = cc.EB(L2, L1, w2, Fs, Dx, Dr)
    return pr, E, B, w2, L2, L1, Fs


if __name__ == "__main__":
    K, f, g = field("f,g", QQ)
    nmax = int(sys.argv[1])
    t0 = time.time()
    H = cc.hats().subs(cc.rho, 1)
    Nj = sp.expand(8 * H.det())
    a = taylor_N(Nj, K, nmax)
    print("taylor", time.time() - t0, flush=True)
    pr, E, B, w2, L2, L1, Fs = O_pair(a, K)
    print("time", time.time() - t0)
    for nm, s in (("h", pr["h"]), ("S11", pr["S11"]), ("w2", w2), ("E", E), ("B", B)):
        v = s.val()
        print(nm, "val", v, "prec", s.prec, "lead", sp.factor(s.d[v].as_expr()))
    w = w2.sqrt(f / g)
    Op = (E + w * B) * pr["h"] * 2
    Om = (E - w * B) * pr["h"] * 2
    for nm, s in (("O+", Op), ("O-", Om), ("sum 4hE", E * pr["h"] * 4)):
        print(nm, "prec", s.prec)
        for n in sorted(s.d):
            print("  eta^%d:" % n, sp.factor(s.d[n].as_expr()))
