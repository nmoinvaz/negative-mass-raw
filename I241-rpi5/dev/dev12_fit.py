import sys, math, numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import evolve_potential as ep
d = np.load(sys.argv[1]); XS, cols, h, c, K = d["XS"], d["cols"], float(d["h"]), float(d["c"]), float(d["K"])
mem = ep.Member(c)

def m269(r, lam):
    rho = -np.sqrt(np.maximum((r / lam)**2 - 1, 0))
    R2 = 1 + rho**2
    q = rho * (K + rho * (c + K * np.arctan(rho))) / R2 + rho**2 / (lam**2 * R2**2)
    return 0.5 * r * (1 - r**2 * q)

def mstat(r, b):
    rho = -np.sqrt(np.maximum((r / b)**2 - 1, 0))
    return 0.5 * r * (1 - (mem.A(rho) + 1 / b**2 - 1) * b**2 * rho**2 / (1 + rho**2))

for n, x in enumerate(XS):
    if x < 40:
        continue
    r, f, ph, rp, rm = cols[n]
    ok = np.isfinite(r)
    F = -2 * np.exp(f) * rp * rm
    M = 0.5 * r * (1 - F)
    jt = int(np.nanargmin(r))
    for phw in (-1.9, -2.0, -2.1):
        w = ok & (np.arange(len(r)) > jt) & (ph <= phw)
        if w.sum() < 5:
            continue
        out = [f"x+={x:6} phi<={phw}: n={w.sum():5} x- {np.where(w)[0].min()*h:.2f}-{np.where(w)[0].max()*h:.2f} r {r[w].min():.0f}-{r[w].max():.0f}"]
        lam_eff = r[w] / np.sqrt(1 + np.tan(ph[w] / math.sqrt(2))**2)
        out.append(f"lam_eff {lam_eff.min():.3f}..{lam_eff.max():.3f}")
        for name, fn in (("269", m269), ("stat", mstat)):
            best = minimize_scalar(lambda p: np.max(np.abs(M[w] / fn(r[w], p) - 1)), bounds=(0.9 * lam_eff.min(), 1.1 * lam_eff.max()), method="bounded", options={"xatol": 1e-9})
            out.append(f"{name}: p={best.x:.4f} max={best.fun:.3e}")
        ds = M[w] / (-c * r[w]**3) - 1
        out.append(f"dS: max={np.abs(ds).max():.3e}")
        print(" | ".join(out))
