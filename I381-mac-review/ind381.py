#!/usr/bin/env python3
"""Independent check of #381 and #386 (README.md): dn's numpy kernel and an own reader on G's prompt member, X = 30, h = 0.02."""
import json, os, sys, time
WT = os.path.expanduser("~/Source/negative-mass/notes/wormhole_evolution")
sys.path.insert(0, WT)
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
argv, sys.argv = sys.argv, sys.argv[:1]
import numpy as np
import dn, threshold as th, settled_mass_b as b
sys.argv = argv
RAW = os.path.expanduser("~/Source/negative-mass-raw")
H, X = 0.02, 30.0
fails = []
for B in (0.175, 0.2):
    ps = json.load(open(f"{RAW}/I287-win/runs/G_B{B:g}_h{H:g}/G_B{B:g}/h{H:g}/pstar/summary.json"))["ps"]
    for side, sg in (("m", -1.0), ("p", 1.0)):
        t0 = time.time()
        b.set_family("G", B)
        pulses, sym, eps = th.family("G", ps + sg * 1e-8)
        N = int(round(X / H))
        d = dn.ellis_rays(2, N, H, pulses=pulses, symmetric=sym, eps=eps)
        res = dn.evolve(d, kernel="numpy", store=True, fcut=1e300)
        r = res.G[0]
        dead = res.dead.astype(bool)
        rp = (r[2:, 1:-1] - r[:-2, 1:-1]) / (2 * H)
        rm = (r[1:-1, 2:] - r[1:-1, :-2]) / (2 * H)
        al = ~(dead[1:-1, 1:-1] | dead[2:, 1:-1] | dead[:-2, 1:-1] | dead[1:-1, 2:] | dead[1:-1, :-2])
        XP, XM, RM = [], [], []
        for i in range(rp.shape[0]):
            a = rp[i]
            for jj in np.where(al[i, :-1] & al[i, 1:] & (a[:-1] > 0) & (a[1:] <= 0))[0]:
                fr = a[jj] / (a[jj] - a[jj + 1])
                XP.append((i + 1) * H); XM.append((jj + 1 + fr) * H); RM.append(rm[i, jj] + fr * (rm[i, jj + 1] - rm[i, jj]))
        XP, XM, RM = np.array(XP), np.array(XM), np.array(RM)
        if MUT == "rm_sign":
            RM = -RM
        c = dict(np.load(f"{RAW}/I386-win/runs/G_B{B:g}_{side}_X30_h{H:g}/crossings.npz"))
        same = len(c["xp"]) == len(XP) and np.allclose(c["xp"], XP, atol=1e-12, rtol=0)
        dmax = float(np.max(np.abs(c["rm"] - (-RM if MUT == "rm_sign" else RM)))) if same else float("inf")
        ok1 = same and dmax <= 1e-9
        t = (XP > 2.0) & (RM < -1e-3)
        xs = np.sort(XP[t])
        nst = 0 if len(xs) == 0 else 1 + int(np.sum(np.diff(xs) > 0.5))
        end = float(xs.max()) if len(xs) else 2.0
        after = XP >= end + 0.5
        ok2 = nst == 1 and bool(after.any()) and bool((RM[after] > 0).all())
        ok3 = len(XM) > 0 and XM[-1] >= X - 2 * H and RM[-1] > 0.5
        print(f"B {B:g} {side}: numpy kernel {time.time() - t0:.0f} s, {len(XP)} crossings (#386: {len(c['xp'])}); IND1 {'pass' if ok1 else 'FAIL'} (max |dr_-| {dmax:.1e}); "
              f"stretches {nst} ending at x+ {end:.2f}, IND2 {'pass' if ok2 else 'FAIL'}; last crossing x+ {XP[-1]:.2f}, x- {XM[-1]:.2f}, r_- {RM[-1]:+.4f}: IND3 {'pass' if ok3 else 'FAIL'}", flush=True)
        fails += [f"IND1 B{B:g}{side}"] * (not ok1) + [f"IND2 B{B:g}{side}"] * (not ok2) + [f"IND3 B{B:g}{side}"] * (not ok3)
print(f"{12 - len(fails)} of 12 pass; failed {fails}; mutation {MUT}")
sys.exit(1 if fails else 0)
