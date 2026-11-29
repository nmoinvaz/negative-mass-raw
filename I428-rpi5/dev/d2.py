#!/usr/bin/env python3
"""dev scaffold 2 (#428): pair, O+-, h, S11 on the F(0) = 1 and even series; valuations and the first coefficients."""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__file__))
from d1 import *

def run_pm1(f, g, K):
    a, sl = jets_pm1(f, g, K)
    G = Ser({(n, 0): a[n] for n in range(K + 1)}, K + 1)
    en, ur = e.eval_block_eta(G)
    kb, ks, Delta, sq = e.pair_eta(en, ur)
    Om, Op = e.frob(kb), e.frob(ks)
    return dict(a=a, G=G, e=en, ur=ur, kb=kb, ks=ks, Delta=Delta, sq=sq, Om=Om, Op=Op, D=cci.det_ser(en))

if __name__ == "__main__":
    t0 = time.time()
    f, g, K = 1, R_(2), 12
    r = run_pm1(f, g, K)
    for nm in ("Om", "Op"):
        S = r[nm]; print(nm, "val", S.val, "prec", S.prec, [(n, str(e.coef(S, n))) for n in range(S.val, min(S.prec, S.val + 4))])
    h = r["e"][(2, 2)]
    print("h val", h.val, "prec", h.prec, "Delta val", r["Delta"].val, "prec", r["Delta"].prec, "lead", e.coef(r["Delta"], 0), "sq lead", e.coef(r["sq"], 0))
    S11 = -r["Delta"] / h
    print("S11 val", S11.val, "prec", S11.prec)
    print("kb vals", [c.val for c in r["kb"]], "ks vals", [c.val for c in r["ks"]], "ur val", r["ur"].val)
    print("D prec", r["D"].prec, "empty", not r["D"].c)
    print("expected Op eta^2", -g**2 / 3, "Om eta^0", -4 * (24 * g**2 + 1) / 3)
    print(time.time() - t0, "s")
