import sys, math, numpy as np
sys.argv = ["x", "--raw=/home/nathan/Source/negative-mass-raw/I241-rpi5"]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import evolve_endstate as es
mem, ref = es.Throat(-1.5, 1.2), es.ep.Member(-1.5)
wants = (5.0, 5.5, 6.0, 7.0, 7.5, 8.0, 8.25)
for h in (0.01, 0.005):
    rec = es.planted_rec(mem, h, es.shift_of(-1.5))
    for col in es.columns(rec(wants), wants):
        d, b = es.fit_b(ref, col)
        behind = col.r[col.side < 0]
        print(f"h {h:g} x+ {col.want:g}: minimum inside {col.inner}, smallest r {col.r_min:.6f} at x- {col.x_min:.2f} (x- to {col.xm[-1]:.2f}), r behind to {behind.max() if len(behind) else col.r_min:.4g}, d {d:.1e} at b {b:.6f}", flush=True)
