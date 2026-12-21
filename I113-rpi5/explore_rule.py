import sys, time, numpy as np
sys.path.insert(0, '.'); sys.path.insert(0, '/tmp/claude-1000/s/375484410554/scratchpad')
import fd_check as F
from proto import *
SHOOT = {1.5: 1.2704e-2, 2.0: CRATE[2.0], 3.0: CRATE[3.0]}
prev = {}
for alpha in (1.5, 2.0, 3.0):
    P = star_of(SNAP, alpha, -1); rh = r_half(P); wd = wall_width(P)
    g = wall_grid(rh, wd, 10.0)
    for n in (250, 400):
        t = time.time(); v = F.fd_eigs(P, n, grid=g); v = v[np.abs(v) > 1e-8][0]
        e = (v - SHOOT[alpha]) / SHOOT[alpha]
        p = (np.log(prev[alpha] / e) / np.log(399 / 249)) if alpha in prev else float('nan')
        prev[alpha] = e
        print(f"alpha={alpha} r_half={rh:.4f} width(r10-r90)={wd:.4f} amp=10 n={n}: lowest={v:.9e} rel={e:+.3e} order_from_error={p:.2f} ({time.time()-t:.0f}s)", flush=True)
