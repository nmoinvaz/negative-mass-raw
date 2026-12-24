"""which cells of P5 have no partner: the reach past the minimum of the lowest column the cubic uses (labels on the 0.02 grid)"""
import sys, math
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
sys.argv = ["p5reach"]
import numpy as np
import evolve_endstate as es

hs = (0.01, 0.005, 0.0025)
wants = (2.5, 2.75)
recs = [es.planted_269(h, 0.05) for h in hs]
a = es.columns(recs[2](wants), wants)
matches = [es.match(a, recs[n], 3.0) for n in (0, 1)]
for k, col in enumerate(a):
    q = es.order_cells(col, matches[1][k], matches[0][k])
    miss, past = ~np.isfinite(q), col.side == -1
    top = col.r[past].max() - col.r_min
    print(f"x+ label {col.want} (x+ = {col.xp:.5f}): r - min r reaches {top:.4f} past the minimum; without a partner {int(miss.sum())} of {len(q)}, of which before the minimum {int((miss & ~past).sum())}")
    for n, h in enumerate(hs[:2]):
        x = matches[n][k]["x"]
        L = round(0.02 * math.floor((x + h / 2) / 0.02 + 1e-9) - 0.02, 2)
        low = es.columns(recs[n]((L,)), (L,))[0]
        reach = low.r[low.side == -1].max() - low.r_min
        print(f"  h = {h:g}: ray x+ = {x:.6f}, lowest column x+ = {low.xp:.4f} ({x - low.xp:.4f} below) reaches {reach:.4f} ({100 * reach / top:.1f} %); finest cells past the minimum above that {int((past & (col.r - col.r_min > reach)).sum())}")
