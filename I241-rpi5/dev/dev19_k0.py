import sys, time
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import numpy as np, evolve as ev, evolve_potential as ep
for c in (-1.5, -1.0):
    mem = ep.Member(c)
    for h in (0.02,):
        t = time.time()
        a = ev.extract_mode(mem, 1.0, h, 75.0)
        b = ev.extract_mode(mem, 1.0, h, 145.0)
        print("t", time.time() - t, a[2]["js"], b[2]["js"], a[2]["K"], b[2]["K"], a[2]["Yc"], b[2]["Yc"])
        for k, (x, y) in enumerate(zip(a[:2], b[:2])):
            n = min(x.shape[1], y.shape[1])
            ne = np.where((x[:, :n] != y[:, :n]).any(axis=0))[0]
            print(c, "dR" if k == 0 else "dL", n, len(ne), (ne[:5], ne[-5:]) if len(ne) else "", np.abs(x[:, :n] - y[:, :n]).max())
