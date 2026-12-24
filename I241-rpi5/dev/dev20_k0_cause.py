import sys, math, numpy as np
B = "/home/nathan/Source/negative-mass-i241/notes"
sys.path[:0] = [B + "/black_universe", B + "/wormhole_evolution"]
import evolve as ev, evolve_potential as ep
for c in (-1.5, -1.0):
    mem = ep.Member(c)
    for sg, name in ((+1, "x+ ray"), (-1, "x- ray")):
        for h in (0.02,):
            def ray(X, pad=None):
                N = int(round(X / h)); xs = sg * np.arange(N + 1) * h / ev.SQ2
                if pad:
                    xs = np.append(xs, sg * pad / ev.SQ2)
                return np.array(ev.tortoise_rho(mem, 1.0, xs))[:, :N + 1]
            a, b = ray(68.86), ray(145.0)
            n = a.shape[1]
            d = np.where((a != b[:, :n]).any(axis=0))[0]
            ap, bp = ray(68.86, pad=300.0), ray(145.0, pad=300.0)
            dp = int((ap != bp[:, :n]).any(axis=0).sum())
            print(f"c = {c:g}, {name}, h = {h:g}: end 68.86 against end 145: {len(d)} of {n} nodes differ"
                  + (f", first at x = {d[0]*h:.2f}, max |drho| {np.abs(a[0]-b[0,:n]).max():.1e}, |df| {np.abs(a[2]-b[2,:n]).max():.1e}" if len(d) else "")
                  + f"; both solved to end 300: {dp} differ")
