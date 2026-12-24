"""#353: old (name rule) and new (tagged) spread of every row of the four outputs, from records/, and D of the rtol 1e-12
variant against the base's at every gamma.  Run from this folder: python3 -I spread_table.py"""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = 'base (rtol1e-10, phi_cut1e-9, R60)'
PHI = 'phi_cut 1e-12 (larger r_m)'
VARS = [BASE, 'rtol 1e-12', PHI, 'background R=90', 'r0 = 3e-3']
GAMS = {2: [0.001, 0.03, 0.3, 1, 3, 10, 40, 137], 4: [0.001, 0.03, 0.3, 1, 3, 10, 40, 137, 300, 1000, 3000],
        5: [0.001, 0.03, 0.3, 1, 3, 10, 40, 137, 300, 1000, 6000],
        6: [0.001, 0.03, 0.3, 1, 3, 10, 40, 137, 300, 1000, 12000]}


def spread(v):
    return (max(v) - min(v)) / abs(np.mean(v))


print("| l | γ | old printed | new printed | old | new | new/old − 1 | base in range | D rtol 1e-12 / D base − 1 |")
print("|---|---|---|---|---|---|---|---|---|")
rows = differ = 0
worst = (0, None)
for l in GAMS:
    res = {}
    for line in open(os.path.join(HERE, 'records', f'convergence_l{l}_w0.7603.partial.csv')):
        r = json.loads(line)
        if isinstance(r, list):
            res[(r[0], r[1])] = r[2]
    for g in GAMS[l]:
        D = {k: res[(k, float(g))] for k in VARS}
        old = spread([D[k] for k in VARS if 'phi_cut' not in k])
        new = spread([D[k] for k in VARS if k != PHI])
        others = [D[k] for k in VARS if k not in (BASE, PHI)]
        inside = min(others) <= D[BASE] <= max(others)
        rows += 1
        differ += f"{old:.1e}" != f"{new:.1e}"
        if abs(new / old - 1) > worst[0]:
            worst = (abs(new / old - 1), (l, g))
        print(f"| {l} | {g:g} | {old:.1e} | {new:.1e} | {old:.4e} | {new:.4e} | {new / old - 1:+.2e} | "
              f"{'yes' if inside else 'NO'} | {D['rtol 1e-12'] / D[BASE] - 1:+.2e} |")
print()
print(f"rows: {rows}; rows whose printed spread differs: {differ}; largest |new/old - 1| {worst[0]:.2e} at l, γ = "
      f"{worst[1]}")
