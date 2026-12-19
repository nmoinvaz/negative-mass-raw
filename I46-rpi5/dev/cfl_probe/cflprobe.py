import sys, json, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i46/notes/ghost_admixture")
import omap, admix
dx = float(sys.argv[1])
pts = [tuple(map(float, s.split(","))) for s in sys.argv[2].split(";")]
cfls = [float(c) for c in sys.argv[3].split(",")]
for (B, p) in pts:
    row = []
    for cfl in cfls:
        cfg = omap.make_cfg(dx, cfl)
        t0 = time.time()
        res = admix.run(p, B, **cfg)
        rec = omap.record(res, p, B, time.time() - t0, "probe")
        c = omap.classify(rec)
        row.append(f"cfl {cfl}: {c['cls']}{c['sub']} st{rec['status']} pk{rec['peak']:.3f} t{rec['t']:.3f}")
    print(f"B {B} p {p}: " + " | ".join(row), flush=True)
