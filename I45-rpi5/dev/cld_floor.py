import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, "/home/nathan/Source/negative-mass-i45/notes/ghost_admixture")
import numpy as np, admix, check_admix as ca
ec = ca.load_cld()
n, dx, A = 3, 2e-3, 0.15
Lg, rmax, t_end, cfl = 0.05, 30.0, 3.0, 0.3
for rel in (1e-3, 1e-7):
    res = admix.run(A, 0.0, n=n, dx=dx, Lg=Lg, rmax=rmax, t_end=t_end, cfl=cfl, disp_tmin=1e9, dt_floor_rel=rel)
    r = ec.make_grid(dx, Lg, rmax)
    chi, X, Pt = ec.initial_data(r, A, 3.0, 1.0)
    pw = np.stack([r ** (n - 1), r ** -1.0, r ** (n - 2.0), r ** -2.0, r ** float(n), r ** (n + 1.0)])
    pw[1, 0] = pw[2, 0] = pw[3, 0] = 0.0
    for crel in (1e-3, 1e-7):
        out = ec.evolve(r, chi, X, Pt, float(n), 0, 0.0, t_end, cfl, 0.5, 0.9999, 0.01, 1e9, 0.1, 1e9, 0.0, 1, pw, 6.0,
                        crel * dx * cfl, 400, 0.0)
        d = max(np.abs(res["chi"][0] - chi).max(), np.abs(res["X"][0] - X).max(), np.abs(res["Pt"][0] - Pt).max())
        print(f"admix floor {rel:g}  CLD floor {crel:g}: status {res['status']}/{out[0]} t {res['t']!r}/{out[1]!r} same_t {res['t']==out[1]} max diff {d:.2e}", flush=True)
