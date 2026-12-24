import sys, math, numpy as np
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import evolve_potential as ep
d = np.load(sys.argv[1]); XS, cols, h, c, K = d["XS"], d["cols"], float(d["h"]), float(d["c"]), float(d["K"])
for n, x in enumerate(XS):
    r, f, ph, rp, rm = cols[n]
    ok = np.isfinite(r)
    if not ok.any():
        continue
    F = -2 * np.exp(f) * rp * rm
    q = F / r**2
    rho = np.tan(ph / math.sqrt(2))
    G = rho * (K + rho * (c + K * np.arctan(rho))) / (1 + rho**2)
    V3 = np.array([ep.pot(p, c, K)[0] for p in np.nan_to_num(ph)]) / 3
    lam = r / np.sqrt(1 + rho**2)
    jm = int(np.nanargmin(r))
    print(f"x+={x}: rows ok to x-={np.where(ok)[0].max() * h:.2f}; r_min={r[jm]:.4f} at x-={jm * h:.2f} phi={ph[jm]:.3f}")
    for xm in (0.5, 2, 5, 8, 10, 12, 14, 16, 18, 20, 22, 24, 25):
        j = int(round(xm / h))
        if ok[j]:
            print(f"   x-={xm:4} r={r[j]:11.4f} M={0.5 * r[j] * (1 - F[j]):13.6g} phi={ph[j]:+.5f} -Mr3={q[j]:+.5f} (M/(-c r^3))-1={0.5 * r[j] * (1 - F[j]) / (-c * r[j]**3) - 1:+.2e} q+V/3={q[j] + V3[j]:+.2e} q-G={q[j] - G[j]:+.2e} lam={lam[j]:.4f}")
