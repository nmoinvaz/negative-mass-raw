#!/usr/bin/env python3
"""Figure of #388: the tuned member of family G (D = 4, B = 0.1) restarted twice, at t = 18 (#284) and at t = 34: r_th(t) and dr_th/dtau(t) for both h (grid arm, the record), the second
restart's difference from the first for t <= 36 (the issue's test, bar 1e-5) and out to the end of the first pair, and the h-difference.
usage: plot_settled_mass_restart2.py RAWDIR I284RUNS OUT.svg [H1,H2]     (RAWDIR holds runs/h<h>/...; numbers from the same functions as settled_mass_restart2.py analyze)
The graph primitives are the vendored data_graphs.py (the arriba graph-data skill's), unchanged."""
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
NOTES = os.path.expanduser("~/Source/negative-mass-i388/notes/wormhole_evolution")
sys.path.insert(0, NOTES)
import data_graphs as dg                  # noqa: E402
raw, i284, out = sys.argv[1], sys.argv[2], sys.argv[3]
hs = tuple(float(x) for x in sys.argv[4].split(",")) if len(sys.argv) > 4 else (0.01, 0.005)
sys.argv = ["x"]
import settled_mass_restart2 as rs        # noqa: E402

r1, td = rs.r1, rs.td
OM = rs.CRIT["odd_max"]
OS = 1e-5
D = {h: rs.load_run2(raw, h, i284) for h in hs}
ARM = "grid"
cols = {h: dg.SERIES[k] for k, h in enumerate(hs)}


def series(loc, t_lo, odd_max=OM):
    ok = (np.abs(loc["odd"]) <= odd_max) & (loc["t"] >= t_lo)
    return loc["t"][ok], loc["r"][ok], loc["tau"][ok], loc["odd"][ok]


S = {}                                              # (restart, h) -> t, r, tau, speed
for h in hs:
    for rk, loc, tl_ in ((1, D[h][ARM]["r1"]["loc"], 29.0), (2, D[h][ARM]["loc"], 34.5)):
        t, r, tau, odd = series(loc, tl_)
        rd = td.rdot_local(tau, r)
        S[(rk, h)] = (t, r, tau, rd, np.where(np.abs(odd) <= OS, rd, np.nan))             # speed kept where |odd| <= OS: the mean carries up to |odd| of the mode, speed up to 1.15 |odd|
T_END = max(S[(2, h)][0][-1] for h in hs)
print("t     " + "  ".join(f"r_th({rk}, h={h:g})  dr/dtau({rk}, h={h:g})" for h in hs for rk in (1, 2)))
for tt in (30.0, 34.0, 36.0, 38.0, 40.0, 45.0, 50.0, 55.0):
    row = []
    for h in hs:
        for rk in (1, 2):
            t, r, tau, rd, rds = S[(rk, h)]
            if t[0] <= tt <= t[-1]:
                m = np.isfinite(rd)
                row.append(f"{np.interp(tt, t, r):.7f}  {np.interp(tt, t[m], rd[m]):+.4e}")
            else:
                row.append("         nan          nan")
    print(f"{tt:5.1f} " + "  ".join(row))

svg = dg.Svg(760)
X0, PW, PH = 86, 600, 170
XR = (30, 58)


def panel(y, title, sub, yr, ylab, yfmt):
    y = dg.caption(svg, 16, y, title, sub)
    xm, ym = dg.axes(svg, X0, y, PW, PH, XR, yr, "time t = (x+ + x-)/sqrt(2) (a)", ylab, xfmt=lambda v: f"{v:g}", yfmt=yfmt)
    return xm, ym


def pline(xm, ym, xs, ys, color, dash=None, width=1.6, lo=-1e9, hi=1e9):
    m = np.isfinite(ys) & (ys >= lo) & (ys <= hi)
    if m.sum() < 2:
        return
    pts = " ".join(f"{xm(a):.1f},{ym(b_):.1f}" for a, b_ in zip(xs[m], ys[m]))
    svg.add('<polyline fill="none" stroke="' + color + '" stroke-width="' + str(width) + '"' + (f' stroke-dasharray="{dash}"' if dash else "") + ' points="' + pts + '"/>')


y = 28
r_lo, r_hi = 1.0185, 1.0605
xm, ym = panel(y, "The tuned member's throat radius, restarted at t = 18 and again at t = 34",
               f"D = 4, B = 0.1, a = 1; grid arm. Dashed: #284's pair (corner t = 18); solid: the second restart (corner t = 34). Read where |odd| <= {OM:g}.",
               (r_lo, r_hi), "throat radius r_th (a)", lambda v: f"{v:.3f}")
for h in hs:
    t, r, tau, rd, rds = S[(1, h)]
    pline(xm, ym, t[::9], r[::9], cols[h], dash="5 4", width=1.3)
    t, r, tau, rd, rds = S[(2, h)]
    pline(xm, ym, t[::9], r[::9], cols[h])
