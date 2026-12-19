import sys, time, numpy as np
sys.path.insert(0, '.')
from pilot2 import mesh, make_space
from pilot3 import solve, build
Delta = float(sys.argv[1]); K = int(sys.argv[2]); p = int(sys.argv[3]); q = int(sys.argv[4])
sp = make_space(mesh(1 - Delta / 2, 1 + Delta / 2, K, p), q)
out = solve(sp, tol=1e-7)
d = out['d']; free = sp['free']
c = np.zeros(sp['nb']); c[free] = d
from scipy.interpolate import BSpline
S = BSpline(sp['t'], c, 2)
R1, R2 = sp['tau'][0], sp['tau'][-1]
print('L', out['UB'], 'gap', out['gap'])
xs = np.linspace(R1, R2, 41)
a = 8 * S(xs) + 2 * xs * S.derivative(1)(xs); b = 4 * S(xs) + 6 * xs * S.derivative(1)(xs) + xs**2 * S.derivative(2)(xs)
print('   x      (x-R1)/D    g=n\'       g\'=n\"      g\"=n\'\'\'      a        b')
for x, gv, g1, g2, av, bv in zip(xs, S(xs), S.derivative(1)(xs), S.derivative(2)(xs), a, b):
    print(f'{x:8.4f} {(x-R1)/(R2-R1):8.4f} {gv:11.5f} {g1:11.4f} {g2:11.3f} {av:11.4f} {bv:11.4f}')
