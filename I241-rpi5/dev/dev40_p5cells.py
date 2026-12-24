import sys
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
sys.argv = ["p5cells"]
import numpy as np
import evolve_endstate as es

hs = (0.01, 0.005, 0.0025)
wants = (2.0, 2.25, 2.5, 2.75)
recs = [es.planted_269(h, 0.05) for h in hs]
a = es.columns(recs[2](wants), wants)
for n in (0, 1):
    for col, m in zip(a[2:], es.match(a, recs[n], 3.0)[2:]):
        ref = m["ref4"]
        miss = ~np.isfinite(ref)
        for s in (1.0, -1.0):
            k = miss & (col.side == s)
            print(f"h = {hs[n]} x+ = {col.want}: side {s:+.0f}: {int(k.sum())} of {int((col.side == s).sum())} not compared"
                  + (f", r {col.r[k].min():.6g} - {col.r[k].max():.6g}, x- {col.xm[k].min():.4g} - {col.xm[k].max():.4g}" if k.any() else "")
                  + f"; column r_min {col.r_min:.6g} x_min {col.x_min:.4g} last r {col.r[-1]:.4g} last x- {col.xm[-1]:.4g}")
