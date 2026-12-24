"""on the stored development columns: which cells of the finer run have a partner in the coarser, and linear against cubic in x+"""
import sys
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
sys.argv = ["cover", "--raw=/home/nathan/Source/negative-mass-raw/I241-rpi5"]
import numpy as np
import evolve_endstate as es

for c in es.MEMBERS:
    a = es.columns(es.case(c, 0.01, 1e-4), es.SLICES)
    rec = es.recorder(c, 0.02, 1e-4)
    for col, m in zip(a, es.match(a, rec, es.XP)):
        ref = m["ref4"]
        miss = ~np.isfinite(ref)
        print(f"c = {c:g} x+ = {col.want:g}: {m['how']}, dM (linear rule) {m['dM']:.3e}; {int(miss.sum())} of {len(miss)} cells without partner, "
              f"r {col.r.min():.5g} - {col.r.max():.5g}, x- to {col.xm[-1]:.3f}, x_min {col.x_min:.3f}")
        if miss.any():
            for s in (1.0, -1.0):
                k = miss & (col.side == s)
                if k.any():
                    print(f"      side {s:+.0f}: {int(k.sum())} cells, r {col.r[k].min():.6g} - {col.r[k].max():.6g}, x- {col.xm[k].min():.3f} - {col.xm[k].max():.3f}")
