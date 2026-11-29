import sys, time, json
sys.path.insert(0, '.')
from core import *
from dev2 import build
from scipy.optimize import least_squares

eps = 0.05; d = 1.5; D = 6.0; w = 1.0; C0 = 5.25; CW = 4.0
def data(x, N):
    H, J = build(eps)
    H.terms = H.terms + [("bump", eps**3*x[k], C0, CW, k) for k in range(N)]
    return H, J

def cwin(lo, hi): # times for c in [lo,hi]
    return lambda n: ((np.linspace(lo, hi, n) + 2)/R2)
tfit = cwin(6.75, 8.75)(21)
tver = cwin(6.75, 8.75)(103)
tver = tver[1:-1:1]

def resid(x, N, tg, pan):
    H, J = data(x, N)
    r = Lprime(H, J, tg, pan)
    return r['Lp']/eps**4, r

log = open('dev5.log', 'a')
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); log.write(s+'\n'); log.flush()

P('config eps', eps, 'd', d, 'D', D, 'w', w, 'fit grid', len(tfit), 'verify grid', len(tver))
x = np.zeros(0)
for N in (1, 2, 3, 4, 6, 8, 10):
    t0 = time.time()
    x0 = np.concatenate([x, np.zeros(N-len(x))]) if N else np.zeros(0)
    if N:
        sol = least_squares(lambda y: resid(y, N, tfit, 48)[0], x0, method='lm', diff_step=1e-4, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=40*(N+1))
        x = sol.x
    r48, _ = resid(x, N, tver, 48)
    r96, rr = resid(x, N, tver, 96)
    live = rr['live']
    P('N', N, 'x', np.array2string(x, precision=4), 'fit time', round(time.time()-t0), 's',
      'max|L\'|/eps^4 verify 48p', np.abs(r48).max(), '96p', np.abs(r96).max(), 'abs', np.abs(r96).max()*eps**4,
      'spread', np.abs(r48-r96).max()*eps**4, 'live min/eps^2', live.min()/eps**2, 'Amin', rr['Amin'])
