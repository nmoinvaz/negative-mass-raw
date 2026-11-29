#!/usr/bin/env python3
"""b0_floor: POST HOC (not declared in the stage 1 criteria; added after the record was read). B0's reference reading (r_th - 1, rdot_th, t_dep) at eps = 1e-4 to 1e-2 at the three stored resolutions
h = 0.02, 0.01, 0.005, to see whether the excess over -1.41 eps^2 and -3.24 eps^2 at 3e-4 and 1e-4 depends on h. Stored runs only (#266's G_B0).
usage: python3 b0_floor.py > record/b0_floor.1.log"""
import os
import sys

REPO = os.environ.get("NM_REPO", os.path.expanduser("~/Source/negative-mass-i344"))
sys.path.insert(0, os.path.join(REPO, "notes", "wormhole_evolution"))
sys.argv = ["x"]
import settled_mass_eps_below as B        # noqa: E402

S = B.S
epss = (1e-4, 1.778e-4, 3e-4, 5.62e-4, 1e-3, 2e-3, 5e-3, 1e-2)
print("B0 (static member), reference reading: r_th - 1, rdot_th and the excess over -1.41 eps^2 and -3.24 eps^2, per h")
print("h       eps        t_dep    r_th - 1     excess_r     rdot_th      excess_v     (r_th - 1)/eps^2  rdot_th/eps^2")
for h in (0.02, 0.01, 0.005):
    p = dict(name=f"B0h{h:g}", grp="B0", e=S.e2.entry("B0", h))
    for eps in epss:
        x = S.ref_read(p, eps)
        er = (x["rth"] - 1.0) - (-1.41 * eps ** 2)
        ev = x["rdot"] - (-3.24 * eps ** 2)
        print(f"{h:<7g} {eps:<10.4g} {x['t_dep']:7.3f}  {x['rth'] - 1.0:+.3e}  {er:+.3e}  {x['rdot']:+.3e}  {ev:+.3e}   {(x['rth'] - 1.0) / eps ** 2:+10.3f}  {x['rdot'] / eps ** 2:+10.3f}")
