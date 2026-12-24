import sys, os, time, math
sys.path.insert(0, os.path.expanduser("~/w250/notes/black_universe"))
import numpy as np
import evolve as ev, evolve_potential as ep
mem = ep.Member(-1.0); rc = 1.0
h = float(sys.argv[1]); As = float(sys.argv[2]); X = 20.0
N = int(round(X / h)); par, st = ev.params(mem), ev.Static(mem, rc, N, h)
for A in (As, 0.0, 3*As):
    d = ev.member_rays(mem, rc, N, h, pulse=dict(A=A, ray="-", **ev.CRIT["pulse"]) if A else None)
    r = ev.evolve_dep(d, par, st, Y0=1e9, stop=False, record=True, tend=14.0)
    t, Y = r["rec"]["t"], r["rec"]["Y"]
    print(f"A={A:.3e}", " ".join(f"t={tt}:{Y[np.nanargmin(abs(t-tt))]/2e-5:+.3f}" for tt in (1,2,3,4,5,6,7,8,9,10,12,14)))
