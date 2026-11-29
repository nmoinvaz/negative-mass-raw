#!/usr/bin/env python3
"""Independent check of #287's map (see README.md): dn.evolve and node differences on G's prompt member."""
import json, os, sys
WT = os.path.expanduser("~/Source/negative-mass-i300/notes/wormhole_evolution")
sys.path.insert(0, WT)
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
argv, sys.argv = sys.argv, sys.argv[:1]
import numpy as np
import dn
import settled_mass_b as b
sys.argv = argv
RAW = os.path.expanduser("~/Source/negative-mass-raw")
fails = []


def stretch(xp, rm, lo=2.0, bar=-1e-3):
    t = (xp > lo) & (rm < bar)
    return (float(xp[t].min()), float(xp[t].max())) if t.any() else (None, None)


for B in (0.2, 0.165):
    h = 0.01
    ps = json.load(open(f"{RAW}/I287-win/runs/G_B{B:g}_h{h:g}/G_B{B:g}/h{h:g}/pstar/summary.json"))["ps"]
    b.set_family("G", B)
    r = b.g.run_real_g(h, 1e-8, ps)
    d = r["data"]
    res = dn.evolve(d, store=True)
    G = res.G[0]
    rp = (G[2:, 1:-1] - G[:-2, 1:-1]) / (2 * h)          # d/dx+ at node (i, j), i, j interior
    rm = (G[1:-1, 2:] - G[1:-1, :-2]) / (2 * h)
    alive = ~(res.dead[1:-1, 1:-1].astype(bool) | res.dead[2:, 1:-1].astype(bool) | res.dead[:-2, 1:-1].astype(bool)
              | res.dead[1:-1, 2:].astype(bool) | res.dead[1:-1, :-2].astype(bool))
    XP, RM = [], []
    for i in range(rp.shape[0]):
        a = rp[i]
        k = np.where(alive[i, :-1] & alive[i, 1:] & (a[:-1] > 0) & (a[1:] <= 0))[0]
        for jj in k:
            fr = a[jj] / (a[jj] - a[jj + 1])
            XP.append((i + 1) * h)
            RM.append(rm[i, jj] + fr * (rm[i, jj + 1] - rm[i, jj]))
    XP, RM = np.array(XP), np.array(RM)
    if MUT == "rm_sign":
        RM = -RM
    z = np.load(f"{RAW}/I287-win/runs/G_B{B:g}_h{h:g}/zeros.npz")
    s_ind, s_map = stretch(XP, RM), stretch(z["xp"], z["rm"])
    ok1 = None not in s_ind and all(abs(a - c) <= 2 * h + 0.01 * c for a, c in zip(s_ind, s_map))
    after = (XP >= (s_ind[1] or 0) + 0.5) & (XP <= 8.0)
    ok2 = bool(after.any() and (RM[after] > 0).all())
    print(f"B {B:g} h {h:g}: dn.evolve {res.G.shape[1]}x{res.G.shape[2]} nodes, {len(XP)} crossings; trapped stretch ind {s_ind}, map {s_map}: "
          f"IND1 {'pass' if ok1 else 'FAIL'}; r_- after the stretch: min {RM[after].min() if after.any() else float('nan'):+.4f}, "
          f"at x+ = 8 {RM[after][-1] if after.any() else float('nan'):+.4f} ({after.sum()} crossings): IND2 {'pass' if ok2 else 'FAIL'}", flush=True)
    fails += [f"IND1 B{B:g}"] * (not ok1) + [f"IND2 B{B:g}"] * (not ok2)
print(f"{4 - len(fails)} of 4 pass; failed {fails}; mutation {MUT}")
sys.exit(1 if fails else 0)
