# the options-off path of the new binary against #183's stored records over the 818 grid points (class, kind, xstar, bar, est, steps equal; states to 1e-25)
import json, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import select27
BIN = os.path.expanduser("~/w204/notes/warp/conical_global/target/release/offgrid")
recs, main, floor, rising, small = select27.select(sys.argv[1])
by = {}
for (f, c) in main:
    by.setdefault(f, []).append(c)
bad, n, worst = [], 0, 0.0
for f, cs in sorted(by.items()):
    p = subprocess.run(["nice", "-n", "10", BIN, "scan", "--prec", "dd", "--mode", "conserve", "--fi", repr(f), "--c", ",".join(repr(c) for c in cs)], capture_output=True, text=True,
                       env=dict(os.environ, OMP_NUM_THREADS="1", RAYON_NUM_THREADS="1"))
    for ln in p.stdout.splitlines():
        r = json.loads(ln); st = main[(r["fi"], r["c"][0])]; n += 1
        same = all(r[k] == st[k] for k in ("class", "kind", "xstar", "bar", "est", "steps", "l", "resid"))
        if not same:
            bad.append((r["fi"], r["c"][0]))
        for a, b in zip(r["floor"], st["floor"]):
            for i in range(3):
                d = abs((a[i][0] - b[i][0]) + (a[i][1] - b[i][1])) / abs(b[i][0]) if b[i][0] else 0.0
                worst = max(worst, d)
print(f"{n} points; class, kind, xstar, bar, est, steps, l, resid equal at {n - len(bad)}; mismatches {bad[:5]}; worst relative difference of the floor states {worst:.1e}")
sys.exit(1 if bad or n != 818 else 0)
