import sys, numpy as np
from p2 import solve
def geo(R1, R2, N, p):
    x = list(R1 * (R2 / R1) ** (np.arange(N + 1) / N))
    h1 = x[1] - x[0]; h2 = x[-1] - x[-2]
    for j in range(1, p + 1):
        x += [R1 + h1 / 2**j, R2 - h2 / 2**j]
    return np.array(sorted(set(x)))
if __name__ == '__main__':
    Delta = float(sys.argv[1]); p = int(sys.argv[2])
    for N in [int(s) for s in sys.argv[3:]]:
        x = geo(1 - Delta / 2, 1 + Delta / 2, N, p)
        out = solve(x, tol=1e-6, maxit=40)
        print(f'Delta {Delta} N {N} p {p} cells {len(x)-1} L {out["UB"]:.8f} gap {out["gap"]:.1e} it {out["it"]} t {out["t"]:.1f}s', flush=True)
