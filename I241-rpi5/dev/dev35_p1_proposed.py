import sys, math, numpy as np
sys.argv = ["x", "--raw=/home/nathan/Source/negative-mass-raw/I241-rpi5"]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import evolve_endstate as es
ep = es.ep
for c, wants in ((-1.5, (8.0, 8.25)), (-1.0, (5.0, 6.0))):
    mem = ep.Member(c)
    for pert, hs in ((None, (0.01, 0.005)), ("pot101", (0.01,))):
        recs = {h: es.planted_rec(mem, h, es.shift_of(c), es.a_star(c, h), es.delta(c, h), pert) for h in (0.01, 0.005)}
        cols = {h: es.columns(recs[h](wants), wants) for h in hs}
        for h, cc in cols.items():
            dr, dM = es.static_test(cc)
            fits = [es.fit_b(mem, col) for col in cc]
            print(f"c {c:g} h {h:g} {pert or 'unmutated'}: " + "; ".join(f"x+ {col.want:g}: d {f[0]:.1e} at b {f[1]:.6f}" for col, f in zip(cc, fits)) + f"; static min r {dr:.1e}, M {dM:.1e}", flush=True)
        if pert is None:
            for m in es.match(cols[0.01], recs[0.005], 9.0):
                print("    h 0.01 against 0.005: " + es.match_text(m), flush=True)
