#!/usr/bin/env python3
"""Figure of #298: family G's settled mass against the stall member's throat radius at departure, D = 5 and 6, and the member's throat radius along the stall.
usage: plot_settled_mass_delta_d56.py ROOTS PSTARDIR OUT.svg     (ROOTS = comma separated run roots, the first that holds a run is read; numbers from the same functions as `settled_mass_delta_d56.py analyze`)
The graph primitives are the vendored data_graphs.py (the arriba graph-data skill's), unchanged."""
import math
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.expanduser("~/Source/negative-mass-i298")
sys.path.insert(0, HERE)
sys.path.insert(0, WT + "/notes/wormhole_evolution")
import data_graphs as dg                  # noqa: E402
roots, pdir, out = sys.argv[1].split(","), sys.argv[2], sys.argv[3]
sys.argv = ["x"]
import settled_mass_delta_d56 as dd       # noqa: E402

D = dd.load_all(roots, pdir)
D = {k: d for k, d in D.items() if "err" not in d}
ES = dd.E_ALL[::-1]                       # 6 ... 11: coarse delta first
rows = {}
print("D  k  e   t_dep    r_th      gamma_1   M          M/r_th^(n-1)")
for n in dd.NS:
    for k in dd.KS:
        for e in ES:
            d = D[(n, k, e)]
            m = d["m3"]
            M = d["Q"]["plat1"]
            rows[(n, k, e)] = dict(t=m["t_dep"], r=m["r_th"], g=m["g1"], M=M, y=M / m["r_th"] ** (n - 1))
            r = rows[(n, k, e)]
            print(f"{n + 2}  {k}  {e:<3d} {r['t']:7.3f}  {r['r']:.6f}  {r['g']:.6f}  {r['M']:.6f}  {r['y']:.6f}")


def quad(n):
    xs = np.array([rows[(n, k, e)]["r"] ** (n - 1) for k in dd.KS for e in ES])
    Ms = np.array([rows[(n, k, e)]["M"] for k in dd.KS for e in ES])
    A = np.stack([np.ones_like(xs), xs, xs * xs], 1)
    c = np.linalg.lstsq(A, Ms, rcond=None)[0]
    return c, float(np.max(np.abs(A @ c - Ms)))


svg = dg.Svg(760)
X0, PW, PH = 86, 600, 170
y = 28
y = dg.caption(svg, 16, y, "Settled mass of family G against the member's throat radius at departure",
               "M_AH plateau at e^-f = 4.0e8 against r_th where the pair's unstable mode reaches 1e-3 of r_th; delta = 1e-6 (left) to 1e-11 (right); a = 1. Circles: h = 0.00177 (D = 5), 0.00125 (D = 6); diamonds: the next h.")
spec = {3: ((1.06, 1.30), (0.225, 0.325)), 4: ((1.25, 2.06), (0.50, 1.55))}
ytop = {}
for n in dd.NS:
    D_ = n + 2
    (xlo, xhi), (ylo, yhi) = spec[n]
    xm, ym = dg.axes(svg, X0, y, PW, PH, (xlo, xhi), (ylo, yhi), f"throat radius at departure r_th (a), D = {D_}", f"settled mass M_AH (a^{n - 1})", xfmt=lambda v: f"{v:.2f}", yfmt=lambda v: f"{v:.2f}")
    c, res = quad(n)
    rr = np.linspace(xlo + 0.02, xhi - 0.02, 80)
    svg.add('<polyline fill="none" stroke="' + dg.SERIES[0] + '" stroke-width="1.5" points="' + " ".join(f"{xm(a):.1f},{ym(c[0] + c[1] * a ** (n - 1) + c[2] * a ** (2 * (n - 1))):.1f}" for a in rr) + '"/>')
    r8 = rows[(n, 2, 8)]
    svg.add('<polyline fill="none" stroke="' + dg.SERIES[-1] + '" stroke-width="1.5" stroke-dasharray="5 4" points="' + " ".join(f"{xm(a):.1f},{ym(r8['y'] * a ** (n - 1)):.1f}" for a in rr if ylo < r8['y'] * a ** (n - 1) < yhi) + '"/>')
    for k, sh in ((1, "diamond"), (2, "circle")):
        for e in ES:
            r = rows[(n, k, e)]
            dg.marker(svg, sh, xm(r["r"]), ym(r["M"]), dg.SERIES[1], f"D = {D_}, h index {k}, delta = 1e-{e}: r_th = {r['r']:.5f}, M = {r['M']:.6f}, gamma_1 = {r['g']:.4f}, t_dep = {r['t']:.3f}")
    dg.legend(svg, X0 + PW, y - 10, [("measured", dg.SERIES[1]), (f"quadratic in r_th^{n - 1} (residual {res:.1e})", dg.SERIES[0]), (f"M proportional to r_th^{n - 1} (through 1e-8)", dg.SERIES[-1])])
    r11, r6 = rows[(n, 2, 11)], rows[(n, 2, 6)]
    dg.callout(svg, xm(r11["r"]), ym(r11["M"]), f"1e-11: M = {r11['M']:.3f}", dx=-110, dy=24)
    dg.callout(svg, xm(r6["r"]), ym(r6["M"]), f"1e-6: M = {r6['M']:.3f}", dx=24, dy=-26)
    y1 = y + PH + 84
    y = dg.caption(svg, 16, y1, "", "") if False else y1
    y = y + 0

