#!/usr/bin/env python3
"""dev scaffold 1 (#428): own recursions for F(0) = +-1 and the even series on #376's series layer; look at the numbers."""
import importlib.util, os, sys, time
HERE = os.path.expanduser("~/Source/negative-mass-i428/notes/warp")
sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location("e376", os.path.join(HERE, "conical_closure_eta0_ind.py"))
e = importlib.util.module_from_spec(spec); sys.modules["e376"] = e; spec.loader.exec_module(e)
cci, Ser, kf, INF, Z = e.cci, e.Ser, e.kf, e.INF, e.Z
import sympy as sp
R_ = sp.Rational

def nt(coefs, prec):
    G = Ser({(n, 0): c for n, c in coefs.items()}, prec)
    return e.n_ser(G)

def jets_pm1(f, g, K):
    a = {0: kf(f), 1: kf(g)}
    slopes = []
    for t in (0, 1, 2):
        c = {0: a[0], 1: a[1], 2: kf(t)}
        S = nt(c, 3)
        print("order0 trial a2 =", t, S.c.get((0, 0)), "prec", S.prec)
    for j in range(1, K):
        v = {}
        for key, (t1, t2) in {"00": (0, 0), "10": (1, 0), "20": (2, 0), "01": (0, 1)}.items():
            c = {n: a[n] for n in range(j + 1)}
            c[j + 1] = kf(t1); c[j + 2] = kf(t2)
            S = nt(c, j + 3)
            assert S.prec >= j + 1, (j, S.prec)
            v[key] = S.c.get((j, 0), kf(0))
        slope = v["10"] - v["00"]
        assert v["20"] - v["10"] == slope
        assert v["01"] == v["00"], ("a_{j+2} enters", j)
        a[j + 1] = -v["00"] / slope
        slopes.append(e.rat(slope))
    return a, slopes

if __name__ == "__main__":
    t0 = time.time()
    f, g = 1, R_(2)
    a, sl = jets_pm1(f, g, 8)
    print("a:", [str(e.rat(a[n])) for n in sorted(a)])
    print("slopes:", [str(s) for s in sl], "expected 12 j (j+1) g^3:", [12 * j * (j + 1) * g**3 for j in range(1, 8)])
    print("a2 expected (1/6 - g^2)/2 =", (R_(1, 6) - g**2) / 2)
    print(time.time() - t0, "s")
