# development pilot: tuned family = member + A x (left-ray pulse), c = -1, departure at Y0 with tmin; bisect + a short series
import sys, os, time, math
sys.path.insert(0, os.path.expanduser("~/w250/notes/black_universe"))
import numpy as np
import evolve as ev, evolve_potential as ep
c = -1.0; mem = ep.Member(c); rc = 1.0
h = float(sys.argv[1]); X = float(sys.argv[2]); ray = sys.argv[3]; tmin = float(sys.argv[4]); Y0 = float(sys.argv[5])
N = int(round(X / h)); par, st = ev.params(mem), ev.Static(mem, rc, N, h)
def run(A):
    d = ev.member_rays(mem, rc, N, h, pulse=dict(A=A, ray=ray, **ev.CRIT["pulse"]))
    r = ev.evolve_dep(d, par, st, Y0=Y0, tmin=tmin)
    dp = r["dep"]
    return dict(A=A, fate=0 if dp is None else dp["sign"], T=None if dp is None else dp["T"])
t0 = time.time()
for br in (1e-5, 1e-4, 1e-3):
    try:
        lo, hi, fl, k = ev.bisect(run, -br, br, 1e-14); break
    except RuntimeError as e:
        print("bracket", br, e, flush=True)
ps = 0.5*(lo+hi)
print(f"h={h} ray={ray} A*={ps:.6e} runs={k} secs={time.time()-t0:.0f}", flush=True)
rows = ev.series(run, ps, np.arange(4.0, 10.01, 0.5))
for r in rows: print(f"e={r['e']:.2f} side={r['side']:+d} fate={r['fate']:+d} T={r['T']}")
for w in [(1e-7,1e-5),(1e-8,1e-6)]:
    print(w, ev.fit_joint(rows, ps, w, 1))
