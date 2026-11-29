"""Independent reading of #387's stored members: own t_dep from pair.npz, own plateau from series.npz, own slope.
Shares only the stored arrays and #267's reference numbers quoted in the issue; imports none of the project's code."""
import json, os, sys
import numpy as np
RAW = os.path.expanduser("~/Source/negative-mass-raw/I387-mac/runs")
REF = {0.01: (1.008753, 0.237667), 0.005: (1.008642, 0.237622)}   # #267's e12 r_th, M at the same h (tables)
mut = sys.argv[1] if len(sys.argv) > 1 else None
fails = 0
for h in (0.01, 0.005):
    rows = []
    for T in (22, 24, 26, 28, 30, 32, 34, 36, 38):
        d = f"{RAW}/h{h:g}/grid/t{T}"
        m = json.load(open(f"{d}/member.json"))
        P = np.load(f"{d}/pair.npz"); S = np.load(f"{d}/series.npz")
        t, r, odd = P["t"], P["r"], np.abs(P["odd"])
        k = np.argmax(odd >= 1e-3 * r)                       # first crossing of |odd| = 1e-3 r
        f = (1e-3 * r[k - 1] - odd[k - 1]) / ((odd[k] - 1e-3 * r[k]) + (1e-3 * r[k - 1] - odd[k - 1]))
        tdep = t[k - 1] + f * (t[k] - t[k - 1]); rth = r[k - 1] + f * (r[k] - r[k - 1])
        F, M = S["F"], S["M"]
        sel = F >= (1e4 if mut != "low_F" else 1.0)          # own plateau: mean of M over the chain where F >= 1e4
        Mp = float(np.mean(M[sel])); spread = float(np.ptp(M[sel]))
        rows.append((T, tdep, rth, Mp, spread, m["t_dep"], m["r_th"], m["plat05"]))
    rr = np.array([x[2] for x in rows]); MM = np.array([x[3] for x in rows])
    print(f"h = {h:g}")
    print("  T   t_dep(own)  t_dep(rec)  r_th(own)   r_th(rec)   M(own, F>=1e4)  spread    plat05(rec)  dM own-rec  resid(0.277)")
    r0, M0 = REF[h]
    for T, td_, rt, Mp, sp, tdr, rtr, pl in rows:
        res = Mp - (M0 + 0.277 * (rt - r0))
        print(f"  {T:<3d} {td_:<11.4f} {tdr:<11.4f} {rt:<11.6f} {rtr:<11.6f} {Mp:<15.8f} {sp:<9.2e} {pl:<12.8f} {Mp - pl:+.1e}   {res:+.2e}")
        if abs(td_ - tdr) > 0.02 or abs(rt - rtr) > 2e-6 or abs(Mp - pl) > 2e-5:
            fails += 1
    sel = np.array([x[0] >= 26 for x in rows])
    a, b0 = np.polyfit(rr[sel], MM[sel], 1)
    print(f"  own least-squares slope dM/dr_th over t_dep 26..38: {a:.4f}; M/r_th range {np.ptp(MM/rr):.2e} (mean {np.mean(MM/rr):.5f})")
print(f"IND: {fails} disagreements (bars: t_dep 0.02, r_th 2e-6, M 2e-5); mutation {mut}")
sys.exit(1 if fails else 0)
