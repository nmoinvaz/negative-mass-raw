import sys, math, time, numpy as np
sys.path.insert(0, "/home/nathan/Source/negative-mass-i231/notes/wormhole_evolution")
import ct_convergence as ct  # frozen code at 089c272
H0 = ct.H0
tols = (1e-2, 1e-3)
def interp(sw, tol):
    ev = ct.cell_event(sw, tol)
    if ev is None: return None
    h = sw["h"]; g = sw["g"]; jj = ev["j"]
    f = (g[jj-1] + tol) / (g[jj-1] - g[jj])
    return ev, (jj - 1 + f + 0.5) * h * math.sqrt(2)   # on the diagonal
print("ghost (dev, coarsest two h only)")
for m in (0, 1):
    h = H0 / 2 ** m
    sw = ct.sweep(ct.data("ghost", h), tols, 1e-2, 0.03)
    for tol in tols:
        ev, ti = interp(sw, tol)
        print(f" m={m} tol={tol}: cell j={ev['j']} i={ev['i']} t_cell={ev['t']:.5f} t_interp={ti:.5f}; argmin-diag at event row {sw['ig'][ev['j']]-ev['j']}")
print("static A=0 (dev, coarsest two h)")
for m in (0, 1):
    h = H0 / 2 ** m
    t0 = time.time()
    sw = ct.sweep(ct.data("static", h), tols, 1e-2, 0.03)
    for tol in tols:
        r = interp(sw, tol)
        if r is None: print(f" m={m} tol={tol}: none in {sw['rows']} rows"); continue
        ev, ti = r
        print(f" m={m} tol={tol}: t_cell={ev['t']:.5f} t_interp={ti:.5f} i-j={ev['i']-ev['j']}  ({time.time()-t0:.1f}s)")
