"""Development run: the shot class along phi_c near the larger root phi_b of c(P) = 0, for the alpha_0 = 1.30 star, by scipy's
DOP853 on background.odes. Class + (undershoot): u turns up after having been negative, past r = 0.05; class - (overshoot):
u < -50; class 0: neither by r_class. An initial rise (c > 0: u > 0 from the start) does not count as a turn up."""
import sys, os, json, math
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, os.path.expanduser('~/Source/negative-mass-i355/phase2/nonradial'))
import background as B
EPS = -1
w, ac, k, rs = 0.4328271212979357, 1.3, 0.9022311945543617, None
rows = [json.loads(l) for l in open(os.path.expanduser('~/Source/negative-mass-raw/I6-mac/stars/follow.jsonl'))]
row = [r for r in rows if r.get('target') and abs(r['alpha_c'] - float(sys.argv[1])) < 1e-9][0]
w, ac, k, rs = row['w'], row['alpha_c'], row['k'], row['rs']
zc = 1 / ac ** 2
rcls = rs + 40 / k
c0 = 1 - w * w * zc
disc = B.LAM ** 2 - 4 * B.MU * c0
phib = math.sqrt((B.LAM + math.sqrt(disc)) / (2 * B.MU))

def shot(phic):
    P = phic ** 2; r0 = 1e-6
    c = 1 - B.LAM * P + B.MU * P ** 2 - w * w * zc
    rho_c = 0.5 * w * w * P * zc + B.V(P)
    y = [np.log(phic), r0 * c / 3, 4 * np.pi / 3 * EPS * rho_c * r0 ** 3, -np.log(zc)]
    r = r0
    seen_neg = y[1] < 0
    peak = None
    while True:
        rstart = r
        def ev_u(rr, yy):
            return yy[1] if rr > max(0.05, rstart + 1e-3) else (-1.0 if seen_neg else 1.0)
        ev_u.terminal = True; ev_u.direction = 1 if seen_neg else -1
        ev_dn = lambda rr, yy: yy[1] + 50
        ev_dn.terminal = True
        sol = solve_ivp(lambda rr, yy: B.odes(rr, yy, w, EPS).ravel(), (r, rcls), y, method='DOP853', rtol=1e-12, atol=1e-30, events=[ev_u, ev_dn])
        if sol.t_events[1].size: return -1, float(sol.t_events[1][0]), peak
        if sol.t_events[0].size:
            if seen_neg: return 1, float(sol.t_events[0][0]), peak
            seen_neg = True; r = float(sol.t_events[0][0]); y = sol.y_events[0][0]; peak = r
            continue
        return 0, float(sol.t[-1]), peak

xs = [float(x) for x in sys.argv[2].split(',')]
for x in xs:
    phic = phib + x
    print(json.dumps(dict(alpha0=ac, x=x, phic=phic, c_sign=(1 - B.LAM * phic ** 2 + B.MU * phic ** 4 - w * w * zc), res=shot(phic))), flush=True)
