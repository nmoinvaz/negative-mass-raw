#!/usr/bin/env python3
"""Own radius estimates of #375's conical series from the exact coefficients (README.md). Imports nothing from the repository."""
import json, os, sys
from fractions import Fraction
import numpy as np
import mpmath as mp
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
D = json.load(open(sys.argv[1]))
REC = {"1/10": 0.37111, "1/4": 0.93246, "1/2": 1.0017, "3/4": 0.68724, "1": 0.52449, "2": 0.25231, "4": 0.1253, "even": 0.926}
L1 = {"2": (0.252, 0.25308), "4": (0.12527, 0.12534)}
mp.mp.dps = 60
fails = []
for g, R0 in REC.items():
    c = [Fraction(x) for x in D[g]["coef"]]
    if MUT == "drop_last":
        c[-1] = Fraction(0)
    out = f"g {g:5s}: record R {R0:.5f}"
    if g in L1:
        k = np.arange(30, len(c))
        r = np.array([float(c[j] / c[j - 1]) for j in k])
        A = np.vstack([np.ones_like(k, dtype=float), 1.0 / k, 1.0 / k ** 2]).T
        co = np.linalg.lstsq(A, r, rcond=None)[0]
        R = -1.0 / co[0]
        alpha = co[1] / (-co[0]) - 1.0     # r = -(1/R)(1 - (1 + alpha)/k + ...)
        ok = L1[g][0] <= R <= L1[g][1]
        out += f"; own ratio fit R {R:.5f}, alpha {alpha:+.3f}: IND-R {'pass' if ok else 'FAIL'}"
        fails += [f"IND-R {g}"] * (not ok)
    if g == "even":                      # a series in z = eta^2
        c = c[0::2]
    rs = []
    for n in range(22, 30):
        p, q = mp.pade([mp.mpf(x.numerator) / x.denominator for x in c[: 2 * n + 1]], n, n)
        roots = mp.polyroots(q[::-1], maxsteps=200, extraprec=200)
        m = min(abs(z) for z in roots)
        rs.append(float(mp.sqrt(m)) if g == "even" else float(m))
    med = float(np.median(rs))
    ok = abs(med - R0) <= 0.02
    out += f"; own Pade [n/n] n = 22..29: median {med:.5f} [{min(rs):.5f}, {max(rs):.5f}]: IND-P {'pass' if ok else 'FAIL'}"
    fails += [f"IND-P {g}"] * (not ok)
    print(out, flush=True)
print(f"failed {fails}; mutation {MUT}")
sys.exit(1 if fails else 0)
