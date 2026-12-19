import sys
from p2 import solve, graded
Delta = float(sys.argv[1]); p = int(sys.argv[2])
for K in (8, 16, 32, 64, 128):
    x = graded(1 - Delta / 2, 1 + Delta / 2, K, p)
    out = solve(x, tol=1e-6, maxit=40)
    print(f'Delta {Delta} K {K} p {p} cells {len(x)-1} L {out["UB"]:.8f} LB {out["LB"]:.8f} gap {out["gap"]:.1e} it {out["it"]} rows {out["rows"]} t {out["t"]:.1f}s', flush=True)
