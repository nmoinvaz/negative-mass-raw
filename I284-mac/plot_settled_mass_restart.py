#!/usr/bin/env python3
"""Figure of #284: the tuned member of family G (D = 4, B = 0.1) past the pair's roundoff floor by restart: r_th(t), dr_th/dtau and gamma_1 for both h, against
#267's pair and the extrapolation r_th(20) + 1.26e-3 (tau - tau_20).
usage: plot_settled_mass_restart.py RAWDIR OUT.svg [H1,H2]     (RAWDIR holds runs/h<h>/...; numbers from the same functions as settled_mass_restart.py analyze)
The graph primitives are the vendored data_graphs.py (the arriba graph-data skill's), unchanged."""
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
NOTES = os.path.expanduser("~/Source/negative-mass-i284/notes/wormhole_evolution")
sys.path.insert(0, NOTES)
import data_graphs as dg                  # noqa: E402
raw, out = sys.argv[1], sys.argv[2]
hs = tuple(float(x) for x in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.01, 0.005)
sys.argv = ["x"]
import settled_mass_restart as rs         # noqa: E402

td = rs.td
OM = rs.CRIT["odd_max"]
D = {h: rs.load_run(raw, h) for h in hs}
hf = hs[-1]
ref = D[hf]["ref"]
S = []                                     # (label, color, t, r, tau, odd, rows)
slots = [dg.SERIES[0], dg.SERIES[1], dg.SERIES[2], dg.SERIES[3]]
k = 0
for h in hs:
    for arm in rs.ARMS:
        z = D[h][("loc", arm)]
        ok = (np.abs(z["odd"]) <= OM) & (z["t"] >= 18.6)
        S.append((f"h = {h:g}, {arm}", slots[k % 4], z["t"][ok], z["r"][ok], z["tau"][ok], z["odd"][ok], D[h][("mem", arm)]["rows"]))
        k += 1
z = D[hf][("loc", "resolve")]
r20 = float(np.interp(20.0, z["t"], z["r"]))
tau20 = float(np.interp(20.0, z["t"], z["tau"]))
tx = np.linspace(20.0, 42.0, 50)
rx = r20 + rs.CRIT["ext"]["speed"] * (np.interp(tx, z["t"], z["tau"]) - tau20)
okr = (np.abs(ref["odd"]) <= OM) & (ref["t"] >= 14.0)
print("t     r_th(resolve, finest)  r_th(grid, finest)  extrapolation  |odd| (resolve)")
zr, zg = D[hf][("loc", "resolve")], D[hf][("loc", "grid")]
for tt in (20.0, 24.0, 28.0, 30.0, 32.0, 36.0, 40.0):
    print(f"{tt:5.1f} {np.interp(tt, zr['t'], zr['r']):.7f}  {np.interp(tt, zg['t'], zg['r']):.7f}  {r20 + rs.CRIT['ext']['speed'] * (np.interp(tt, zr['t'], zr['tau']) - tau20):.7f}  {abs(np.interp(tt, zr['t'], zr['odd'])):.2e}")

svg = dg.Svg(760)
X0, PW, PH = 86, 600, 170
y = 28
y = dg.caption(svg, 16, y, "The tuned member's throat radius past the pair's roundoff floor, by restart",
               "D = 4, B = 0.1, a = 1. The pair A -/+ delta' of the restart (corner at t = 18, A bisected to the rounding of the data) against #267's pair 1e-12 (ends at t = 22) and the extrapolation r_th(20) + 1.26e-3 (tau - tau_20).")
xm, ym = dg.axes(svg, X0, y, PW, PH, (14, 42), (1.002, 1.037), "time t = (x+ + x-)/sqrt(2) (a)", "throat radius r_th (a)", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.3f}")


def line(svg, xs, ys, color, dash=None, width=1.5):
    pts = " ".join(f"{xm(a):.1f},{ym(b_):.1f}" for a, b_ in zip(xs, ys))
    svg.add('<polyline fill="none" stroke="' + color + '" stroke-width="' + str(width) + '"' + (f' stroke-dasharray="{dash}"' if dash else "") + ' points="' + pts + '"/>')


line(svg, ref["t"][okr][::6], ref["r"][okr][::6], dg.SERIES[-1], width=3)
line(svg, tx, rx, dg.SERIES[-1], dash="5 4", width=1.5)
for lab, col, t, r, tau, odd, rows in S:
    line(svg, t[::9], r[::9], col, dash=("2 3" if "grid" in lab else None))
