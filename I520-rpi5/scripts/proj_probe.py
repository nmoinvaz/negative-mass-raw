#!/usr/bin/env python3
"""#520: does projecting the Zerilli rows (0:2) of the scalar plane to zero after every QR remove the noise of the ray D near the branch point?
Hypothesis (README part 4): the vacuum J is block diagonal, so the scalar plane has exactly zero Zerilli rows; the Householder QR leaks ~1e-16 into them,
and that leak grows inward along the ray faster than the scalar column once the scalar rate is below about 0.09.
Test, written before it ran: at alpha_0 = 1.0131, Re s = 6.924317e-4, Im s in {0.3100, 0.3200, 0.3205, 0.3208, 0.3208001, 0.32085, 0.3215} the projected D is
smooth: |D| within 5 percent of the |D| = 7.4e-3 of the theta = 0.3 values and the same at the rtol 1e-12 and nsc 60 variants (agreement of the three to 1e-6 relative);
the unprojected class (the frozen RayBoxProblem, mutation `--mutate=noproj`) disagrees with it by more than 1e-3 relative at 0.3208.  Control: Im 0.3100 and 0.3200
are unchanged by the projection to 1e-8 relative (the projection removes only what the exact block structure forbids).
Run from the raw folder with env520.sh sourced:  $PY scripts/proj_probe.py [--mutate=noproj] > runs/proj_probe[_noproj].txt"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.environ["NR"])
import compact_polar as CP                                              # noqa: E402
from compact_polar_branch520_ray import RayBoxProblem                   # noqa: E402

SPEC, L, RE = "a1.0131", 2, 6.924317e-4
st = CP.make_star(SPEC, 1e-10)[0]
w = float(st.w)
MUT = "noproj" if "--mutate=noproj" in sys.argv else None


class ProjProblem(RayBoxProblem):
    """RayBoxProblem whose scalar-plane integration zeroes rows 0:2 after every QR (the rows the block structure of J_vac forbids)"""

    def scalar_plane(self, s):
        self._proj = MUT is None
        try:
            return super().scalar_plane(s)
        finally:
            self._proj = False

    def _path(self, Y, ra, rb, s, jf, nchunks):
        if not getattr(self, "_proj", False):
            return super()._path(Y, ra, rb, s, jf, nchunks)
        from scipy.integrate import solve_ivp
        k = Y.shape[1]
        grid = ra + (rb - ra) * np.linspace(0.0, 1.0, nchunks + 1)
        Q, ph = self._qr(Y)
        Q[:2, :] = 0.0
        for i in range(nchunks):
            a0, d = grid[i], grid[i + 1] - grid[i]
            sol = solve_ivp(lambda tau, yv: d * (jf(a0 + d * tau, s) @ yv.reshape(6, k)).ravel(), (0.0, 1.0), Q.ravel(),
                            method="DOP853", rtol=self.rtol, atol=1e-14)
            Yn = sol.y[:, -1].reshape(6, k)
            Yn[:2, :] = 0.0
            Q, p = self._qr(Yn)
            Q[:2, :] = 0.0
            ph *= p
        return Q, ph


def val(P, im):
    s = complex(RE, im)
    kp, km = np.sqrt(1 + (s - 1j * w) ** 2), np.sqrt(1 + (s + 1j * w) ** 2)
    t0 = time.time()
    d = P.D(s) * np.exp(-1j * ((kp + km) * (P.Rs_fixed - P.rm) + (kp + km + s) * P.rm).imag)
    return d, time.time() - t0, P.last["scalar"]


def main():
    mk = lambda cls, **kw: cls(st, L, rtol=kw.pop("rtol", 1e-10), phi_cut=CP.PHICUT, **kw)
    print(f"{SPEC} w {w:.9f} 1 - w {1 - w:.7f}; mutation {MUT}; Re s {RE}")
    pts = (0.3100, 0.3200, 0.3205, 0.32080, 0.3208001, 0.32085, 0.3215)
    res = {}
    for tag, cls, kw in (("proj", ProjProblem, dict(theta=0.6, nsc=40.0)), ("unproj", RayBoxProblem, dict(theta=0.6, nsc=40.0)),
                         ("proj rtol 1e-12", ProjProblem, dict(rtol=1e-12, theta=0.6, nsc=40.0)),
                         ("proj nsc 60", ProjProblem, dict(theta=0.6, nsc=60.0)), ("proj theta 0.3", ProjProblem, dict(theta=0.3, nsc=40.0))):
        P = mk(cls, **kw)
        for im in pts:
            d, sec, sc = val(P, im)
            res[(tag, im)] = d
            print(f"{tag:16s} Im {im:.7f}  D {d.real:+.9e} {d.imag:+.9e}i  |D| {abs(d):.4e} arg {np.angle(d):+.4f}  Ts {sc['T']:.1f} rate {sc['rate']:.4f}  ({sec:.0f} s)", flush=True)
    print("relative differences |a - b| / |b| against 'proj' (same theta, nsc, rtol)")
    for im in pts:
        b = res[("proj", im)]
        print(f"Im {im:.7f}  " + "  ".join(f"{t}: {abs(res[(t, im)] - b) / abs(b):.2e}" for t in ("unproj", "proj rtol 1e-12", "proj nsc 60", "proj theta 0.3")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
