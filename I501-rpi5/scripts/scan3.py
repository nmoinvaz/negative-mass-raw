import sys, os, time
sys.path.insert(0, '/home/nathan/Source/negative-mass-i501/phase2/nonradial')
import numpy as np
import indep_polar501 as I
bg = I.bgm.OwnBG.load(os.environ['I501_MINIBS'])
s0 = -5.357e-5 + 0.1195205j
x = bg.x
phi = np.exp(bg.y[0])
for pc in (1e-6, 1e-8, 1e-9, 1e-10, 1e-12):
    print(f"phi = {pc:.0e} at r = {x[np.argmax(phi < pc)]:.2f}")
for L, Ns in ((20.0, (141, 181)), (25.0, (181, 221)), (30.0, (221, 281)), (40.0, (281, 341)), (50.0, (351, 441)), (56.0, (391, 491))):
    for N in Ns:
        P = I.Problem(bg, 2, N, L, 2000.0, None, (3, 5, 1))
        t = time.time()
        s, z, h = P.solve(s0, verbose=False)
        print(f"L={L:5.1f} N={N:4d}: s = {s.real:.9e} {s.imag:+.9f}i  cres={P.constraint_residual(s, z):.1e} [{time.time()-t:.0f}s]", flush=True)
