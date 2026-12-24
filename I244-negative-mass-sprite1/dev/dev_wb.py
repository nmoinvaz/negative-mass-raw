import sys, math, numpy as np
sys.path.insert(0, '/home/sprite/w244/notes/black_universe')
import polar, stability as st
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def mism(fam, W, rb, mode, p):
    c = fam.c
    if mode == 'neu': Yp = 0.0
    elif mode == 'rob2': Yp = -(W**2 - 4*c*c - 4*c)/(12*c*c*rb**3)
    if mode == 'dir': s = np.array([0.0, 1.0])
    else: s = np.array([1.0, Yp])
    s = s/np.hypot(*s)
    f = polar.rhs_rho(fam, W)
    d, rtol = p['delta'], p['rtol']
    r = rb
    while r < -d - 1e-12:
        r2 = min(-d, r + max(2.0, abs(r)*0.5))
        sol = solve_ivp(f, [r, r2], s, method='DOP853', rtol=rtol, atol=[1e-30,1e-30])
        s = sol.y[:, -1]; s /= np.hypot(*s); r = r2
    sol = solve_ivp(lambda th, y: st.rhs_arc(fam, W, d)(th, y), [np.pi, 0.0], [s[0]+0j, s[1]+0j], method='DOP853', rtol=rtol, atol=1e-30)
    Yc, Yrc = sol.y[:, -1]
    s0 = np.array([d, Yc.real, (Yrc*fam.A(d)).real]); s0[1:] /= np.hypot(s0[1], s0[2])
    stop = st.make_ev(lambda x, ss: ss[0] - 1.0, 1, True)
    s1, _, _ = st.run_chunks(st.rhs_x(fam, W), s0, +1, W, rtol, [1e-12,1e-30,1e-30], stop, None)
    Yl, Ylx = s1[1], s1[2]
    fam.res = dict(rtol=p['rtol'], rmax0=p['rmax0'], rmaxW=p['rmaxW'], delta=p['delta'])
    _, Yr, Yrx, _ = st.right_solution(fam, W, 1.0)
    return Yl*Yrx - Ylx*Yr

def Wb(c, rb, mode, W0, p=polar.RES['R2']):
    fam = st.Fam(c, 'R2')
    g = lambda W: mism(fam, W, rb, mode, p)
    return brentq(g, W0*0.7, W0*1.3, xtol=1e-12, rtol=1e-12)

if __name__ == '__main__':
    c = float(sys.argv[1]); W0 = float(sys.argv[2])
    for rb in [float(x) for x in sys.argv[3:]]:
        out = []
        for m in ('neu', 'rob2', 'dir'):
            try: out.append(f'{Wb(c, rb, m, W0):.9f}')
            except Exception as e: out.append('ERR')
        print(c, rb, out, flush=True)
