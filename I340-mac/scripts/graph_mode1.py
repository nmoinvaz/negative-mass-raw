#!/usr/bin/env python3
"""Figure of #340: the first-order mode m1 of a pair's mean against the offset of its centre, on #285's stored runs and on the pairs run here.

usage: python3 graph_mode1.py [RAW] [OUT.svg]    RAW = negative-mass-raw/I340-mac (default: this script's parent), OUT default RAW/mode1.svg
The numbers come from the functions of notes/wormhole_evolution/settled_mass_mode1.py (negative-mass worktree wip/i340-first-order-mode), run quietly here.
The graph primitives are data_graphs.py beside this script (the arriba graph-data skill's, unchanged)."""
import io
import os
import subprocess
import sys
from contextlib import redirect_stdout

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(HERE)
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(RAW, "mode1.svg")
CODE = os.path.expanduser("~/Source/negative-mass-i340/notes/wormhole_evolution")
sys.path.insert(0, HERE)
sys.path.insert(0, CODE)
import data_graphs as dg                  # noqa: E402
import settled_mass_mode1 as M            # noqa: E402

with redirect_stdout(io.StringIO()):
    out1, macs = M.part1()
    res2, out2 = M.part2(RAW, os.path.join(RAW, "runs"), macs)
T, fit = macs[0.005]
mac_m1 = M.m1_of(T[12], 12, fit)
mac_m = 0.5 * (mac_m1[0] + mac_m1[1])
k = (0.005, 12)
sd8 = out1[k]["sd"]["m"]
rr = [r for r in M.ROWS1[(0.005, 12, "runs")]]
rs = [r for r in M.ROWS1[(0.005, 12, "runs_self")]]
rs11 = [r for r in M.ROWS1[(0.005, 11, "runs_self")]]
f_runs = out1[k]["f9"]
f_part2 = out2[12]
cen = [(lab, M.ROWS2[(lab, 12)]) for lab, _ in M.CENTRES]

print("part 1, h = 0.005, delta = 1e-12 (runs: m1 at the Mac's p*_h; runs_self: m1 at the realization's own)")
print("realization   x = D/delta   m1 runs   m1 runs_self")
for a, b in zip(rr, rs):
    print(f"{a['nm']:<12} {a['x']:+.4f}      {a['m1m']:+.4f}    {b['m1m']:+.4f}")
print(f"Mac e12 m1 {mac_m:+.4f}; roundoff sd8 {sd8:.4f}; S1 slope {f_runs['slope']:+.3f} +- {f_runs['se_slope']:.3f}")
print("part 2, delta = 1e-12: centre   s/delta   m1")
for lab, r in cen:
    print(f"{lab:<8} {r['s'] / 1e-12:+.4f}   {r['m1m']:+.4f}")
print(f"P2S slope {f_part2['slope']:+.3f} +- {f_part2['se_slope']:.3f}")

svg = dg.Svg(760)
X0, PW, PH = 86, 600, 200
y = 28
LIM = 0.3
ticks_fmt = lambda v: f"{v:+.2f}"          # noqa: E731

# --- panel 1: #285's stored runs
y = dg.caption(svg, 16, y, "m1 against the offset D/delta of the pair's centre: eight ulp-noise realizations and one noise-free run (the laptop, #285)",
               "h = 0.005, delta = 1e-12; line: m1 = D/delta; dotted: +-2 sd of the roundoff scatter (the realizations at their own p*_h)")
xm, ym = dg.axes(svg, X0, y, PW, PH, (-LIM, LIM), (-LIM, LIM), "D/delta of the centre (the Mac's p*_h minus the realization's own, over delta)", "m1 of the pair's mean", xfmt=ticks_fmt, yfmt=ticks_fmt)
svg.line(xm(-LIM), ym(-LIM), xm(LIM), ym(LIM), dg.SERIES[-1], 1.5)
for v in (-2 * sd8, 2 * sd8):
    svg.add(f'<line x1="{X0}" y1="{ym(v):.1f}" x2="{X0 + PW}" y2="{ym(v):.1f}" stroke="{dg.SERIES[-1]}" stroke-width="1" stroke-dasharray="2 4"/>')
for a in rr:
    dg.marker(svg, "circle", xm(a["x"]), ym(a["m1m"]), dg.SERIES[0], f"{a['nm']} at the Mac's p*_h: D/delta {a['x']:+.4f}, m1 {a['m1m']:+.4f}")
for j, b in enumerate(rs):
    dg.marker(svg, "square", xm((j - 4) * 0.012), ym(b["m1m"]), dg.SERIES[1], f"{b['nm']} at its own p*_h (D = 0, spread sideways): m1 {b['m1m']:+.4f}")
