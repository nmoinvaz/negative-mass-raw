"""Development run: where the overshoot window of each compact star lies, from scipy's DOP853 on background.odes
(no crate code). Prints phi_b (the larger root of c(P) = 0), phi* (the + to - transition, by bisection) and the window."""
import sys, json, os, math
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, os.path.expanduser('~/Source/negative-mass-i355/phase2/nonradial'))
import background as B
EPS = -1
RAW = os.path.expanduser('~/Source/negative-mass-raw/I6-mac')

def stars():
    for line in open(f'{RAW}/stars/follow.jsonl'):
        r = json.loads(line)
        if r.get('target'):
            yield r

def pb(w, zc):
    c0 = 1 - w * w * zc
    disc = B.LAM ** 2 - 4 * B.MU * c0
    return (B.LAM + math.sqrt(disc)) / (2 * B.MU), (B.LAM - math.sqrt(disc)) / (2 * B.MU)

def shot(phic, w, zc, rcls):
    P = phic ** 2; r0 = 1e-6
    c = 1 - B.LAM * P + B.MU * P ** 2 - w * w * zc
    rho_c = 0.5 * w * w * P * zc + B.V(P)
    y0 = [np.log(phic), r0 * c / 3, 4 * np.pi / 3 * EPS * rho_c * r0 ** 3, -np.log(zc)]
    ev_up = lambda r, y: y[1] if r > 0.05 else -1.0
    ev_up.terminal = True; ev_up.direction = 1
    ev_dn = lambda r, y: y[1] + 50
    ev_dn.terminal = True
    sol = solve_ivp(lambda r, y: B.odes(r, y, w, EPS).ravel(), (r0, rcls), y0, method='DOP853', rtol=1e-12, atol=1e-30, events=[ev_up, ev_dn])
    if sol.t_events[0].size: return 1
    if sol.t_events[1].size: return -1
    return 0

for r in stars():
    w, ac, rs, k = r['w'], r['alpha_c'], r['rs'], r['k']
    zc = 1 / ac ** 2
    Pb, Pa = pb(w, zc)
    phib = math.sqrt(Pb)
    rcls = rs + 40 / k
    ladder = []
    for j in range(0, 14):
        d = 1e-12 * 4 ** j
        ladder.append((d, shot(math.sqrt(Pb * (1 - d)), w, zc, rcls)))
    lo, hi = None, None
    for d, c in ladder:
        if c == -1: hi = d
        if c == 1 and hi is not None and lo is None: lo = d; break
    out = dict(alpha0=ac, w=w, zc=zc, phi_b=phib, phi_c_bvp=r['phic'], P_b=Pb, rclass=rcls, ladder=ladder)
    if lo is not None:
        a, b = math.sqrt(Pb * (1 - lo)), math.sqrt(Pb * (1 - hi))
        for _ in range(60):
            m = 0.5 * (a + b)
            if shot(m, w, zc, rcls) > 0: a = m
            else: b = m
        out['phi_star'] = 0.5 * (a + b)
        out['window_phi'] = phib - out['phi_star']
        out['window_rel_P'] = 1 - out['phi_star'] ** 2 / Pb
        out['bvp_minus_star'] = r['phic'] - out['phi_star']
    print(json.dumps(out), flush=True)
