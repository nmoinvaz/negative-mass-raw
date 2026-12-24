import sys, math, numpy as np
sys.argv = ["x", "--raw=/home/nathan/Source/negative-mass-raw/I241-rpi5"]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import evolve_endstate as es
ep = es.ep
BANDS = (0, 1.5, 2, 3, 5, 10, 20, 50, 1e3, 1e9)
for c in (-1.0, -1.5):
    mem = ep.Member(c)
    for h in (0.02, 0.01, 0.005):
        rec = es.planted_rec(mem, h, es.shift_of(c), es.a_star(c, h), es.delta(c, h))
        for col in es.columns(rec((6.0, 8.0)), (6.0, 8.0)):
            d = np.abs(col.M / es.m_b(mem, col.r, col.side, 1.0) - 1)
            hi = max(1.0, 1.0)
            row = []
            for lo, up in zip(BANDS, BANDS[1:]):
                for side, tag in ((1.0, "+"), (-1.0, "-")):
                    sel = (col.r >= lo) & (col.r < up) & (col.side == side)
                    if sel.any():
                        row.append(f"[{lo:g},{up:g}){tag} {d[sel].max():.1e}")
            print(f"c {c:g} h {h:g} x+ {col.want:g}: r max {col.r.max():.4g}; " + "; ".join(row), flush=True)
