#!/usr/bin/env python3
"""Figure of #341: the settled-mass residuals against delta, with and without the pair's first-order mode projected out.

usage: python3 graph_projected.py [RAW] [OUT.svg]    RAW = negative-mass-raw/I341-mac (default: this script's parent), OUT default RAW/projected.svg
Reads RAW/record/projected_data.json, written by `settled_mass_projected.py analyze --raw=RAW/record` (the numbers are the script's, not recomputed here).
The graph primitives are data_graphs.py beside this script (the arriba graph-data skill's, unchanged)."""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(HERE)
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(RAW, "projected.svg")
CODE = os.path.expanduser("~/Source/negative-mass-i341/notes/wormhole_evolution")
sys.path.insert(0, HERE)
import data_graphs as dg                  # noqa: E402

D = json.load(open(os.path.join(RAW, "record", "projected_data.json")))
names, delta = D["names"], D["delta"]
ins_u, ins_p = D["ins_u"], D["ins_p"]
SC285 = 96.0                                     # #285: roundoff scatter of e12's P4 residual, 1e-6 (h = 0.005)
BAR = 60.0
dn = [n for n in names if n in delta]
dn.sort(key=lambda n: -delta[n])

print("in-sample error of the fifteen's refit at eps = 1e-2 (REF-V3, x1e-6): delta, unprojected, projected")
for n in dn:
    j = names.index(n)
    print(f"{n:6s} {delta[n]:.0e} {1e6 * ins_u[j]:+8.1f} {1e6 * ins_p[j]:+8.1f}")
lo = D["lo"]
for k in sorted(lo):
    print(f"leave the delta route out, eps = {k} (x1e-6): " + ", ".join(f"{n} {1e6 * a:+.1f} -> {1e6 * b:+.1f}" for n, a, b in zip(lo[k]["names"], lo[k]["unprojected"], lo[k]["projected"])))

svg = dg.Svg(760)
X0, PW, PH = 86, 600, 220
LIM = 160.0
xr = (4e-13, 2.5e-7, "log")
xf = lambda v: f"{v:.0e}".replace("e-0", "e-")       # noqa: E731
yf = lambda v: f"{v:+.0f}"                           # noqa: E731
edge = lambda v, lim: max(-0.96 * lim, min(0.96 * lim, v))      # noqa: E731  an off-scale value is drawn at the edge and labeled

# --- panel 1: in-sample errors
y = dg.caption(svg, 16, 28, "In-sample error of the fifteen's refit against delta, with and without e11 and e12's first-order mode projected out",
               f"eps = 1e-2, REF-V3, h = 0.005; m1(e11) {D['m1']['e11']:+.4f}, m1(e12) {D['m1']['e12']:+.4f}; dotted: the bar +-{BAR:.0f}e-6 on e12")
xm, ym = dg.axes(svg, X0, y, PW, PH, xr, (-LIM, LIM), "delta of the pair", "M - predicted (1e-6)", xfmt=xf, yfmt=yf)
for v in (-BAR, BAR):
    svg.add(f'<line x1="{X0}" y1="{ym(v):.1f}" x2="{X0 + PW}" y2="{ym(v):.1f}" stroke="{dg.SERIES[-1]}" stroke-width="1" stroke-dasharray="2 4"/>')
svg.line(X0, ym(0.0), X0 + PW, ym(0.0), dg.SERIES[-1], 1.5)
pu = [(xm(delta[n]), ym(edge(1e6 * ins_u[names.index(n)], LIM))) for n in dn]
pp = [(xm(delta[n]), ym(1e6 * ins_p[names.index(n)])) for n in dn]
for n, (px, py) in zip(dn, pu):
    dg.marker(svg, "circle", px - 5, py, dg.SERIES[0], f"{n} (delta {delta[n]:.0e}), unprojected: {1e6 * ins_u[names.index(n)]:+.1f}e-6")
