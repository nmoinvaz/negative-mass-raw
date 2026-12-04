#!/usr/bin/env python3
"""K1, K2 of this folder's README.
    python k12.py K1 [--mutate=w]     #6's background.odes integrated node to node over the stored bg541_R120
    python k12.py K2 [--mutate=M]     M of bg541_R120 against #6's mini star and #532's R130
"""
import json, os, sys
import numpy as np
from scipy.integrate import solve_ivp
NR = os.path.expanduser("~/Source/negative-mass-rv541/phase2/nonradial")
sys.path.insert(0, NR)
RAW = os.path.expanduser("~/Source/negative-mass-raw")
MUT = next((a.split("=", 1)[1] for a in sys.argv[2:] if a.startswith("--mutate=")), None)
d = np.load(os.path.join(RAW, "I541-rpi5", "data", "bg541_R120.npz"), allow_pickle=True)
x, y = d["x"], d["y"]
par = json.loads(str(d["par"]))


def k1():
    import mini_bs                     # noqa: F401  (sets boson_star.LAM = MU = 0, the mini star)
    import background as B
    w = par["w"] * (1 + 1e-8 if MUT == "w" else 1)
    worst, at = 0.0, None
    for r0 in np.linspace(x[0], 89.4, 180):
        ia = int(np.argmin(np.abs(x - r0)))
        ib = int(np.argmin(np.abs(x - (x[ia] + 0.5))))
        sol = solve_ivp(lambda r, yy: np.asarray(B.odes(np.atleast_1d(r), yy.reshape(4, 1), w, +1)).ravel(), (x[ia], x[ib]), y[:, ia], method="DOP853", rtol=1e-13, atol=1e-16)
        e = float(np.max(np.abs(sol.y[:, -1] - y[:, ib]) / np.maximum(1.0, np.abs(y[:, ib]))))
        if e > worst:
            worst, at = e, (x[ia], x[ib])
    ok = worst <= 1e-11
    print(f"K1 180 segments of about 0.5 on [{x[0]:g}, 90]: max scaled |y_IVP - y_stored| = {worst:.3e} on [{at[0]:.4f}, {at[1]:.4f}] (bar 1e-11)")
    print(f"K1 {'PASS' if ok else 'FAIL'}" + (f" (mutation {MUT})" if MUT else ""))
    return ok


def k2():
    M = par["Mext"] + (1e-9 if MUT == "M" else 0.0)
    M6, M130 = 0.6330008426818, 0.6330008426773865
    ok = abs(M - M6) <= 1e-10
    print(f"K2 M(bg541_R120) = {par['Mext']:.16f}; minus #6's mini star {M - M6:+.3e} (bar 1e-10); minus #532's R130 {par['Mext'] - M130:+.3e}")
    print(f"K2 {'PASS' if ok else 'FAIL'}" + (f" (mutation {MUT})" if MUT else ""))
    return ok


sys.exit(0 if {"K1": k1, "K2": k2}[sys.argv[1]]() else 1)
