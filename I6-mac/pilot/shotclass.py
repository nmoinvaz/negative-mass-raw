import sys, numpy as np
sys.path.insert(0, '/Users/nathan/Source/negative-mass-i6/phase2/nonradial')
import background as B
from scipy.integrate import solve_ivp
w = 0.4328271213017236; eps = -1
zc = 0.5917159763313609
def shot(phic, rcls=84.29):
    P = phic**2; r0 = 1e-6
    dV = 1 - B.LAM*P + B.MU*P**2
    c = dV - w*w*zc
    rho_c = 0.5*w*w*P*zc + B.V(P)
    y0 = [np.log(phic), r0*c/3, 4*np.pi/3*eps*rho_c*r0**3, -np.log(zc)]
    ev_up = lambda r, y: y[1] if r > 0.05 else -1.0
    ev_up.terminal = True; ev_up.direction = 1
    ev_dn = lambda r, y: y[1] + 50
    ev_dn.terminal = True
    sol = solve_ivp(lambda r, y: B.odes(r, y, w, eps).ravel(), (r0, rcls), y0, method='DOP853', rtol=1e-12, atol=1e-30, events=[ev_up, ev_dn])
    if sol.t_events[0].size: return +1, sol.t_events[0][0]
    if sol.t_events[1].size: return -1, sol.t_events[1][0]
    return 0, sol.t[-1]
for phic in np.linspace(0.0180, 0.0190, 21):
    print(f'{phic:.5f} {shot(phic)}')
