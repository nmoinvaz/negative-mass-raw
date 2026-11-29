import sys, time
sys.path.insert(0, '.')
from core import *
h = j = 1.5
H = Prof([("step", h, 0, 1, 0)]); J = Prof([("step", j, 0, 1, 0)])
tg = np.array([0, 2, 4, 6, 8, 10.0])
for panels in (24, 48, 96):
    t0 = time.time()
    r = Lprime(H, J, tg, panels)
    print(panels, round(time.time()-t0, 2), r['Lp'], 'Lp(10)-4.5=%.3e' % (r['Lp'][-1]-4.5), 'Amin', r['Amin'], 'Lpp(10)', r['Lpp'][-1])
