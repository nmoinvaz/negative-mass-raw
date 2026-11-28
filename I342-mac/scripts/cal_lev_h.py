#!/usr/bin/env python3
"""cal_lev_h.py: development calibration before the rule (stage 1, item 2): the leverage in V3's fourteen-member design (eps = 1e-2, B = 0's frozen offsets subtracted)
of N1-N3, X1-X3, Y1-Y3 from the stored h = 0.005 runs and from the stored h = 0.02 tuning runs. Stored data only; no predictor is evaluated."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i342/notes/wormhole_evolution"))
import numpy as np
import settled_mass_blind as B
import settled_mass_route5 as s5
E = B.E; r = B.r
B.PART = "record"; B.MODE = "analyze"
RAW = os.path.expanduser("~/Source/negative-mass-raw")
off = dict(dr=-0.0001411563509537972, dv=-0.00032396823062010683)            # I317-mac/frozen_v3.json, V3_1e-2, b0
B.seed_x()
for n, spec, _ in s5.POINTS5:
    E._E[(n, B.H)] = r.load_point(os.path.join(RAW, "I313-mac", "runs"), spec, B.H)
train = B.FIT
P2 = {n: E.read(n, 1e-2) for n in (B.REF,) + train}
Pv = B.apply_offsets(P2, off["dr"], off["dv"])
A = E.design(np.array([Pv[n]["g1"] for n in train]), np.array([Pv[n]["rdot"] for n in train]), "P3")
G = np.linalg.inv(A.T @ A)
L_of = lambda g1, v: float(E.design(np.array([g1]), np.array([v]), "P3")[0] @ G @ E.design(np.array([g1]), np.array([v]), "P3")[0])
cases = {"N": [(0.05648, 3.5, 0.75), (0.1101, 3.5, 0.75), (0.136, 3.5, 0.75)], "X": [(0.09112, 4.0, 1.5), (0.1695, 4.0, 1.5), (0.2044, 4.0, 1.5)],
         "Y": [(0.0394, 5.0, 0.7), (0.0768, 5.0, 0.7), (0.09431, 5.0, 0.7)]}
names = {"N": E.THREE, "X": B.XN, "Y": tuple(n for n, _, _ in s5.POINTS5)}
for rt, specs in cases.items():
    for n, spec in zip(names[rt], specs):
        p5 = E.read(n, 1e-2)
        for root in (f"{RAW}/I305-mac/dev/runs_dev", f"{RAW}/I295-mac/dev/runs_dev", f"{RAW}/I313-mac/dev/runs_dev"):
            if os.path.isdir(os.path.join(root, r.tag_of("G", spec))):
                E._E[(n + "_02", 0.02)] = r.load_point(root, spec, 0.02)
                p2 = E.read(n + "_02", 1e-2, 0.02)
                break
        print(f"{n}: h=0.02 eps=1e-2: g1 {p2['g1']:.5f} rdot' {p2['rdot'] - off['dv']:+.3e} L {L_of(p2['g1'], p2['rdot'] - off['dv']):.3f} | "
              f"h=0.005: g1 {p5['g1']:.5f} rdot' {p5['rdot'] - off['dv']:+.3e} L {L_of(p5['g1'], p5['rdot'] - off['dv']):.3f}")
