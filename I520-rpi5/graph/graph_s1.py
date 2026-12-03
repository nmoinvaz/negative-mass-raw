#!/usr/bin/env python3
"""#520: the l = 2 zero s1 of the compact phantom star against alpha_0: Im s with the branch height 1 - w, Re s through its sign change, and the path of kappa = a + i b in the kappa plane.

    python3 graph_s1.py [--i517=../runs/down_s1_I517.json] [--track=../runs/real_track.json] [--refine=../runs/refine_track.json] [--out=s1_vs_alpha.svg]

kappa is k- = sqrt(1 + (s + i w)^2) continued from Re s > 0 (principal where Re s > 0, minus the principal value where Re s < 0 and Im s > 1 - w): Re s ~ a b and Im s - (1 - w) ~ (b^2 - a^2) / 2
near the branch point, so the sign change of Re s is the crossing of the cut Re kappa = 0.  The stars of #517 (alpha_0 >= 1.0175), of the frozen ray-D track and of the projected-D refinement
(which replaces the frozen track at the same alpha_0) are drawn; rejected attempts are counted in the footnote.  Prints the plotted numbers as a table.  Standard library only.
"""
import cmath
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data_graphs import (INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, footnote, host_specs, legend, marker)  # noqa: E402

args = dict(a.split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
P = lambda k, d: args.get(k, os.path.join(HERE, "..", "runs", d))        # noqa: E731
out = args.get("--out", os.path.join(HERE, "s1_vs_alpha.svg"))
PHYS, CONT = SERIES[0], SERIES[2]
RE_LO = 1.0118                                                          # panel 2 shows the stars from here up; the lower ones are in the table


def load(path):
    d = json.load(open(path))
    return {round(r["alpha"], 4): r for r in d["stars"] if r["ok"]}, d


s517, _ = load(P("--i517", "down_s1_I517.json"))
sreal, dreal = load(P("--track", "real_track.json"))
sref, dref = load(P("--refine", "refine_track.json"))
rows = {}
for src, tab in (("#517", s517), ("#520 frozen D", sreal), ("#520 projected D", sref)):          # later overrides earlier at the same alpha_0
    for al, r in tab.items():
        s, w = complex(*r["s"]), r["ident"]["w"]
        km = cmath.sqrt(1 + (s + 1j * w) ** 2)
        if s.real < 0 and s.imag > 1 - w:
            km = -km
        rows[al] = dict(alpha=al, re=s.real, im=s.imag, w=w, a=km.real, b=km.imag, src=src)
allr = sorted(rows.values(), key=lambda r: r["alpha"])
nrej = sum(1 for d in (dreal, dref) for a in d["attempts"] if not a["ok"])
cross_im = next(r for r in sorted(allr, key=lambda r: -r["alpha"]) if r["im"] >= 1 - r["w"] and r["alpha"] <= 1.0175)
pos = min((r for r in allr if r["re"] > 0), key=lambda r: r["alpha"])                           # lowest alpha_0 with Re s > 0
neg = max((r for r in allr if r["re"] < 0), key=lambda r: r["alpha"])                           # highest alpha_0 with Re s < 0

print(f"{'alpha_0':>8} {'Re s':>13} {'Im s':>12} {'1 - w':>9} {'Im/(1-w)':>9} {'kappa a':>11} {'kappa b':>9}  source")
for r in sorted(allr, key=lambda r: -r["alpha"]):
    print(f"{r['alpha']:8.4f} {r['re']:13.5e} {r['im']:12.8f} {1 - r['w']:9.6f} {r['im'] / (1 - r['w']):9.4f} {r['a']:11.4e} {r['b']:9.5f}  {r['src']}")
print(f"Re s > 0 at alpha_0 = {pos['alpha']:.4f} (lowest), Re s < 0 at {neg['alpha']:.4f} (highest): the sign change is in [{neg['alpha']:.4f}, {pos['alpha']:.4f}]")

W, M = 820, dict(l=76, r=100)
svg = Svg(W)
alo, ahi = min(r["alpha"] for r in allr) - 0.0012, max(r["alpha"] for r in allr) + 0.002
x, w = M["l"], W - M["l"] - M["r"]
sheet = lambda r: PHYS if r["re"] > 0 else CONT                         # noqa: E731
shape = lambda r: "square" if r["src"] == "#517" else "circle"          # noqa: E731
tip = lambda r: (f"{r['src']}: alpha_0 {r['alpha']:.4f}, s = {r['re']:.4e} + {r['im']:.8f}i, 1 - w {1 - r['w']:.5f}, kappa = {r['a']:.4e} + {r['b']:.5f}i")   # noqa: E731

y0 = 18
svg.text(x, y0 + 12, "The growing zero s1 leaves the physical sheet through the cut, above the branch point", size=13, fill=INK, weight="bold")
svg.text(x, y0 + 28, "circles #520, squares #517; blue Re s > 0 (physical sheet), green Re s < 0 (continued past the cut); arrow: direction of the continuation", size=10)
# panel 1: Im s
py, h = y0 + 46, 220
imax = max(max(r["im"] for r in allr), max(1 - r["w"] for r in allr)) * 1.06
xm, ym = axes(svg, x, py, w, h, (alo, ahi), (0.0, imax), "alpha_0", "Im s", xfmt=lambda v: f"{v:.3f}", yfmt=lambda v: f"{v:.2f}")
svg.add(f'<polyline points="{" ".join(f"{xm(r["alpha"]):.1f},{ym(1 - r["w"]):.1f}" for r in allr)}" fill="none" stroke="{SERIES[1]}" stroke-width="2"/>')
for r in allr:
    marker(svg, shape(r), xm(r["alpha"]), ym(r["im"]), sheet(r), tip(r))
callout(svg, xm(cross_im["alpha"]), ym(cross_im["im"]), f"Im s = 1 - w at {cross_im['alpha']:.4f}", dx=40, dy=60)
better_hint(svg, x, py, w, h, "axis", label="followed down", reverse=True)
legend(svg, x + w, py - 6, [("Re s > 0", PHYS), ("Re s < 0", CONT), ("1 - w", SERIES[1])])
# panel 2: Re s
py2, h2 = py + h + 66, 140
rr = [r for r in allr if r["alpha"] >= RE_LO - 1e-9]
lo, hi_ = min(r["re"] for r in rr) * 1e4 * 1.15, max(r["re"] for r in rr) * 1e4 * 1.6
xm2, ym2 = axes(svg, x, py2, w, h2, (alo, ahi), (lo, hi_), "alpha_0", "Re s (x 1e-4)", xfmt=lambda v: f"{v:.3f}", yfmt=lambda v: f"{v:.0f}")
svg.line(x, ym2(0.0), x + w, ym2(0.0), INK_SOFT)
for r in rr:
    marker(svg, shape(r), xm2(r["alpha"]), ym2(r["re"] * 1e4), sheet(r), tip(r))
mid = 0.5 * (pos["alpha"] + neg["alpha"])
callout(svg, xm2(mid), ym2(0.0), f"Re s = 0 between {neg['alpha']:.4f} and {pos['alpha']:.4f}", dx=60, dy=30)
svg.text(x + w, py2 + h2 + 46, f"stars below {RE_LO:.4f} (Re s down to {min(r['re'] for r in allr) * 1e4:.0f}e-4) are in the table, not drawn", size=10, anchor="end")
better_hint(svg, x, py2, w, h2, "axis", label="followed down", reverse=True)
# panel 3: kappa plane
py3, h3 = py2 + h2 + 90, 230
amin, amax = min(r["a"] for r in allr), max(r["a"] for r in allr)
bmin, bmax = min(r["b"] for r in allr), max(r["b"] for r in allr)
xm3, ym3 = axes(svg, x, py3, w, h3, (amin - 0.04, amax + 0.04), (min(0.0, bmin) - 0.02, bmax + 0.04), "Re kappa (a)", "Im kappa (b)", xfmt=lambda v: f"{v:.2f}", yfmt=lambda v: f"{v:.2f}")
svg.line(xm3(0.0), py3, xm3(0.0), py3 + h3, INK_SOFT, 1.5)
svg.text(xm3(0.0) + 5, py3 + 12, "the cut: Re kappa = 0 (Re s = 0, Im s >= 1 - w)", size=10)
svg.add(f'<polyline points="{" ".join(f"{xm3(r["a"]):.1f},{ym3(r["b"]):.1f}" for r in allr)}" fill="none" stroke="{INK_SOFT}" stroke-width="1"/>')
for r in allr:
    marker(svg, shape(r), xm3(r["a"]), ym3(r["b"]), sheet(r), tip(r))
callout(svg, xm3(pos["a"]), ym3(pos["b"]), f"{pos['alpha']:.4f}", dx=44, dy=-24)
callout(svg, xm3(neg["a"]), ym3(neg["b"]), f"{neg['alpha']:.4f}", dx=-40, dy=24)
warn = [f"{nrej} rejected attempt(s) of the #520 tracks are not drawn"] if nrej else []
height = footnote(svg, ["#520 compact_polar_branch520.py track (frozen ray D, theta 0.6) and compact_polar_branch520_proj.py track (projected ray D) from runs/", "#517 down_s1_I517.json"],
                  host_specs(), warn, py3 + h3 + 50, repo_url="https://github.com/nmoinvaz/negative-mass-raw")
open(out, "w").write(svg.finish(height))
print("wrote", out, f"({len(allr)} stars)")
