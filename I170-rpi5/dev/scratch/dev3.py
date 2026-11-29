import sys, time
sys.path.insert(0, '.')
from core import *
from dev2 import build
tg = np.linspace(4.0, 9.0, 51)
c = tg*R2 - 2
live = (c > 6.0) & (c < 9.5)
print('t live range', tg[live][0], tg[live][-1], 'count', live.sum())
for eps in (0.05, 0.1, 0.2):
    H, J = build(eps)
    out = {}
    for pan in (96, 192):
        t0 = time.time(); out[pan] = Lprime(H, J, tg, pan); el = time.time()-t0
    r = out[192]
    print('eps', eps, 'time/run', round(el,1), 'Amin', r['Amin'], 'spread96-192 Lp', np.abs(out[96]['Lp']-r['Lp']).max())
    print('  max|Lp| gap+live', np.abs(r['Lp']).max(), ' live-measure min/max', r['live'][live].min(), r['live'][live].max(), ' ratio res/eps^4', np.abs(r['Lp']).max()/eps**4)
