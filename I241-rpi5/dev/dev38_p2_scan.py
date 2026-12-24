import sys, math, numpy as np
sys.argv = ["x", "--raw=/home/nathan/Source/negative-mass-raw/I241-rpi5"]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import evolve_endstate as es
mem, ref = es.Throat(-1.5, 1.2), es.ep.Member(-1.5)
wants = (9.0, 10.0, 10.5, 11.0, 11.5, 12.0, 12.5, 13.0, 13.5)
recs, cols = {}, {}
for h in (0.01, 0.005):
    data = es.Data(mem, h, int(round(15.0 / h)), int(round(es.XM / h)))
    par = es.params(mem)
    recs[h] = lambda xs, data=data, par=par: es.record(data, mem.rh + es.shift_of(-1.5), xs, par)
    cols[h] = es.columns(recs[h](wants), wants)
    for col in cols[h]:
        d, b = es.fit_b(ref, col)
        behind = col.r[col.side < 0]
        print(f"h {h:g} x+ {col.want:g}: minimum inside {col.inner}, smallest r {col.r_min:.6f}, r behind to {behind.max() if len(behind) else col.r_min:.4g}, d {d:.1e} at b {b:.6f}", flush=True)
for m in es.match(cols[0.01], recs[0.005], 14.9):
    print("  h 0.01 against 0.005: " + es.match_text(m), flush=True)
