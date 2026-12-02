#!/usr/bin/env python3
"""#520: the l = 2 zero s1 of the compact phantom star against alpha_0, and the branch point of k- at Im s = 1 - w.

    python3 graph_s1.py [--track=../runs/real_track.json] [--i517=../runs/down_s1_I517.json] [--out=s1_vs_alpha.svg]

Prints the plotted numbers as a table. Uses the accepted stars of both tracks; rejected attempts are counted in the footnote.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data_graphs import (INK, SERIES, Svg, axes, better_hint, callout, footnote, host_specs, legend, marker)  # noqa: E402

args = dict(a.split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
track = args.get("--track", os.path.join(HERE, "..", "runs", "real_track.json"))
i517 = args.get("--i517", os.path.join(HERE, "..", "runs", "down_s1_I517.json"))
out = args.get("--out", os.path.join(HERE, "s1_vs_alpha.svg"))


def load(path):
    d = json.load(open(path))
    rows = [dict(alpha=r["alpha"], re=r["s"][0], im=r["s"][1], w=r["ident"]["w"], cls=r.get("class")) for r in d["stars"] if r["ok"]]
    return sorted(rows, key=lambda r: r["alpha"]), d


old, _ = load(i517)
new, dnew = load(track)
nrej = sum(1 for a in dnew["attempts"] if not a["ok"])
below = {r["alpha"] for r in new}
old = [r for r in old if r["alpha"] not in below]                      # the anchor star 1.0175 is in both
allr = sorted(old + new, key=lambda r: r["alpha"])
cross = next((r for r in sorted(new, key=lambda r: -r["alpha"]) if r["im"] >= 1 - r["w"]), None)

print(f"{'alpha_0':>10} {'Re s':>14} {'Im s':>14} {'1 - w':>9} {'Im/(1-w)':>9}  source")
for r in sorted(allr, key=lambda r: -r["alpha"]):
    src = "#520" if r["alpha"] in below else "#517"
    print(f"{r['alpha']:10.6f} {r['re']:14.6e} {r['im']:14.10f} {1 - r['w']:9.5f} {r['im'] / (1 - r['w']):9.4f}  {src}")

W, M = 820, dict(l=70, r=100, t=60)
svg = Svg(W)
alo, ahi = min(r["alpha"] for r in allr) - 0.002, max(r["alpha"] for r in allr) + 0.002
imax = max(max(r["im"] for r in allr), max(1 - r["w"] for r in allr))
panels = [("Im s1 and the branch point 1 - w", "Im s", (0.0, imax * 1.08)),
          ("Re s1 (growth rate)", "Re s (x 1e-4)", None)]
y0 = 18
# panel 1
x, w, h = M["l"], W - M["l"] - M["r"], 250
svg.text(x, y0 + 12, "Im s of the growing zero s1 against alpha_0; the cut starts at Im s = 1 - w", size=13, fill=INK, weight="bold")
svg.text(x, y0 + 28, "arrow: direction of the continuation (toward the dilute star), not better or worse", size=10)
py = y0 + 44
xm, ym = axes(svg, x, py, w, h, (alo, ahi), panels[0][2], "alpha_0", "Im s", xfmt=lambda v: f"{v:.3f}", yfmt=lambda v: f"{v:.2f}")
pts = " ".join(f"{xm(r['alpha']):.1f},{ym(1 - r['w']):.1f}" for r in allr)
svg.add(f'<polyline points="{pts}" fill="none" stroke="{SERIES[1]}" stroke-width="2"/>')
for r in old:
    marker(svg, "square", xm(r["alpha"]), ym(r["im"]), SERIES[-1], f"#517: alpha_0 {r['alpha']:.4f}, s = {r['re']:.4e} + {r['im']:.8f}i")
for r in new:
    marker(svg, "circle", xm(r["alpha"]), ym(r["im"]), SERIES[0], f"#520: alpha_0 {r['alpha']:.6f}, s = {r['re']:.4e} + {r['im']:.8f}i, 1 - w {1 - r['w']:.5f}")
if cross:
    callout(svg, xm(cross["alpha"]), ym(cross["im"]), f"Im s = 1 - w at {cross['alpha']:.4f}", dx=-30, dy=-40)
last = min(new, key=lambda r: r["alpha"])
callout(svg, xm(last["alpha"]), ym(last["im"]), f"last root {last['alpha']:.6f}", dx=28, dy=44)
better_hint(svg, x, py, w, h, "axis", label="followed down", reverse=True)
legend(svg, x + w, py - 6, [("s1, #520", SERIES[0]), ("1 - w", SERIES[1]), ("s1, #517", SERIES[-1])])
# panel 2
py2 = py + h + 70
h2 = 130
rmax = max(r["re"] for r in allr) * 1e4
rmin = min(r["re"] for r in allr) * 1e4
lo, hi = min(0.0, rmin * 1.1), rmax * 1.15
xm2, ym2 = axes(svg, x, py2, w, h2, (alo, ahi), (lo, hi), "alpha_0", "Re s (x 1e-4)", xfmt=lambda v: f"{v:.3f}", yfmt=lambda v: f"{v:.1f}")
for r in old:
    marker(svg, "square", xm2(r["alpha"]), ym2(r["re"] * 1e4), SERIES[-1], f"#517: alpha_0 {r['alpha']:.4f}, Re s {r['re']:.4e}")
for r in new:
    marker(svg, "circle", xm2(r["alpha"]), ym2(r["re"] * 1e4), SERIES[0], f"#520: alpha_0 {r['alpha']:.6f}, Re s {r['re']:.4e}")
better_hint(svg, x, py2, w, h2, "axis", label="followed down", reverse=True)
warn = [f"{nrej} rejected attempt(s) of the #520 track are not drawn"] if nrej else []
height = footnote(svg, ["#520 compact_polar_branch520.py track (ray D, theta 0.6)", "#517 down_s1_I517.json"], host_specs(), warn, py2 + h2 + 50,
                  repo_url="https://github.com/nmoinvaz/negative-mass-raw")
open(out, "w").write(svg.finish(height))
print("wrote", out, f"({len(new)} #520 stars, {len(old)} #517 stars)")