dg.legend(svg, X0 + PW, y - 6, [(f"h = {h:g}", cols[h]) for h in hs])
e1 = D[hs[-1]][ARM]["r1"]["loc"]
end1 = r1.valid_end(e1["t"], e1["odd"], e1["r"], OM, 20.0)
svg.line(xm(end1), ym(r_hi), xm(end1), ym(r_lo), dg.SERIES[-1], 1)
svg.text(xm(end1) + 4, ym(r_lo) - 6, f"first pair ends, t = {end1:.1f}", size=11)
svg.line(xm(34.0), ym(r_hi), xm(34.0), ym(r_lo), dg.SERIES[-1], 1)
svg.text(xm(34.0) + 4, ym(r_hi) + 12, "corner 2, t = 34", size=11)
y1 = y + PH + 100
vlo, vhi = 1.40e-3, 1.62e-3
xm2, ym2 = panel(y1, "Speed of the throat radius", f"dr_th/dtau of the pair's mean (#255's local slope, half window 0.5 in tau), read where |odd| <= {OS:g} (the mean may carry the mode up to |odd|: speed up to 1.15 |odd|)",
                 (vlo, vhi), "dr_th/dtau", lambda v: f"{v * 1e3:.2f}e-3")
for h in hs:
    for rk, dash, w in ((1, "5 4", 1.3), (2, None, 1.6)):
        t, r, tau, rd, rds = S[(rk, h)]
        pline(xm2, ym2, t, rds, cols[h], dash=dash, width=w, lo=vlo, hi=vhi)
y2 = y1 + PH + 100
dlo, dhi = -2.0e-5, 2.0e-5
xm3, ym3 = panel(y2, "The second restart against the first (the issue's test)", "r_th(second) - r_th(first), same h, same slices; the bar is +/-1e-5 for t <= 36; beyond it the removed mode alpha* odd_1(t)",
                 (dlo, dhi), "r_th(second) - r_th(first)", lambda v: f"{v:+.0e}")
for yy in (-1e-5, 1e-5):
    svg.line(X0, ym3(yy), X0 + PW, ym3(yy), dg.SERIES[-1], 1)
svg.line(xm3(36.0), ym3(dhi), xm3(36.0), ym3(dlo), dg.SERIES[-1], 1)
for h in hs:
    t1, d = rs.common_diff(D[h][ARM]["r1"]["loc"], D[h][ARM]["r1"]["meta"]["i1"] + D[h][ARM]["r1"]["meta"]["j1"], D[h][ARM]["loc"], D[h][ARM]["meta"]["s1"], 34.5, 44.0)
    pline(xm3, ym3, t1, d, cols[h], lo=dlo, hi=dhi)
    print(f"h = {h:g}: r_th(second) - r_th(first) at t = 36: {np.interp(36.0, t1, d):+.2e}, at t = 40: {np.interp(40.0, t1, d) if t1[-1] >= 40 else float('nan'):+.2e}, max |d| for t <= 36: {np.abs(d[t1 <= 36]).max():.2e}")
y3 = y2 + PH + 100
if len(hs) == 2:
    hdlo, hdhi = -4e-5, 4e-5
    xm4, ym4 = panel(y3, "The h-difference", f"r_th(h = {hs[0]:g}) - r_th(h = {hs[1]:g}) at the same t (grid arm); dashed: the first restart (its pair ends at t = 41), solid: the second restart", (hdlo, hdhi), "r_th difference between the h", lambda v: f"{v:+.0e}")
    for rk, dash, w in ((1, "5 4", 1.3), (2, None, 1.6)):
        ta, ra_, _, _, _ = S[(rk, hs[0])]
        tb, rb_, _, _, _ = S[(rk, hs[1])]
        lo_t = max(ta[0], tb[0])
        m = (ta >= lo_t) & (ta <= tb[-1])
        pline(xm4, ym4, ta[m], ra_[m] - np.interp(ta[m], tb, rb_), dg.SERIES[2], dash=dash, width=w, lo=hdlo, hi=hdhi)
    y3 += PH + 100
try:
    commit = subprocess.check_output(["git", "-C", os.path.expanduser("~/Source/negative-mass-i388"), "log", "-1", "--format=%h", "--", "notes/wormhole_evolution/settled_mass_restart2.py"], text=True).strip()
except (subprocess.SubprocessError, OSError):
    commit = "?"
height = dg.footnote(svg, [f"settled_mass_restart2.py at negative-mass {commit}", "settled_mass_restart.py (#284)"], dg.host_specs(),
                     [f"r_th read at |odd| <= {OM:g}, speed at |odd| <= {OS:g}", "grid arm (r = mean + A Q); the resolve arm is in the output", "the Mac was under load from other jobs during the runs (timings are not comparable)"], y3, repo_url="https://github.com/nmoinvaz/negative-mass")
open(out, "w").write(svg.finish(height))
print("wrote", out)
