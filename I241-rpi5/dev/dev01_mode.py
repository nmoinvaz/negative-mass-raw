import sys, time, math
sys.path.insert(0, "/home/nathan/Source/negative-mass-i241/notes/black_universe")
import numpy as np
import evolve as ev, evolve_potential as ep
c, h = float(sys.argv[1]), float(sys.argv[2])
mem = ep.Member(c)
t = time.time()
dR, dL, info = ev.extract_mode(mem, 1.0, h, 50.0 + 25.0)
print("extract", time.time() - t, info)
np.savez(f"mode_c{c:g}_h{h:g}.npz", dR=dR, dL=dL)
N = dL.shape[1] - 1
s = np.arange(N + 1) * h
rho, A, f = ev.tortoise_rho(mem, 1.0, -s / ev.SQ2)
z = rho - mem.rh
for x in (5, 10, 15, 20, 25, 30, 35, 40, 45, 50):
    j = int(round(x / h))
    print(f"x-={x:3d} z={z[j]:.3e}  dL={dL[:, j]}  inc={np.diff(dL[:, j-1:j+2], axis=1)[:, 0]}")
