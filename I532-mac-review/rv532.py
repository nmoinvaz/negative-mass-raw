#!/usr/bin/env python3
"""Coordinator's recheck of #532, checks K1 and K2 of this folder's README (criteria declared before this ran).

    python rv532.py K1 [--mutate=r59]      stored R = 60 mini star beyond its domain, through OwnBG.arrays
    python rv532.py K2 [--mutate=M]        #6's mini star (mini_bs + background.solve_star) against #532's R130 mass
Run from phase2/nonradial of a checkout that holds #501's and #6's modules (imports by cwd); RAW is ../negative-mass-raw.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.getcwd())
RAW = os.path.expanduser(os.environ.get("RAW", "~/Source/negative-mass-raw"))
W = 0.853087
K = float(np.sqrt(1.0 - W * W))
MUT = next((a.split("=", 1)[1] for a in sys.argv[2:] if a.startswith("--mutate=")), None)


def k1():
    import indep_polar501_bg as bgm
    bg = bgm.OwnBG.load(os.path.join(RAW, "I501-rpi5", "data", "minibs_own_star.npz"))
    rb = 59.0 if MUT == "r59" else 70.0
    r = np.array([55.0, rb])
    A, B, u, F2 = bg.arrays(r)
    u = np.real(np.asarray(u, dtype=complex))
    din, dout = abs(u[0] + K), abs(u[1] + K)
    ok = dout > 1.0 and din < 0.05
    print(f"K1 k = {K:.10f}; stored R = 60 star: u(55) = {u[0]:+.6f} (|u + k| {din:.3e}, bar < 0.05), "
          f"u({rb:g}) = {u[1]:+.6f} (|u + k| {dout:.3e}, bar > 1)")
    print(f"K1 {'PASS' if ok else 'FAIL'}" + (f" (mutation {MUT})" if MUT else ""))
    return ok


def k2():
    import background as B
    import mini_bs as mb
    st = mb.star_from_shoot(0.08)
    for _ in range(3):
        st = B.solve_star(W, +1, guess=st, R=st.R)
    d = np.load(os.path.join(RAW, "I532-rpi5", "data", "minibs_R130.npz"), allow_pickle=True)
    keys = list(d.keys())
    import json
    M130 = float(d["M"]) if "M" in keys else float(json.loads(str(d["par"]))["Mext"]) if "par" in keys else None
    if M130 is None:
        print(f"K2: no M in the R130 file (keys {keys})")
        return False
    Mref = M130 + (1e-6 if MUT == "M" else 0.0)
    dM = st.M - Mref
    ok = abs(dM) <= 1e-7
    print(f"K2 #6's mini star: R {st.R:g}, mesh {st.nmesh}, max rms residual {st.max_res:.1e}, M {st.M:.13f}; "
          f"#532 R130 M {M130:.16f}; dM {dM:+.3e} (bar 1e-7)")
    print(f"K2 {'PASS' if ok else 'FAIL'}" + (f" (mutation {MUT})" if MUT else ""))
    return ok


if __name__ == "__main__":
    sys.exit(0 if {"K1": k1, "K2": k2}[sys.argv[1]]() else 1)
