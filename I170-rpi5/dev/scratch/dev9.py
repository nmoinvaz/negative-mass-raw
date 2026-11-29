import sys, time
sys.path.insert(0, '.')
from core import *
from dev2 import build
eps = 0.05
H, J = build(eps)
cf = np.linspace(6.75, 8.75, 41); cv = np.linspace(6.75, 8.75, 103)[1:-1]
t0 = time.time()
rf = Lprime(H, J, (cf+2)/R2, 48)['Lp']
rv = Lprime(H, J, (cv+2)/R2, 48)['Lp']
np.savez('r0.npz', cf=cf, cv=cv, rf=rf, rv=rv)
print('saved', time.time()-t0, np.abs(rf).max(), np.abs(rv).max())
