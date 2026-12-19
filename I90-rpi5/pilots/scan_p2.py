import sys
from p2 import solve, graded
Delta = float(sys.argv[1])
for K, p in [(32, 0), (32, 3), (32, 6), (32, 9), (32, 12), (32, 16), (16, 12), (64, 12), (24, 12)]:
    x = graded(1 - Delta / 2, 1 + Delta / 2, K, p)
    out = solve(x, tol=1e-6, maxit=40)
    print(f'Delta {Delta} K {K} p {p} cells {len(x)-1} L {out["UB"]:.8f} gap {out["gap"]:.1e} t {out["t"]:.1f}s', flush=True)
