#!/usr/bin/env python3
"""graph.svg of I336-dh170: the growth coefficients of the planted Y_inf and Y_b against #262's closed forms, and their errors against h.

    python3 graph.py [graph_data.json] [graph.svg] [commit]

graph_data.json comes from `planted_yinf.py dump DIR --cache=...` (notes/black_universe of nmoinvaz/negative-mass). Standard library only; drawing primitives from the vendored data_graphs.py.
"""
import json
import math
import os
import sys

import data_graphs as dg

HERE = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "graph_data.json")
dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "graph.svg")
commit = sys.argv[3] if len(sys.argv) > 3 else "wip/i336-planted-yinf"
D = json.load(open(src))
CI, CB = dg.SERIES[0], dg.SERIES[1]
SH = ("circle", "square", "diamond")

W = 940
svg = dg.Svg(W)
svg.text(16, 24, "Planted Y_inf and Y_b through the solver of #322: late growth at fixed rho", size=15, fill=dg.INK, weight="bold")

# left panel: a against the closed forms
lx, ly, lw, lh = 76, 96, 330, 250
dg.caption(svg, 16, 50, "growth coefficient a of Y_rem / R = a V + b + d / V", "lines: closed forms of #262; markers: evolved data, Richardson of h = 0.000625, 0.0003125")
xm, ym = dg.axes(svg, lx, ly, lw, lh, (-0.5, 1.5), (-0.8, 0.8), "rho (markers: Pi = -0.1, 0.5, 1)", "a / c2 (Y_inf), a / amp (Y_b)", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
cr, cj = D["curve"]["rho"], D["curve"]["J"]
for color, sgn in ((CI, -1.0 / D["I0"]), (CB, 1.0)):
    pts = " ".join(f"{xm(r):.1f},{ym(sgn * j):.1f}" for r, j in zip(cr, cj))
    svg.add(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"/>')
for kind, color, shape in (("inf", CI, "circle"), ("b", CB, "square")):
    for row in D["items"][kind]["rows"]:
        dg.marker(svg, shape, xm(row["rho"]), ym(row["value"]), color,
                  f"{kind} Pi {row['pi']:g}: a = {row['value']:+.6f}, closed form {row['pred']:+.6f}, difference {row['value'] - row['pred']:+.1e}")
dg.legend(svg, lx + lw, ly - 8, [("Y_inf: a / c2 = -J / I0", CI), ("Y_b: a / amp = J", CB)])
r0 = D["items"]["inf"]["rows"][0]
dg.callout(svg, xm(r0["rho"]), ym(r0["value"]), "Pi = -0.1 (interior)", dx=34, dy=-34)

# right panel: error against h
rx, ry, rw, rh = 560, 96, 300, 250
dg.caption(svg, 500, 50, "error of the raw reading against h", "|a / c2 - Q_pred| (Y_inf), |a / amp - J| (Y_b), no Richardson")
hs = D["h"]
allerr = [e for kind in ("inf", "b") for row in D["items"][kind]["rows"] for e in row["err_h"] if e > 0]
lo = 10 ** math.floor(math.log10(min(allerr)) - 0.3)
xm2, ym2 = dg.axes(svg, rx, ry, rw, rh, (hs[-1] * 0.8, hs[0] * 1.25, "log"), (lo, 1e-1, "log"), "grid spacing h", "error of a", xfmt=lambda v: f"{v:.1g}" if round(v / 10 ** math.floor(math.log10(v))) in (1, 3, 6) else "", yfmt=lambda v: f"{v:.0e}")
for kind, color in (("inf", CI), ("b", CB)):
    for row, shape in zip(D["items"][kind]["rows"], SH):
        pts = [(xm2(h), ym2(e)) for h, e in zip(hs, row["err_h"]) if e > 0]
        svg.add(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{color}" stroke-width="1.5"/>')
        for h, e in zip(hs, row["err_h"]):
            dg.marker(svg, shape, xm2(h), ym2(e), color, f"{kind} Pi {row['pi']:g} h = {h:g}: error {e:.3e}")
g0 = D["items"]["inf"]["rows"][0]["err_h"][0] / 3
guide = [(xm2(h), ym2(g0 * (h / hs[0]) ** 2)) for h in (hs[0], hs[-1])]
svg.add(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in guide)}" fill="none" stroke="{dg.INK_SOFT}" stroke-width="1" stroke-dasharray="4 3"/>')
svg.text(xm2(hs[2]) + 10, ym2(g0 * (hs[2] / hs[0]) ** 2) + 20, "dashed: slope 2", size=11, fill=dg.INK_SOFT)
dg.better_hint(svg, rx, ry, rw, rh, "right", label="smaller", reverse=True)
dg.legend(svg, rx + rw, ry - 8, [("Y_inf", CI), ("Y_b", CB)])
svg.text(rx, ry + rh + 52, "circle Pi = -0.1, square Pi = 0.5, diamond Pi = 1", size=10)

body = ly + lh + 70
specs = dg.host_specs()
H = dg.footnote(svg, [f"planted_yinf.py {commit}", "remainder.py of #322 (read-only import)", f"I0 = {D['I0']:.13f}", f"amp = {D['amp']:g}"], specs, [], body, repo_url="https://github.com/nmoinvaz/negative-mass")
open(dst, "w").write(svg.finish(H))

print("| item | Pi | rho | value | closed form | difference | pair change | errors at h = " + ", ".join(f"{h:g}" for h in hs) + " |")
print("|---|---|---|---|---|---|---|---|")
for kind in ("inf", "b"):
    for row in D["items"][kind]["rows"]:
        print(f"| {kind} | {row['pi']:g} | {row['rho']:+.4f} | {row['value']:+.6f} | {row['pred']:+.6f} | {row['value'] - row['pred']:+.2e} | {row['value'] - row['pair']:+.2e} | " + ", ".join(f"{e:.2e}" for e in row["err_h"]) + " |")
print(f"wrote {dst}")
