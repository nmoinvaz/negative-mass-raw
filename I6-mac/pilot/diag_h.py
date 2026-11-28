# copy of verify_polar.check with the FD step h as a parameter (scratch diagnostic, not a check)
import sys, numpy as np
sys.path.insert(0, '/Users/nathan/Source/negative-mass-i6/phase2/nonradial')
sys.path.insert(0, '/Users/nathan/Source/negative-mass-raw/I6-mac/pilot'); import compact_polar_v1 as CP
import verify_polar as V
from verify_polar import funcs, keys, J_and_h, B
def check_h(star, l, svals, radii, rng, h):
    LLv = l*(l+1); out = []
    for rv in radii:
        def Jh(rr, sv):
            al, a, phi, u = star.bg(np.array([rr]))
            return J_and_h(rr, al[0], a[0], phi[0], u[0], star.w, star.eps, sv, LLv, B.LAM, B.MU)
        al, a, phi, u = star.bg(np.array([rv]))
        for sv in svals:
            J0, h0 = Jh(rv, sv); Jp, hp = Jh(rv+h, sv); Jm, hm = Jh(rv-h, sv)
            dJ = (Jp-Jm)/(2*h); dh = (hp-hm)/(2*h); ddh = (hp-2*h0+hm)/h**2
            y = rng.standard_normal(6); y1 = J0@y; y2 = dJ@y + J0@y1
            H0 = (h0@y, dh@y + h0@y1, ddh@y + 2*dh@y1 + h0@y2)
            vals = dict(H0=H0, H1=(sv*y[0], sv*y1[0], sv*y2[0]), K=(y[1], y1[1], y2[1]), F=(y[2], y1[2], y2[2]), G=(sv*y[4], sv*y1[4], sv*y2[4]))
            args = [rv, np.log(al[0]**2), np.log(a[0]**2), phi[0], u[0]*phi[0], sv, star.w, star.eps, LLv, B.LAM, B.MU] + [vals[n][k] for n in ('H0','H1','K','F','G') for k in range(3)]
            row = []
            for k in keys:
                f, ft, nt = funcs[k]; res = f(*args); tm = np.max(np.abs(np.array(ft(*args), dtype=float))); row.append(abs(res)/tm)
            out.append((rv, sv, row))
    return out
st, ac = CP.load_star(sys.argv[1], 1.30); row = CP.star_row(st, ac)
iv = CP.IVPStar(st, row['rs'] + 3.0)
for h in (1e-3, 3e-4, 1e-4, 3e-5, 1e-5, 3e-6):
    rng = np.random.default_rng(0)
    res = check_h(iv, 2, [0.05, 0.7, 5.0], [28.18, 32.18, 36.18], rng, h)
    print(f"h={h:.0e}:", ' '.join(f"r={x[0]:.0f},s={x[1]}:tt={x[2][0]:.1e}" for x in res))
