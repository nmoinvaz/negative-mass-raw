import sys, math, time, numpy as np
sys.path.insert(0, "/home/nathan/Source/negative-mass-i231/notes/wormhole_evolution")
import ct_convergence as ct  # frozen code at 089c272
H0 = ct.H0
tols = (1e-2, 1e-3)
out = {}
for m in range(0, 6):
    h = H0 / 2 ** m
    t0 = time.time()
    d = ct.data("normal", h)
    sw = ct.sweep(d, tols, 1e-2, 0.03)
    j = np.arange(sw["rows"]); t = math.sqrt(2) * (j + 0.5) * h; g = sw["g"]
    row = [h]
    for tol in tols:
        ev = ct.cell_event(sw, tol)
        jj = ev["j"]
        # linear crossing of g = -tol between rows jj-1 and jj
        f = (g[jj-1] + tol) / (g[jj-1] - g[jj])
        ti = t[jj-1] + f * (t[jj] - t[jj-1])
        row += [ev["t"], ti, ev["i"] - jj]
    out[m] = row
    print(f"m={m} h={h:.6f} {time.time()-t0:.1f}s  tol1e-2: t_cell={row[1]:.5f} t_interp={row[2]:.5f} (i-j={row[3]})  tol1e-3: t_cell={row[4]:.5f} t_interp={row[5]:.5f}", flush=True)
for k in (1, 2):
    for name, col in (("cell 1e-2", 1), ("interp 1e-2", 2), ("cell 1e-3", 4), ("interp 1e-3", 5)):
        ts = [out[m][col] for m in out]
        dd = np.diff(ts)
        print(name, "t:", ["%.5f" % x for x in ts], "diffs:", ["%.5f" % x for x in dd], "ratios:", ["%.3f" % (dd[i]/dd[i+1]) for i in range(len(dd)-1)])
    break
