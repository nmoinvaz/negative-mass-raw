import sys, math, numpy as np
sys.path.insert(0, "/home/nathan/Source/negative-mass-i231/notes/wormhole_evolution")
import ct_convergence as ct  # frozen code at 089c272
H0 = ct.H0
tols = (1e-2, 1e-3, 1e-4)
res = {}
for m in range(0, 4):
    h = H0 / 2 ** m
    d = ct.data("normal", h)
    sw = ct.sweep(d, tols, 1e-2, 0.05)
    res[m] = sw
    j = np.arange(sw["rows"]); t = SQ = None
import pickle
tt = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.3, 3.5, 3.7, 3.8, 3.9])
for m, sw in res.items():
    h = sw["h"]; j = np.arange(sw["rows"]); t = math.sqrt(2) * (j + 0.5) * h
    g = sw["g"]; ig = sw["ig"]
    off = np.abs(ig - j)
    print(f"m={m} h={h:.6f}: rows {sw['rows']}; max |argmin - diag| for t in [1, event] = {off[(t>1)].max()}")
    print("   g at t:", ["%.3e" % np.interp(x, t, g) for x in tt])
