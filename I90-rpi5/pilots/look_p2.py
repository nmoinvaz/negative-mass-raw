import sys, numpy as np
from p2 import solve, graded
Delta = 1.8; p = 6
for K in (32, 64):
    x = graded(1 - Delta / 2, 1 + Delta / 2, K, p)
    out = solve(x, tol=1e-6, maxit=40)
    z = out['z']; Kc = len(x) - 1
    g = np.concatenate([[0], z[:Kc - 1], [0]])
    j = np.argmin(g)
    print('K', K, 'L', out['UB'], 'argmin g at x', x[j], 'g', g[j])
    print(' x', np.round(x[:14], 5)); print(' g', np.round(g[:14], 4))
    print(' last x', np.round(x[-8:], 5)); print(' last g', np.round(g[-8:], 6))
