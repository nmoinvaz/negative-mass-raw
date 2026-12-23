import sys, os, json, time, math
sys.path.insert(0, os.path.expanduser("~/w240/notes/black_universe")); sys.path.insert(0, os.path.expanduser("~/w240/notes/wormhole_evolution"))
import numpy as np, evolve as ev, evolve_potential as ep
_tr = ev.tortoise_rho; _cache = {}
def tr(mem, rc, xs):
    k = (mem.c, rc, xs.tobytes() if hasattr(xs, "tobytes") else None)
    if k not in _cache: _cache[k] = _tr(mem, rc, xs)
    return _cache[k]
ev.tortoise_rho = tr
c=-1.5; rc=1.0
ray, xc, w, h, X = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
tmin = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
mem = ep.Member(c); N = int(round(X/h)); par = ev.params(mem); st = ev.Static(mem, rc, N, h)
def run(A, rec=False, tend=None):
    d = ev.member_rays(mem, rc, N, h, pulse=dict(A=A, ray=ray, xc=xc, w=w))
    r = ev.evolve_dep(d, par, st, Y0=2e-5, tmin=tmin, record=rec, stop=not rec, tend=tend)
    dp = r["dep"]
    out = dict(A=A, fate=0 if dp is None else dp["sign"], T=None if dp is None else dp["T"])
    return (out, r) if rec else out
t0 = time.time()
# scan fate vs A
print("config", sys.argv[1:], flush=True)
for A in [-1e-4,-3e-5,-1e-5,-3e-6,-1e-6,0,1e-6,3e-6,1e-5,3e-5,1e-4]:
    o = run(A); print("scan", A, o["fate"], None if o["T"] is None else round(o["T"],2), round(time.time()-t0,1), flush=True)
lo, hi, fl, k = ev.bisect(run, -3e-5, 3e-5, 1e-14)
ps = 0.5*(lo+hi); print("A*", ps, "runs", k, round(time.time()-t0,1), flush=True)
o, r = run(ps, rec=True, tend=16.0)
rec = r["rec"]; t = rec["t"]; Y = rec["Y"]
m = np.isfinite(t)
print("tuned Y(t)/Y0:", " ".join(f"{tt:.1f}:{yy/2e-5:+.3f}" for tt, yy in zip(t[m][::40], Y[m][::40])), flush=True)
rows = ev.series(run, ps, list(np.arange(4.5,8.01,0.25)))
print("series (e side T fate):", " ".join(f"{r['e']:.1f}/{r['side']:+d}:{r['T']:.2f}/{r['fate']:+d}" for r in rows), flush=True)
