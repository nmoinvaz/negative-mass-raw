"""Development run: u and phi at sample radii along shots from phi_b + x, alpha_0 = 1.30, by DOP853 on background.odes."""
import sys, os, json, math
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, os.path.expanduser('~/Source/negative-mass-i355/phase2/nonradial'))
import background as B
EPS = -1
rows = [json.loads(l) for l in open(os.path.expanduser('~/Source/negative-mass-raw/I6-mac/stars/follow.jsonl'))]
row = [r for r in rows if r.get('target') and abs(r['alpha_c'] - float(sys.argv[1])) < 1e-9][0]
w, ac, k, rs = row['w'], row['alpha_c'], row['k'], row['rs']
zc = 1 / ac ** 2
rcls = rs + 40 / k
c0 = 1 - w * w * zc
phib = math.sqrt((B.LAM + math.sqrt(B.LAM ** 2 - 4 * B.MU * c0)) / (2 * B.MU))
samples = [1, 5, 10, 20, 30, 40, 50, 60, 70, 80]
for x in [float(v) for v in sys.argv[2].split(',')]:
    phic = phib + x; P = phic ** 2; r0 = 1e-6
    c = 1 - B.LAM * P + B.MU * P ** 2 - w * w * zc
    rho_c = 0.5 * w * w * P * zc + B.V(P)
    y0 = [np.log(phic), r0 * c / 3, 4 * np.pi / 3 * EPS * rho_c * r0 ** 3, -np.log(zc)]
    ev = lambda rr, yy: yy[1] + 50
    ev.terminal = True
    sol = solve_ivp(lambda rr, yy: B.odes(rr, yy, w, EPS).ravel(), (r0, rcls), y0, method='DOP853', rtol=1e-12, atol=1e-30, dense_output=True, events=[ev])
    out = []
    for s in samples:
        if s <= sol.t[-1]:
            yy = sol.sol(s); out.append((s, float(np.exp(yy[0])), float(yy[1])))
    print(json.dumps(dict(x=x, end=float(sol.t[-1]), hit_m50=bool(sol.t_events[0].size), samples=[(s, round(p, 9), round(u, 5)) for s, p, u in out])), flush=True)
