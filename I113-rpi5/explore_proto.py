import sys, time, json, numpy as np
sys.path.insert(0, '.')
import fd_check as F
from scipy.optimize import brentq
from phantom_fd import star_of
SNAP = '/home/nathan/Source/negative-mass-raw/I10-rpi5/snap'
CRATE = {2.0: 1.28430640508399647929969563322e-2, 3.0: 1.86850874779842754263187486000e-2}

def r_half(P):
    phic = P.st.bg(P.r0)[2]
    rr = np.linspace(P.r0, P.R, 8001)
    ph = P.st.bg(rr)[2]
    i = int(np.argmax(ph < 0.5 * phic))
    return brentq(lambda x: P.st.bg(x)[2] - 0.5 * phic, rr[i - 1], rr[i], xtol=1e-13)

def wall_grid(rw, width, amp):
    def grid(P, n):
        r0, R = P.r0, P.R
        C = lambda x: (x - r0) + amp * width * (np.tanh((x - rw) / width) - np.tanh((r0 - rw) / width))
        tot = C(R)
        t = np.linspace(0, 1, n) * tot
        x = r0 + t / (1 + 2*amp)     # lower bound? C' = 1 + amp sech^2 <= 1+amp, >= 1  -> x in [r0 + t/(1+amp), r0 + t]
        lo = r0 + t / (1 + amp); hi = np.minimum(r0 + t, R)
        x = 0.5 * (lo + hi)
        for _ in range(80):                # safeguarded Newton on the monotone C
            f = C(x) - t; M = 1 + amp / np.cosh((x - rw) / width) ** 2
            lo = np.where(f < 0, x, lo); hi = np.where(f > 0, x, hi)
            xn = x - f / M
            bad = (xn <= lo) | (xn >= hi)
            xn = np.where(bad, 0.5 * (lo + hi), xn)
            if np.max(np.abs(xn - x)) < 1e-15 * R: x = xn; break
            x = xn
        x[0] = r0; x[-1] = R
        return x
    return grid

if __name__ == "__main__":
    alpha = float(sys.argv[1]); n = int(sys.argv[2])
    P = star_of(SNAP, alpha, -1)
    rh = r_half(P)
    print("r_half", rh)
    for spec in sys.argv[3:]:
        amp, width = (float(x) for x in spec.split(","))
        g = wall_grid(rh, width, amp)
        r = g(P, n); h = np.diff(r); i = np.searchsorted(r, rh)
        t = time.time(); v = F.fd_eigs(P, n, grid=g); v = v[np.abs(v) > 1e-8]
        print(f"alpha={alpha} n={n} amp={amp} width={width}: h_wall={h[min(i,n-2)]:.4f} h_min={h.min():.4f} h_max={h.max():.3f} lowest={v[0]:.9e} rel_crate={(v[0]-CRATE[alpha])/CRATE[alpha]:+.3e} ({time.time()-t:.0f}s)", flush=True)

def wall_width(P):
    phic = P.st.bg(P.r0)[2]
    rr = np.linspace(P.r0, P.R, 8001); ph = P.st.bg(rr)[2]
    def at(f):
        i = int(np.argmax(ph < f * phic))
        return brentq(lambda x: P.st.bg(x)[2] - f * phic, rr[i - 1], rr[i], xtol=1e-13)
    return at(0.1) - at(0.9)
