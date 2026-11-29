#!/usr/bin/env python3
"""route_state: POST HOC (not declared in the stage 1 criteria; added after the record was read). The member's state (gamma_1, r_th) in the stored rows against t for the middle member of each route, and the change of
the reference reading between eps = 1e-3 and 1e-4 per member, to see which routes are still changing at the earlier departure. Stored rows only.
usage: python3 route_state.py > record/route_state.1.log"""
import math
import os
import sys

import numpy as np

REPO = os.environ.get("NM_REPO", os.path.expanduser("~/Source/negative-mass-i344"))
sys.path.insert(0, os.path.join(REPO, "notes", "wormhole_evolution"))
sys.argv = ["x"]
import settled_mass_eps_below as B        # noqa: E402

S = B.S
P, B0 = S.load("record")
by = {p["name"]: p for p in P}
mids = ("B0.1", "W2", "C2", "N2", "X2", "Y2")
print("state in the stored rows: gamma_1 (r_th) at t = 9.5 .. 14.5; the reference reading's departure t_dep(1e-4), t_dep(3e-4), t_dep(1e-3)")
print("member   " + "".join(f"  t={t:4.1f}          " for t in np.arange(9.5, 15.01, 1.0)) + "  t_dep (1e-4, 3e-4, 1e-3)")
for nm in mids:
    rows = by[nm]["e"]["m"]["rows"]
    cells = []
    for t in np.arange(9.5, 15.01, 1.0):
        rw = min(rows, key=lambda x: abs(x["t"] - t))          # the stored slices lie every 0.5 in t, not on round values
        s = rw["s_m"]
        cells.append(f"{s / math.sqrt(1 - s * s):+.5f} ({rw['r_th']:.5f})")
    td = [S.ref_read(by[nm], e_)["t_dep"] for e_ in (1e-4, 3e-4, 1e-3)]
    print(f"{nm:8s} " + "  ".join(cells) + "   " + ", ".join(f"{x:.2f}" for x in td))
print("\nthe reference reading's change from eps = 1e-3 to 1e-4 (and 3e-4), per member: gamma_1 relative, r_th, rdot_th")
print("member    d gamma_1 / gamma_1 (1e-4, 3e-4)      d r_th (1e-4, 3e-4)        d rdot_th (1e-4, 3e-4)")
worst = {}
for p in P:
    a = [S.ref_read(p, e_) for e_ in (1e-3, 3e-4, 1e-4)]
    dg = [(a[2]["g1"] - a[0]["g1"]) / a[0]["g1"], (a[1]["g1"] - a[0]["g1"]) / a[0]["g1"]]
    dr = [a[2]["rth"] - a[0]["rth"], a[1]["rth"] - a[0]["rth"]]
    dv = [a[2]["rdot"] - a[0]["rdot"], a[1]["rdot"] - a[0]["rdot"]]
    grp = p["name"][0] if p["name"][0] in "NXYWC" else ("e" if p["name"][0] == "e" else "B")
    worst.setdefault(grp, []).append(abs(dg[0]))
    print(f"{p['name']:8s}  {dg[0]:+.4f} {dg[1]:+.4f}           {dr[0]:+.3e} {dr[1]:+.3e}      {dv[0]:+.3e} {dv[1]:+.3e}")
print("\nlargest |d gamma_1| / gamma_1 from 1e-3 to 1e-4 per route: " + ", ".join(f"{g}: {max(v):.4f}" for g, v in worst.items()))
