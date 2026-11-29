import sys, os, time
from fractions import Fraction as Fr
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i417/notes/warp"))
import conical_params_starts as ps
import sympy as sp
g, _ = ps.cg.get_series()
Fi, a4 = ps.cg.cl.Fi, sp.Symbol("a4_0", real=True)
print(len(g.d), max(n for n, j in g.d), max(j for n, j in g.d))
t = time.time()
bad = 0; tot = 0; maxdeg = [0, 0]
polys = {}
for k, v in g.d.items():
    try:
        P = sp.Poly(v, Fi, a4, domain="QQ")
    except Exception as e:
        bad += 1; continue
    polys[k] = [(m, Fr(int(c.p), int(c.q))) for m, c in P.terms()]
    tot += len(polys[k])
    for m, _ in polys[k]:
        maxdeg[0] = max(maxdeg[0], m[0]); maxdeg[1] = max(maxdeg[1], m[1])
print("bad", bad, "terms", tot, "maxdeg", maxdeg, time.time() - t, "s")
f, C = Fr(0.25), Fr(-3000)
t = time.time()
ref = ps.ser_coefs(f, C); t1 = time.time() - t
t = time.time()
mx = 0
for k, terms in polys.items():
    val = sum(c * f ** m[0] * C ** m[1] for m, c in terms)
    mv = ps.fr_mp(val)
    mx = max(mx, abs(mv - ref[k]) / (abs(ref[k]) + 1e-300))
print("subs", t1, "poly", time.time() - t, "maxrel", mx)
