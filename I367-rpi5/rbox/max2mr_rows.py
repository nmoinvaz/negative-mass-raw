"""max|2m/r| of each snapshot on the 6000-point grid of phantom_follow.row_of and on 2000001 points, against the
table. Run from phase2/nonradial: python max2mr_rows.py ../stars/snap"""
import os
import sys

import numpy as np

sys.path.insert(0, os.getcwd())
import axial_compact as A

off = 0
snaps = {float(np.load(f"{sys.argv[1]}/{f}")["alpha_c"]): f for f in os.listdir(sys.argv[1])}
print("  alpha_0    table   6000 points   2000001 points")
for row in A.family_rows():
    f = snaps[min(snaps, key=lambda a: abs(a - float(row["alpha"])))]
    sol, y, w, box = A.load(f"{sys.argv[1]}/{f}")
    q = A.stored_quantities(sol, y, w, box)["max2mr"]
    r = np.linspace(sol.x[0], box, 2_000_001)
    fine = np.max(np.abs(2 * sol.sol(r)[2] / r))
    differs = f"{fine:.4f}" != row["max2mr"]
    off += differs
    print(f"  {row['alpha']}  {row['max2mr']}  {q:11.6f}  {fine:13.6f}{'  4th decimal differs' if differs else ''}")
print(f"{off} of {len(A.family_rows())} rows round differently on the fine grid")
