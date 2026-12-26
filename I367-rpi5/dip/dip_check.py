"""The wall dip of B on each snapshot: bounded minimization of the interpolant against the mesh and dense values of
axial_compact.py, and (R - rs) k of the box. Run from phase2/nonradial: python dip_check.py ../stars/snap"""
import os
import sys

import numpy as np
from scipy.optimize import minimize_scalar

sys.path.insert(0, os.getcwd())
import axial_compact as A

snaps = {float(np.load(f"{sys.argv[1]}/{f}")["alpha_c"]): f for f in os.listdir(sys.argv[1])}
worst_dense = worst_box = 0.0
box_margin = []
family = {f[0]: f for f in (line.split() for line in open(A.FAMILY)) if f and f[0][0] != "#"}
print("  alpha_0     B continuous   mesh - cont   dense - cont   (R-rs)k snapshot   table")
for row in A.family_rows():
    f = snaps[min(snaps, key=lambda a: abs(a - float(row["alpha"])))]
    path = f"{sys.argv[1]}/{f}"
    sol, y, w, box = A.load(path)
    s = A.star(row, path, None)

    def B(r):
        psi, _, m, nu = sol.sol(r)[:4]
        return float(A.axial(np.array([r]), np.exp(np.array([nu]) / 2), np.array([m]), np.exp(np.array([psi])),
                             A.PF.EPS, 2, None)[2][0])

    r0 = s["dip"][1]
    i = np.searchsorted(sol.x, r0)
    lo, hi = sol.x[i - 2], sol.x[i + 1]
    best = minimize_scalar(B, bounds=(lo, hi), method="bounded", options={"xatol": 1e-10}).fun
    mesh = sol.x[(sol.x >= lo) & (sol.x <= hi)]
    on_mesh = min(B(r) for r in mesh)
    k = np.sqrt(1 - float(row["w"]) ** 2)
    rs, R = (float(v) for v in family[row["alpha"]][6:8])
    here, there = (box - rs) * k, (R - rs) * k
    box_margin.append(here)
    worst_dense = max(worst_dense, abs(s["dip"][0] - best))
    print(f"  {row['alpha']}  {best:13.10f}  {on_mesh - best:11.2e}  {s['dip'][0] - best:12.2e}  {here:12.2f}  {there:12.2f}")
print(f"largest |dense - continuous| {worst_dense:.2e}; snapshots with (R-rs)k < 30: "
      f"{sum(m < 30 for m in box_margin)} of {len(box_margin)}")
