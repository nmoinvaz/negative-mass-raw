import sys, os, time
sys.path.insert(0, '/home/nathan/Source/negative-mass-i501/phase2/nonradial')
import numpy as np
import indep_polar501 as I
bg = I.bgm.OwnBG.load(os.environ['I501_MINIBS'])
s0 = -5.47e-5 + 0.1195193j
def run(N, L, rfar, drop=(4, 6, 2), mut=None):
    P = I.Problem(bg, 2, N, L, rfar, mut, drop)
    t = time.time()
    s, z, h = P.solve(s0, verbose=False)
    print(f"N={N:4d} L={L:5.1f} rfar={rfar:7.0f} drop={drop} mut={mut}: s = {s.real:.9e} {s.imag:+.9f}i  its={len(h)} cres={P.constraint_residual(s, z):.1e} [{time.time()-t:.0f}s]", flush=True)
for N in (81, 121, 161, 221, 281):
    run(N, 40.0, 2000.0)
for L in (30.0, 50.0, 56.0):
    run(161, L, 2000.0)
for rf in (500.0, 1000.0, 4000.0):
    run(161, 40.0, rf)
for d in ((3, 5, 1), (4, 6, 0), (3, 6, 2), (4, 5, 2)):
    run(161, 40.0, 2000.0, d)
