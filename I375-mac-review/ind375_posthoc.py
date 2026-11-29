#!/usr/bin/env python3
"""Post hoc (after ind375_run1): the Pade reading without Froissart doublets (a pole within 1e-8 of a zero of the numerator)."""
import json, sys
from fractions import Fraction
import numpy as np
import mpmath as mp
D = json.load(open(sys.argv[1]))
REC = {"1/10": 0.37111, "1/4": 0.93246, "1/2": 1.0017, "3/4": 0.68724, "1": 0.52449, "2": 0.25231, "4": 0.1253, "even": 0.926}
mp.mp.dps = 60
for g, R0 in REC.items():
    c = [Fraction(x) for x in D[g]["coef"]]
    if g == "even":
        c = c[0::2]
    rs = []
    for n in range(22, 30):
        p, q = mp.pade([mp.mpf(x.numerator) / x.denominator for x in c[: 2 * n + 1]], n, n)
        P = mp.polyroots(p[::-1], maxsteps=200, extraprec=200) if len(p) > 1 else []
        Q = mp.polyroots(q[::-1], maxsteps=200, extraprec=200)
        good = [z for z in Q if not P or min(abs(z - w) for w in P) > 1e-8]
        m = min(abs(z) for z in good)
        rs.append(float(mp.sqrt(m)) if g == "even" else float(m))
    print(f"g {g:5s}: record {R0:.5f}; Pade without doublets n = 22..29: median {np.median(rs):.5f} [{min(rs):.5f}, {max(rs):.5f}]; within 0.02: {abs(np.median(rs) - R0) <= 0.02}")
