import sys, time, numpy as np
sys.path.insert(0, '.')
from pilot2 import mesh, make_space
from pilot3 import solve
for Delta in (1.8, 1.0, 0.1):
    for K, p, q in [(8, 8, 8), (16, 9, 8), (32, 10, 8), (64, 11, 8), (32, 10, 16)]:
        t0 = time.time()
        sp = make_space(mesh(1 - Delta / 2, 1 + Delta / 2, K, p), q)
        out = solve(sp, tol=1e-7)
        print(f'Delta {Delta} K {K} p {p} q {q} intervals {sp["K"]} L {out["UB"]:.8f} gap {out["gap"]:.1e} it {out["it"]} rows {out["nrows"]} t {time.time()-t0:.1f}s', flush=True)
