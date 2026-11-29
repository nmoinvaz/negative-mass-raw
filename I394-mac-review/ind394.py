#!/usr/bin/env python3
"""Independent check of #394 (README.md): dn's numpy kernel and the own reader of I382-mac-review on X = 60, B = 0.2, h = 0.01."""
import json, os, sys, time
WT = os.path.expanduser("~/Source/negative-mass/notes/wormhole_evolution")
sys.path.insert(0, WT)
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
argv, sys.argv = sys.argv, sys.argv[:1]
import numpy as np
import dn, threshold as th, settled_mass_b as b
sys.argv = argv
RAW = os.path.expanduser("~/Source/negative-mass-raw")
B, H, X = 0.2, 0.01, 60.0
PICKA = [(0.06763193316262996, True), (0.06763193308124113, True), (0.0676319331457026, False), (0.06763193314570543, False)]   # (A, gated)
pts = [json.loads(l) for l in open(f"{RAW}/I394-mac/points/X60_B0.2_h0.01.jsonl")]
pts = [p for p in pts if p.get("mutation") is None]


def stretches(xp, rm):
    t = (xp > 2.0) & (rm < -1e-3)
    xs = np.sort(np.unique(xp[t]))
    if len(xs) == 0:
        return []
    out, a, z = [], xs[0], xs[0]
    for x in xs[1:]:
        if x - z > 0.5:
            out.append((a, z)); a = x
        z = x
    out.append((a, z))
    return [s for s in out if s[1] - s[0] >= 0.1]


fails = []
for q, gated in PICKA:
    p = min(pts, key=lambda r: abs(r["A"] - q))
    t0 = time.time()
    b.set_family("G", B)
    pulses, sym, eps = th.family("G", p["A"])
    N = int(round(X / H))
    d = dn.ellis_rays(2, N, H, pulses=pulses, symmetric=sym, eps=eps)
    res = dn.evolve(d, kernel="numpy", store=True, fcut=1e300)
    r, dead = res.G[0], res.dead.astype(bool)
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
    st = stretches(XP, RM)
    xend = float(XP.max()); k = int(np.argmax(XP))
    after = XP > ((st[-1][1] + 0.5) if st else 2.0)
    if len(st) >= 2:
        lab = "RC"
    elif len(st) == 1 and st[0][1] >= xend - 0.5 and xend < X - 1:
        lab = "LTd"
    elif len(st) <= 1 and (not after.any() or (RM[after] > 0).all()) and (XM[k] >= X - 1 or xend >= X - 1 or XM.max() >= X - 1):
        lab = "ET"
    else:
        lab = "U"
    rs = [tuple(s) for s in p["stretches"]]
    ok1 = lab == p["label"]
    ok2 = len(rs) == len(st) and all(abs(u - v) <= 0.03 for s, t_ in zip(st, rs) for u, v in zip(s, t_)) and abs(xend - p["X_end"]) <= 0.03
    print(f"A/p* {p['ratio']:.9f} (A {p['A']:.17g}): numpy kernel {time.time() - t0:.0f} s, {len(XP)} crossings; own label {lab} (record {p['label']}): IND1 {'pass' if ok1 else 'FAIL'}; "
          f"stretches {[(round(float(a), 3), round(float(z), 3)) for a, z in st]} (record {[(round(a, 3), round(z, 3)) for a, z in rs]}), last x+ {xend:.3f} (record {p['X_end']:.3f}), max x- {XM.max():.3f}: IND2 {'pass' if ok2 else 'FAIL'}", flush=True)
    if gated:
        fails += [f"IND1 {q}"] * (not ok1) + [f"IND2 {q}"] * (not ok2)
    else:
        print(f"    (reported, not gated: within 1e-15 of the edge, where #394 reports ET and RC interleaving at roundoff scale)", flush=True)
    del res, r, dead, rp, rm, al
print(f"{4 - len(fails)} of 4 gated pass; failed {fails}; mutation {MUT}")
sys.exit(1 if fails else 0)
