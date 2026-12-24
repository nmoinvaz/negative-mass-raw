"""where P5's ratio comes from: same data, no ray matching, fourth-order interpolation to the finest run's cells"""
import sys
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
sys.argv = ["p5diag"]
import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
import evolve_endstate as es

hs = (0.01, 0.005, 0.0025)
for X in (2.5, 2.75):
    wants = tuple(round(X + 0.02 * k, 2) for k in range(-3, 4))
    cols = [es.columns(es.planted_269(h, 0.05)(wants), wants) for h in hs]
    a = cols[2][3]
    xs, xm = a.xp, a.xm
    keep = (xm > 0.02) & (xm < xm[-1] - 0.02)
    out = {}
    for name in ("r", "phi", "M"):
        for how in ("cubic", "linear-x+", "pchip-x-"):
            v = []
            for run in cols:
                m = min(len(c.r) for c in run)
                on = []
                for c in run:
                    f = PchipInterpolator if how == "pchip-x-" else CubicSpline
                    on.append(f(c.xm[:m], getattr(c, name)[:m])(xm))
                x = np.array([c.xp for c in run])
                if how == "linear-x+":
                    k = np.searchsorted(x, xs) - 1
                    t = (xs - x[k]) / (x[k + 1] - x[k])
                    v.append((1 - t) * on[k] + t * on[k + 1])
                else:
                    v.append(CubicSpline(x, np.array(on), axis=0)(xs))
            v[2] = getattr(a, name)
            d12, d23 = (v[0] - v[1])[keep], (v[1] - v[2])[keep]
            q = d12 / d23
            out[name, how] = (np.percentile(q, (10, 50, 90)), es.in_band(q).mean(), np.median(np.abs(d23 / v[2][keep])))
    print(f"x+ = {X}: xp of the three runs {[round(c[3].xp, 5) for c in cols]}, min r {[float(c[3].r_min) for c in cols]}")
    for k, (p, frac, size) in out.items():
        print(f"  {k[0]:4s} {k[1]:10s} ratio 10/50/90 % {p[0]:.3f} {p[1]:.3f} {p[2]:.3f}; in band {100 * frac:5.1f} %; median |d23/v| {size:.2e}")
