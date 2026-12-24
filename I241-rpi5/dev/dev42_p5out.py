"""where P5's compared cells that are outside the band sit"""
import sys
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
sys.argv = ["p5out"]
import numpy as np
import evolve_endstate as es

hs = (0.01, 0.005, 0.0025)
wants = (2.5, 2.75)
recs = [es.planted_269(h, 0.05) for h in hs]
a = es.columns(recs[2](wants), wants)
coarse, mid = (es.match(a, recs[n], 3.0) for n in (0, 1))
for col, m1, m2 in zip(a, coarse, mid):
    q = es.order_cells(col, m2, m1)
    out = np.isfinite(q) & ~es.in_band(q)
    last = [float(es.columns(r((col.want,)), (col.want,))[0].r.max()) for r in recs]
    d23 = (m2["ref4"] - col.M) / col.M
    print(f"x+ = {col.want}: {int(out.sum())} compared cells out of band; r_min {col.r_min:.6g}; largest r on the column at h = 0.01, 0.005, 0.0025: "
          + ", ".join(f"{v:.6g}" for v in last))
    for s in (1.0, -1.0):
        k = out & (col.side == s)
        both = np.isfinite(q) & (col.side == s)
        if k.any():
            print(f"  side {s:+.0f}: {int(k.sum())} of {int(both.sum())}; r {col.r[k].min():.6g} - {col.r[k].max():.6g}, x- {col.xm[k].min():.4g} - {col.xm[k].max():.4g}; "
                  f"ratio {np.nanmin(q[k]):.3g} to {np.nanmax(q[k]):.3g}; |dM/M| of 0.005 against 0.0025 there max {np.abs(d23[k]).max():.2e}, median over compared {np.nanmedian(np.abs(d23[both])):.2e}")
