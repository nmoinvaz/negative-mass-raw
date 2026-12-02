import sys, os, time, itertools
sys.path.insert(0, '/home/nathan/Source/negative-mass-i501/phase2/nonradial')
import numpy as np
import indep_polar501 as I
bg = I.bgm.OwnBG.load(os.environ['I501_MINIBS'])
s0 = -5.357e-5 + 0.1195205j
def run(N, L, rfar, drop, mut=None):
    P = I.Problem(bg, 2, N, L, rfar, mut, drop)
    t = time.time()
    try:
        s, z, h = P.solve(s0, verbose=False, maxit=12)
    except Exception as e:
        print(f"N={N} L={L} drop={drop} FAIL {e}", flush=True); return
    print(f"N={N:4d} L={L:5.1f} rfar={rfar:6.0f} drop={drop} mut={mut}: s = {s.real:.9e} {s.imag:+.9f}i its={len(h)} cres={P.constraint_residual(s, z):.1e} [{time.time()-t:.0f}s]", flush=True)
for d in itertools.product((3, 4), (5, 6), (0, 1, 2)):
    for N in (161, 221, 281):
        run(N, 40.0, 2000.0, d)
