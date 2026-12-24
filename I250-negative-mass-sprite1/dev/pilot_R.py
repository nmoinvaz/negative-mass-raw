# development pilot (not a run of record): Y(t) on the diagonal for member + A x pulse, c = -1
import sys, os, time, json, math
sys.path.insert(0, os.path.expanduser("~/w250/notes/black_universe"))
import numpy as np
import evolve as ev
import evolve_potential as ep
c = -1.0
h = float(sys.argv[1]); ray = sys.argv[2]; X = float(sys.argv[3]); As = [float(a) for a in sys.argv[4].split(",")]
tend = float(sys.argv[5]) if len(sys.argv) > 5 else 30.0
mem = ep.Member(c); rc = 1.0
N = int(round(X / h)); par, st = ev.params(mem), ev.Static(mem, rc, N, h)
for A in As:
    t0 = time.time()
    d = ev.member_rays(mem, rc, N, h, pulse=dict(A=A, ray=ray, **ev.CRIT["pulse"]) if A != 0 else None)
    r = ev.evolve_dep(d, par, st, Y0=1e9, stop=False, record=True, tend=tend)
    rec = r["rec"]; t = rec["t"]; Y = rec["Y"]
    ok = np.isfinite(t)
    out = [f"h={h} ray={ray} A={A:+.1e} rows={r['rows']} secs={time.time()-t0:.0f}"]
    for tt in (1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20, 24, 28, 30):
        k = np.nanargmin(np.abs(t - tt)) if ok.any() else 0
        out.append(f"t={t[k]:.1f}:{Y[k]:+.2e}")
    print(" ".join(out), flush=True)