for n, (px, py) in zip(dn, pp):
    dg.marker(svg, "diamond", px + 5, py, dg.SERIES[1], f"{n} (delta {delta[n]:.0e}), projected: {1e6 * ins_p[names.index(n)]:+.1f}e-6")
j12 = names.index("e12")
dg.callout(svg, xm(delta["e12"]) - 5, ym(edge(1e6 * ins_u[j12], LIM)), f"e12: {1e6 * ins_u[j12]:+.0f} (off scale)", dx=80, dy=14)
dg.callout(svg, xm(delta["e12"]) + 5, ym(1e6 * ins_p[j12]), f"e12 projected: {1e6 * ins_p[j12]:+.0f}", dx=60, dy=30)
dg.legend(svg, X0 + PW, y - 10, [("unprojected", dg.SERIES[0]), ("projected", dg.SERIES[1])])

# --- panel 2: leave the delta route out
y2 = y + PH + 70
k2 = "0.01" if "0.01" in lo else sorted(lo)[-1]
k1 = "0.001" if "0.001" in lo else sorted(lo)[0]
y = dg.caption(svg, 16, y2, "The 19 outside the delta route predict the delta members: the miss against delta, with and without the projection",
               f"REF-V3; eps = {k1} (circles, diamonds) and {k2} (squares, triangles); the vertical bar at e12: +-{SC285:.0f}e-6, #285's roundoff scatter of its P4 residual")
LIM2 = 200.0
xm2, ym2 = dg.axes(svg, X0, y, PW, PH, xr, (-LIM2, LIM2), "delta of the predicted member", "M - predicted (1e-6)", xfmt=xf, yfmt=yf)
for v in (-BAR, BAR):
    svg.add(f'<line x1="{X0}" y1="{ym2(v):.1f}" x2="{X0 + PW}" y2="{ym2(v):.1f}" stroke="{dg.SERIES[-1]}" stroke-width="1" stroke-dasharray="2 4"/>')
svg.line(X0, ym2(0.0), X0 + PW, ym2(0.0), dg.SERIES[-1], 1.5)
xe = xm2(1e-12) + 22
svg.line(xe, ym2(-SC285), xe, ym2(SC285), dg.SERIES[-1], 2)
for k, shapes in ((k1, ("circle", "diamond")), (k2, ("square", "triangle"))):
    for n, a, b in zip(lo[k]["names"], lo[k]["unprojected"], lo[k]["projected"]):
        off = 0 if k == k1 else 10
        dg.marker(svg, shapes[0], xm2(delta[n]) - 10 + off, ym2(edge(1e6 * a, LIM2)), dg.SERIES[0], f"{n}, eps {k}, unprojected: {1e6 * a:+.1f}e-6")
        dg.marker(svg, shapes[1], xm2(delta[n]) + 0 + off, ym2(edge(1e6 * b, LIM2)), dg.SERIES[1], f"{n}, eps {k}, projected: {1e6 * b:+.1f}e-6")
        if abs(1e6 * a) > LIM2:
            dg.callout(svg, xm2(delta[n]) - 10 + off, ym2(edge(1e6 * a, LIM2)), f"{n}, eps {k}: {1e6 * a:+.0f} (off scale)", dx=90, dy=14)
dg.legend(svg, X0 + PW, y - 10, [("unprojected", dg.SERIES[0]), ("projected", dg.SERIES[1])])

try:
    commit = subprocess.check_output(["git", "-C", CODE, "rev-parse", "--short", "HEAD"], text=True).strip()
except (subprocess.SubprocessError, OSError):
    commit = "?"
height = dg.footnote(svg, [f"settled_mass_projected.py at negative-mass {commit}", "m1 from #340's crossing-time measurement", "fit: #296's P4, M_0 = 0.223086, V3"], dg.host_specs(),
                     ["the points at delta = 1e-12 are at the roundoff floor of the pair (#285)"], y + PH + 36, repo_url="https://github.com/nmoinvaz/negative-mass")
open(OUT, "w").write(svg.finish(height))
print("wrote", OUT)
