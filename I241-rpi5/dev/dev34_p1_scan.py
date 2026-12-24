import sys, math, numpy as np
sys.argv = ["x", "--raw=/home/nathan/Source/negative-mass-raw/I241-rpi5"]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import evolve_endstate as es
ep = es.ep
for c, wants in ((-1.5, (7.5, 7.75, 8.0, 8.25, 8.5, 8.75)), (-1.0, (4.0, 5.0, 6.0, 6.5, 7.0, 7.5))):
    mem = ep.Member(c)
    recs = {h: es.planted_rec(mem, h, es.shift_of(c), es.a_star(c, h), es.delta(c, h)) for h in (0.01, 0.005)}
    cols = {h: es.columns(recs[h](wants), wants) for h in recs}
    ms = es.match(cols[0.01], recs[0.005], 9.0)
    for a, b, m in zip(cols[0.01], cols[0.005], ms):
        out = [f"c {c:g} x+ {a.want:g}:"]
        for h, col in ((0.01, a), (0.005, b)):
            behind = col.r[col.side < 0]
            top = behind.max() if len(behind) else col.r_min
            d, bb = es.fit_b(mem, col)
            out.append(f"h {h:g} minimum inside {col.inner}, r behind to {top:.4g}, d {d:.1e}, b {bb:.6f};")
        out.append(f"h 0.01 against 0.005 M {m['dM']:.1e} ({m['how']})")
        print(" ".join(out), flush=True)
