#!/usr/bin/env python3
"""#520: is the ray D smooth along the right edge of the CB box at alpha_0 = 1.0131 (Re s = 6.924317e-4)?
The cache of the running box shows |D| ~ 2.4e-2 with random phase for Im s in 0.3207 to 0.3209 and beyond.  This probe evaluates the same
quantity winding2 caches (D times the exponential of minus i times the trivial phase) at a few points and variants.  Added after reading that cache.
Run from the raw folder with env520.sh sourced:  $PY scripts/noise_probe.py > runs/noise_probe.txt"""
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
ks = lambda s: (np.sqrt(1 + (s - 1j * w) ** 2), np.sqrt(1 + (s + 1j * w) ** 2))


def val(P, im):
    s = complex(RE, im)
    t0 = time.time()
    kp, km = ks(s)
    d = P.D(s) * np.exp(-1j * ((kp + km) * (P.Rs_fixed - P.rm) + (kp + km + s) * P.rm).imag)
    sc = P.last["scalar"]
    return d, time.time() - t0, sc, km


def row(tag, P, im):
    d, sec, sc, km = val(P, im)
    print(f"{tag:14s} Im {im:.7f}  D {d.real:+.9e} {d.imag:+.9e}i  |D| {abs(d):.4e} arg {np.angle(d):+.4f}  Re k- {km.real:.4f}  Ts {sc['T']:.1f} rate {sc['rate']:.4f}"
          f"  ({sec:.0f} s)", flush=True)
    return d


def main():
    mk = lambda **kw: RayBoxProblem(st, L, rtol=kw.pop("rtol", 1e-10), phi_cut=CP.PHICUT, **kw)
    base = mk(theta=0.6, nsc=40.0)
    print(f"{SPEC} w {w:.9f} 1 - w {1 - w:.7f}; the smooth control, then the noisy window of the cache, in steps of 1e-7 and 1e-6")
    for im in (0.3100, 0.3200, 0.3205, 0.32080, 0.32080 + 1e-7, 0.32080 + 2e-7, 0.32085, 0.32085 + 1e-6, 0.3215):
        row("base", base, im)
    print("variants at Im 0.3208 and 0.32085")
    for tag, kw in (("rtol 1e-12", dict(rtol=1e-12, theta=0.6, nsc=40.0)), ("theta 0.3", dict(theta=0.3, nsc=40.0)),
                    ("nsc 60", dict(theta=0.6, nsc=60.0)), ("zscale 2", dict(theta=0.6, nsc=40.0, zscale=2.0))):
        P = mk(**kw)
        for im in (0.32080, 0.32085):
            row(tag, P, im)


if __name__ == "__main__":
    main()
