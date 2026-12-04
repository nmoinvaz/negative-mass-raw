#!/usr/bin/env python3
"""#539: how much of the observed moment bias each predictor accounts for, per box.

    python3 graph_ratios539.py [--out=ratios539.svg]

Plots |Delta| / obs for P-B (q = Re G), P-N (q = Re G - lg) and P-X (q = Re G - lg + Itil) on the eleven boxes of runs/real539y_none.json, on a log axis.
Ratio 1 is the observed bias.  The two count-1 and count-0 conventions of obs are the ones of the run (obs = M - z0, or M).  Prints the plotted numbers.
Standard library only.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data_graphs import (INK, INK_SOFT, SERIES, Svg, axes, footnote, host_specs, legend, marker)  # noqa: E402

args = dict(a.split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
out = args.get("--out", os.path.join(HERE, "ratios539.svg"))
boxes = json.load(open(os.path.join(HERE, "..", "runs", "real539y_none.json")))["boxes"]
print(f"{'box':18s} {'count':>5s} {'B':>8s} {'N':>8s} {'X':>8s}")
for b in boxes:
    print(f"{b['name']:18s} {int(round(b['wind'])):+5d} {b['ratioB']:8.2f} {b['ratioN']:8.3f} {b['ratioX']:8.3f}")

W, M = 820, dict(l=76, r=40)
svg = Svg(W)
x, w = M["l"], W - M["l"] - M["r"]
svg.text(x, 30, "Moment bias accounted for by each predictor, |Delta| / observed bias", size=13, fill=INK, weight="bold")
svg.text(x, 46, "ratio 1 = the observed bias; boxes of run 2 at alpha_0 = 1.01265 and the strips at 1.0125, 1.0122, 1.0119", size=10)
py, h = 70, 300
n = len(boxes)
xm, ym = axes(svg, x, py, w, h, (-0.5, n - 0.5), (0.5, 1000.0, "log"), "box", "|Delta| / observed bias", xfmt=lambda v: "", yfmt=lambda v: f"{v:g}")
svg.line(x, ym(1.0), x + w, ym(1.0), INK_SOFT)
for i, b in enumerate(boxes):
    lab = b["name"].replace("_a1.01265", "").replace("strip_a", "strip ")
    px = xm(i)
    svg.add(f'<text x="{px:.1f}" y="{py + h + 14}" font-size="10" fill="{INK_SOFT}" text-anchor="end" transform="rotate(-40 {px:.1f} {py + h + 14})">{lab} ({int(round(b["wind"])):+d})</text>')
    for key, col, shape, dx in (("ratioB", SERIES[1], "square", -9), ("ratioN", SERIES[2], "triangle", 0), ("ratioX", SERIES[0], "circle", 9)):
        marker(svg, shape, px + dx, ym(b[key]), col, f"{b['name']}: {key[-1]} {b[key]:.4g}")
legend(svg, x + w, py - 6, [("P-X", SERIES[0]), ("P-N", SERIES[2]), ("P-B", SERIES[1])])
height = footnote(svg, ["compact_polar_moment539.py real --px --quad comp, runs/real539y_none.json", "box labels carry the winding count"], host_specs(), [], py + h + 90,
                  repo_url="https://github.com/nmoinvaz/negative-mass-raw")
open(out, "w").write(svg.finish(height))
print("wrote", out)