# M / r_th^(n-1) against delta
y = dg.caption(svg, 16, y, "The mass per unit of the member's scale falls with delta", "M / r_th^(n-1) at departure, finest h; dashed: S's settled mass at delta = 1e-8 (the same quantity for the symmetric member, r_th = 1)")
Ms_ = {}
for n in dd.NS:
    s, _ = dd.series_s246(n, 2, 1e-8, fam="S") if hasattr(dd, "series_s246") else (None, None)
    Ms_[n] = dd.d56.summary_n(s, D[(n, 2, 8)]["h"], n)["plat1"] if s is not None else float("nan")
xm, ym = dg.axes(svg, X0, y, PW, PH, (5.5, 11.5), (0.0, 0.30), "distance from threshold delta = p*_h - A", "M / r_th^(n-1)", xfmt=lambda v: f"1e-{v:g}", yfmt=lambda v: f"{v:.2f}")
for n, col in zip(dd.NS, (dg.SERIES[0], dg.SERIES[1])):
    svg.line(X0, ym(Ms_[n]), X0 + PW, ym(Ms_[n]), col, 1, ) if hasattr(svg, "line") else None
    for k, sh in ((1, "diamond"), (2, "circle")):
        for e in ES:
            r = rows[(n, k, e)]
            dg.marker(svg, sh, xm(e), ym(r["y"]), col, f"D = {n + 2}, h index {k}, delta = 1e-{e}: M/r_th^{n - 1} = {r['y']:.5f}")
dg.legend(svg, X0 + PW, y - 10, [("D = 5", dg.SERIES[0]), ("D = 6", dg.SERIES[1])])
dg.callout(svg, xm(11), ym(rows[(4, 2, 11)]["y"]), f"D = 6, 1e-11: {rows[(4, 2, 11)]['y']:.3f}", dx=-130, dy=-30)
dg.callout(svg, xm(6), ym(rows[(4, 2, 6)]["y"]), f"D = 6, 1e-6: {rows[(4, 2, 6)]['y']:.3f}", dx=24, dy=-26)
y2 = y + PH + 84

# the member along the stall
y = dg.caption(svg, 16, y2, "The member along the stall is one curve in time", "throat radius of the pair's mean at delta = 1e-11 (finest h); dots: the departure (t_dep, r_th) of each delta; the pair's mean is the same curve for every delta (to 1e-7)")
xm3, ym3 = dg.axes(svg, X0, y, PW, PH, (6, 19), (1.0, 2.1), "time t = (x+ + x-)/sqrt(2) (a)", "throat radius r_th (a)", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.1f}")
for n, col in zip(dd.NS, (dg.SERIES[0], dg.SERIES[1])):
    t, tau, rr, odd = dd.mem.pair_arrays(D[(n, 2, 11)]["loc"])
    sel = (t >= 6.0) & (t <= 19.0) & (np.abs(odd) <= 1e-3 * rr)
    svg.add('<polyline fill="none" stroke="' + col + '" stroke-width="1.5" points="' + " ".join(f"{xm3(a):.1f},{ym3(b_):.1f}" for a, b_ in zip(t[sel][::40], rr[sel][::40])) + '"/>')
    for e in ES:
        r = rows[(n, 2, e)]
        dg.marker(svg, "circle", xm3(r["t"]), ym3(r["r"]), col, f"D = {n + 2}, delta = 1e-{e}: t_dep = {r['t']:.3f}, r_th = {r['r']:.5f}")
dg.legend(svg, X0 + PW, y - 10, [("D = 5", dg.SERIES[0]), ("D = 6", dg.SERIES[1])])
try:
    commit = subprocess.check_output(["git", "-C", WT, "rev-parse", "--short", "HEAD"], text=True).strip()
except (subprocess.SubprocessError, OSError):
    commit = "?"
height = dg.footnote(svg, [f"settled_mass_delta_d56.py at negative-mass {commit}", "chain: #41 via #246", "member: #225 via #266, #267"], dg.host_specs(),
                     ["the static member's fit residual is 3e-3 (D = 5) and 3e-2 (D = 6): the stall member drifts; r_th is read from the minimum of r, not from the fit",
                      "the two h agree on r_th to 1.5e-4 (D = 5) and 1.2e-3 (D = 6) relative"],
                     y + PH + 100, repo_url="https://github.com/nmoinvaz/negative-mass")
open(out, "w").write(svg.finish(height))
print("wrote", out)
