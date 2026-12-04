#!/usr/bin/env python3
"""O1b-O1d of this folder's README: P-X on the out-of-sample box B575 at alpha_0 = 1.012575, through #539's own real_box.

    source env.sh; cd $NR; $PY $RV/rv539.py [--mutate=x_off|z0_off]
z0_off adds 5e-5 to z0 (the README's z0_shift); x_off drops I~ (P-N in place of P-X). Prints the numbers and the O1 verdicts.
"""
import glob
import os
import pickle
import sys

import numpy as np

sys.path.insert(0, os.getcwd())
import compact_polar_moment539 as M                                   # noqa: E402
from compact_polar_moment539_winding import tag6, snap_path          # noqa: E402

RV = os.path.dirname(os.path.abspath(__file__))
AL = 1.012575
BOX = dict(x0=1e-6, x1=2e-3, y0=0.3213, y1=0.32255)
Z0 = complex(5.470688369e-5, 0.321930809859)                         # #538's polished root at 1.012575
NAME = "B575_a1.012575"
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)

M.X.tag = tag6                                                        # six-decimal star label (cross527's tag gives five)
M.X.CP.snap_path = snap_path
M.Z0_REAL = Z0
M.NEW_BOXES["B575"] = BOX                                             # own contour: no #527 cache to compare (R3a skipped)
M.box_geom = lambda spec: (NAME, AL, BOX["x0"], BOX["x1"], BOX["y0"], BOX["y1"])


def load_rec(name, x0, x1, y0, y1):
    fs = sorted(glob.glob(os.path.join(RV, "rec", name, "winding2raw539_cache_*.pkl")))
    assert len(fs) == 1, (name, fs)
    z, V = M.X.contour_values(pickle.load(open(fs[0], "rb")), x0, x1, y0, y1)
    return z, V[:, 0], V[:, 1], V[:, 2].real


M.load_rec = load_rec
gf = {AL: M.Gfac(AL)}
r = M.real_box("B575", MUT, gf, px=True, quad="comp")
print(f"O1 box {NAME}: nodes {r['n']}, winding {r['wind']:+.3f}, z0 inside {r['inside']}")
print(f"O1b R0 max |R_s(Gfac) - R_s(recorded)| / |R_s| = {r['R0']:.2e} (bar 1e-9): {'PASS' if r['R0'] <= 1e-9 else 'FAIL'}")
power = r["obs"] > 4 * r["floor"]
print(f"O1c obs {r['obs']:.3e}, floor {r['floor']:.3e}, obs / floor {r['obs'] / r['floor']:.1f} (bar > 4): {'PASS' if power else 'FAIL (floor-limited)'}")
print(f"    P-B ratio {r['ratioB']:.1f}; P-N ratio {r['ratioN']:.3f}, angle {r['angleN']:.1f} deg, error {r['errN']:.3e}")
print(f"    P-X ratio {r['ratioX']:.4f}, angle {r['angleX']:.2f} deg, corrected error {r['errX']:.3e}, bar_M {r['barM']:.3e}; "
      f"Itil 12 vs 16 points {r['X0b']:.1e}; X5 plain {r['X5_plain']:.1e}, corr {r['X5_corr']:.1e}")
d = 0.5 <= r["ratioX"] <= 2.0 and r["errX"] <= r["barM"]
print(f"O1d {'PASS' if d else 'FAIL'}" + (f" (mutation {MUT})" if MUT else "") + ("" if power else " (floor-limited: not counted)"))
sys.exit(0 if (d and power and r["R0"] <= 1e-9) else 1)
