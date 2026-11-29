#!/usr/bin/env python3
"""dev scaffold 3 (#428): the even series. b1 from the order-4 cubic (symbolic b), then a_{2k} at order 2k+2."""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__file__))
from d1 import *

def even_order4():
    B = cci.kfe("B")
    for t in range(0, 5):
        pass
    c = {0: kf(1), 2: B}
    S = nt(c, 5)   # F = 1 + B eta^2 known below eta^5 (a_4 absent)
    print("S prec", S.prec, "keys", sorted(S.c))
    return S

def jets_even(K):
    S = even_order4()
    for (n, j), v in sorted(S.c.items()):
        print("order", n, sp.factor(v.as_expr()))
    a = {0: kf(1), 2: kf(R_(2, 5))}
    slopes = {}
    for k in range(2, K // 2 + 1):
        j = 2 * k + 2
        v = {}
        for key, (t1, t2) in {"00": (0, 0), "10": (1, 0), "20": (2, 0), "01": (0, 1)}.items():
            c = {n: a[n] for n in a}
            c[2 * k] = kf(t1); c[2 * k + 2] = kf(t2)
            S = nt(c, j + 1)
            assert S.prec >= j + 1, (j, S.prec)
            assert all(n % 2 == 0 for (n, jj) in S.c), "odd power in N"
            v[key] = S.c.get((j, 0), kf(0))
        slope = v["10"] - v["00"]
        assert v["20"] - v["10"] == slope
        assert v["01"] == v["00"], ("a_{2k+2} enters", k)
        a[2 * k] = -v["00"] / slope
        slopes[2 * k] = e.rat(slope)
    return a, slopes

if __name__ == "__main__":
    t0 = time.time()
    a, sl = jets_even(14)
    print("a:", {n: str(e.rat(c)) for n, c in sorted(a.items())})
    print("slopes:", {n: str(s) for n, s in sl.items()})
    K = 14
    G = Ser({(n, 0): c for n, c in a.items()}, K + 1)
    en, ur = e.eval_block_eta(G)
    kb, ks, Delta, sq = e.pair_eta(en, ur)
    Om, Op = e.frob(kb), e.frob(ks)
    h = en[(2, 2)]
    for nm, S in (("Om", Om), ("Op", Op), ("h", h), ("Delta", Delta), ("sq", sq)):
        print(nm, "val", S.val, "prec", S.prec, [(n, str(e.coef(S, n))) for n in range(S.val, min(S.prec, S.val + 6)) if S.c.get((n, 0))])
    S11 = -Delta / h
    print("S11 val", S11.val, "prec", S11.prec, [(n, str(e.coef(S11, n))) for n in range(S11.val, min(S11.prec, S11.val + 6)) if S11.c.get((n, 0))])
    print("kb vals", [c.val for c in kb], "ks vals", [c.val for c in ks], "ur val", ur.val)
    D = cci.det_ser(en)
    print("D prec", D.prec, "empty", not D.c)
    print(time.time() - t0, "s")