dg.marker(svg, "diamond", xm(0.0), ym(mac_m), dg.SERIES[2], f"the Mac's e12 pair (#318): m1 {mac_m:+.4f}")
dg.callout(svg, xm(0.0), ym(mac_m), f"the Mac's e12: {mac_m:+.3f}", dx=70, dy=36)
dg.legend(svg, X0 + PW, y - 10, [("at the Mac's p*_h", dg.SERIES[0]), ("at own p*_h", dg.SERIES[1]), ("the Mac, e12", dg.SERIES[2])])

# --- panel 2: pairs run here
y1 = y + PH + 70
y = dg.caption(svg, 16, y1, "m1 against the shift s of the centre: eleven centres on the Mac",
               f"h = 0.005, delta = 1e-12, centre = the Mac's p*_h + s; line: m1 = s/delta; fit slope {f_part2['slope']:+.2f} +- {f_part2['se_slope']:.2f}")
xm2, ym2 = dg.axes(svg, X0, y, PW, PH, (-LIM, LIM), (-LIM, LIM), "s/delta of the centre", "m1 of the pair's mean", xfmt=ticks_fmt, yfmt=ticks_fmt)
svg.line(xm2(-LIM), ym2(-LIM), xm2(LIM), ym2(LIM), dg.SERIES[-1], 1.5)
for lab, r in cen:
    if lab == "z0":
        continue
    dg.marker(svg, "circle", xm2(r["s"] / 1e-12), ym2(r["m1m"]), dg.SERIES[0], f"centre {lab}: s/delta {r['s'] / 1e-12:+.4f}, m1 {r['m1m']:+.4f}")
r0 = M.ROWS2[("z0", 12)]
dg.marker(svg, "diamond", xm2(0.0), ym2(r0["m1m"]), dg.SERIES[2], f"s = 0 (the Mac's e12, reproduced bit for bit): m1 {r0['m1m']:+.4f}")
dg.callout(svg, xm2(0.0), ym2(r0["m1m"]), f"s = 0: {r0['m1m']:+.3f}", dx=70, dy=36)
dg.legend(svg, X0 + PW, y - 10, [("shifted centres", dg.SERIES[0]), ("s = 0", dg.SERIES[2])])

# --- panel 3: the effective offset of a realization at delta = 1e-12 and 1e-11
y2 = y + PH + 70
d12 = np.array([r["m1m"] * 1e-12 for r in rs]) / 1e-14
d11 = np.array([r["m1m"] * 1e-11 for r in rs11]) / 1e-14
cc = float(np.corrcoef(d11, d12)[0, 1])
y = dg.caption(svg, 16, y2, "The offset of a realization's pair does not depend on delta: D_eff = m1 x delta at delta = 1e-12 against 1e-11",
               f"the laptop's runs_self, h = 0.005, nine realizations; line: equal; correlation {cc:+.2f}")
LD = 20.0
xm3, ym3 = dg.axes(svg, X0, y, PW, PH, (-LD, LD), (-LD, LD), "D_eff at delta = 1e-11 (1e-14)", "D_eff at delta = 1e-12 (1e-14)", xfmt=lambda v: f"{v:+.0f}", yfmt=lambda v: f"{v:+.0f}")
svg.line(xm3(-LD), ym3(-LD), xm3(LD), ym3(LD), dg.SERIES[-1], 1.5)
for a, b, nm in zip(d11, d12, [r["nm"] for r in rs]):
    dg.marker(svg, "circle", xm3(a), ym3(b), dg.SERIES[0], f"{nm}: D_eff {a:+.1f}e-14 at 1e-11, {b:+.1f}e-14 at 1e-12")
print(f"part 1, runs_self: D_eff (1e-14) at 1e-11 vs 1e-12, correlation {cc:+.3f}")
for nm, a, b in zip([r["nm"] for r in rs], d11, d12):
    print(f"{nm:<12} {a:+7.2f} {b:+7.2f}")

try:
    commit = subprocess.check_output(["git", "-C", CODE, "rev-parse", "--short", "HEAD"], text=True).strip()
except (subprocess.SubprocessError, OSError):
    commit = "?"
height = dg.footnote(svg, [f"settled_mass_mode1.py at negative-mass {commit}", "runs of #285 (surface-laptop-4, Windows), the Mac's p*_h of #267", "lambda, c(delta): #318's LIFE"], dg.host_specs(),
                     ["a pair's m1 is read from integer crossing indices: 0.0008 per crossing pair at h = 0.005", "the 22 Mac pairs ran under load, bit for bit the same as the development pairs"],
                     y + PH + 36, repo_url="https://github.com/nmoinvaz/negative-mass")
open(OUT, "w").write(svg.finish(height))
print("wrote", OUT)