dg.legend(svg, X0 + PW, y - 10, [(lab, col) for lab, col, *_ in S] + [("#267 pair 1e-12", dg.SERIES[-1])])
dg.callout(svg, xm(30), float(ym(np.interp(30.0, zr["t"], zr["r"]))), f"r_th(30) = {np.interp(30.0, zr['t'], zr['r']):.5f}", dx=-110, dy=-44) if False else None
y1 = y + PH + 80
y = dg.caption(svg, 16, y1, "Speed of the throat radius", "dr_th/dtau of the pair's mean (#255's local slope); the dashed line is the 1.26e-3 of #267's fit at t = 14 to 20")
xm2, ym2 = dg.axes(svg, X0, y, PW, PH, (14, 42), (0.0004, 0.0017), "time t (a)", "dr_th/dtau", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v * 1e3:.1f}e-3")
rdr = td.rdot_local(ref["tau"], ref["r"])
mm_ = np.isfinite(rdr) & okr
for a, b_ in zip(ref["t"][mm_], rdr[mm_]):
    pass
svg.add('<polyline fill="none" stroke="' + dg.SERIES[-1] + '" stroke-width="3" points="' + " ".join(f"{xm2(a):.1f},{ym2(b_):.1f}" for a, b_ in zip(ref["t"][mm_], rdr[mm_])) + '"/>')
svg.line(X0, ym2(rs.CRIT["ext"]["speed"]), X0 + PW, ym2(rs.CRIT["ext"]["speed"]), dg.SERIES[-1], 1)
for lab, col, t, r, tau, odd, rows in S:
    rd = td.rdot_local(tau, r)
    m2 = np.isfinite(rd)
    svg.add('<polyline fill="none" stroke="' + col + '" stroke-width="1.5"' + (' stroke-dasharray="2 3"' if "grid" in lab else "") + ' points="' + " ".join(f"{xm2(a):.1f},{ym2(b_):.1f}" for a, b_ in zip(t[m2], rd[m2])) + '"/>')
y2 = y1 + PH + 80
y = dg.caption(svg, 16, y2, "The member's asymmetry gamma_1", "fitted on the pair's mean profile every 0.5 in t from 4 after the corner (#266's reading); gray: #267's pair 1e-12")
xm3, ym3 = dg.axes(svg, X0, y, PW, PH, (14, 42), (0.0462, 0.0480), "time t (a)", "gamma_1", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.4f}")
rr_ = [(r["t"], r["g1_m"]) for r in ref["rows"].values() if np.isfinite(r["g1_m"]) and r["t"] >= 14.0 and r["t"] <= 23.5]
rr_.sort()
svg.add('<polyline fill="none" stroke="' + dg.SERIES[-1] + '" stroke-width="3" points="' + " ".join(f"{xm3(a):.1f},{ym3(b_):.1f}" for a, b_ in rr_) + '"/>')
for lab, col, t, r, tau, odd, rows in S:
    rw = sorted((x["t"], x["g1_m"]) for x in rows if np.isfinite(x["g1_m"]) and abs(np.interp(x["t"], t, odd)) <= OM and x["t"] <= t[-1])
    svg.add('<polyline fill="none" stroke="' + col + '" stroke-width="1.5"' + (' stroke-dasharray="2 3"' if "grid" in lab else "") + ' points="' + " ".join(f"{xm3(a):.1f},{ym3(b_):.1f}" for a, b_ in rw) + '"/>')
try:
    commit = subprocess.check_output(["git", "-C", os.path.expanduser("~/Source/negative-mass-i284"), "rev-parse", "--short", "HEAD"], text=True).strip()
except (subprocess.SubprocessError, OSError):
    commit = "?"
height = dg.footnote(svg, [f"settled_mass_restart.py at negative-mass {commit}", "base pair: #267's 1e-11 (stored p*_h)", "readers: #266, #255"], dg.host_specs(),
                     ["the pair's odd part limits the readable stall (|odd| <= 3e-4)", "solid lines: r re-solved from the ray constraint (the ruling); dotted: the unchanged mean + A Q"],
                     y2 + PH + 100, repo_url="https://github.com/nmoinvaz/negative-mass")
open(out, "w").write(svg.finish(height))
print("wrote", out)
