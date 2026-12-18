"""B = 0 classification at p' = P0 (1 + eps) for eps from 1e-8 to 1e-4, six points per decade, one jsonl line per run.
P0 is the first switch found by the B = 0 bisection of the same configuration."""
import json, math, sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, "/home/nathan/Source/negative-mass-i45/notes/ghost_admixture")
import admix
dx, Lg, P0, out = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
base = dict(n=2, dx=dx, Lg=Lg, rg=3.0, dg=1.0, disp_tmin=7.0)
done = set()
try:
    done = {json.loads(l)["k"] for l in open(out) if l.strip()}
except FileNotFoundError:
    pass
for k in range(0, 25):
    if k in done:
        continue
    eps = 10 ** (-8 + k / 6.0)
    p = P0 * (1.0 + eps)
    t0 = time.time()
    r = admix.run(p, 0.0, **base)
    rec = dict(k=k, eps=eps, p=p, status=r["status"], t=r["t"], peak=r["peak"], nsteps=r["nsteps"], wall=time.time() - t0, dx=dx, P0=P0)
    with open(out, "a") as f:
        f.write(json.dumps(rec) + "\n")
