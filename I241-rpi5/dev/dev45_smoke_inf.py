# smoke test of the c = -1 verdict path: h = 0.005 stands for h = 0.01 and the order ratios are made up. Not of record; only the code path is read.
import sys
import numpy as np
S = "/tmp/claude-1000/s/843924826223/scratchpad/dev2/smoke"
sys.argv += [f"--raw={S}"]
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import evolve_endstate as es

es.FINE[-1.0], es.ORDER_H[-1.0] = (0.01, 0.005), 0.02
es.FINE[-1.5] = (0.02, 0.01)
rec, oc = es.recorder, es.order_cells
es.recorder = lambda c, h, dA, **kw: rec(c, 0.01 if h == 0.005 else h, dA, **kw)
rng = np.random.default_rng(1)
es.order_cells = lambda a, mid, coarse, scale=(1, 1, 1): np.where(np.isfinite(oc(a, mid, coarse, scale)) | (mid["ref4"] is not None), 4.0 + (rng.random(len(a.r)) < 0.05), np.nan)
for c in (-1.0, -1.5):
    outs = {h: es.case(c, 0.01 if h == 0.005 else h, 1e-4) for h in ((0.02, 0.01, 0.005) if c == -1.0 else (0.02, 0.01))}
    for row in es.verdicts(c, 1e-4, outs):
        es.say(f"ROW {row}")
