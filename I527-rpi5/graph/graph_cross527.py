#!/usr/bin/env python3
"""#527: where s1 crosses the cut near alpha_0 = 1.01265, from the argument-principle boxes and the polished root.

    python3 graph_cross527.py [--out=cross527.svg]

Panel 1: Re s of s1 against alpha_0 (#520's stars and the root at 1.01265) with the strip 1e-6 <= Re s <= 1e-4 of the three strip boxes and their counts.
Panel 2: the localization boxes at 1.01265 in the s plane (Re s x 1e-4 against Im s): each box is labeled with its winding count, the root is marked.
Reads ../runs/hist527.json, ../runs/polish527.json (or ../runs/moment527.json when no root was polished), ../logs/*.log and #520's refine_track.json
(../../I520-rpi5/runs, read only).  Prints the plotted numbers as a table.  Standard library only.
"""
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data_graphs import (INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, footnote, host_specs, legend, marker)  # noqa: E402

args = dict(a.split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
out = args.get("--out", os.path.join(HERE, "cross527.svg"))
RUNS, LOGS = os.path.join(HERE, "..", "runs"), os.path.join(HERE, "..", "logs")
A0 = 1.01265
STRIPS = (1.0125, 1.0122, 1.0119)
STRIP_RE = (1e-6, 1e-4)


def winding(name):
    path = os.path.join(LOGS, name + ".log")
    m = re.search(r"winding = ([+-][0-9.]+)", open(path).read()) if os.path.exists(path) else None
    return None if m is None else round(float(m.group(1)))


# stars: #520's refinement (1.0131 ... 1.0119) and the root at 1.01265
ref = json.load(open(os.path.join(HERE, "..", "..", "I520-rpi5", "runs", "refine_track.json")))
stars = {round(r["alpha"], 5): complex(*r["s"]) for r in ref["stars"] if r["ok"] and 1.0118 < r["alpha"] < 1.0135}
pol = os.path.join(RUNS, "polish527.json")
mom = os.path.join(RUNS, "moment527.json")
root, root_src = None, None
if os.path.exists(pol):
    tr = json.load(open(pol))
    st = tr["stars"][0]
    if st.get("ok"):
        root, root_src = complex(*st["s"]), "polished root (secant from the moment, variants agree)" if tr["checks"][-1][1] else "polished root (variants do not agree)"
if root is None and os.path.exists(mom):
    best = min(((k, v) for k, v in json.load(open(mom)).items() if v["count"] == 1), key=lambda kv: (kv[1]["box"][1] - kv[1]["box"][0]) * (kv[1]["box"][3] - kv[1]["box"][2]))
    root, root_src = complex(*best[1]["moment"]), f"moment estimate of {best[0]}, not polished"
if root is not None:
    stars[A0] = root

# boxes of the localization tree under locR, with counts (moment527.json: every box the `moment` command read)
tree = {}
if os.path.exists(mom):
    for spec, r in json.load(open(mom)).items():
        if spec.startswith("locR"):
            tree[spec] = dict(name=spec, box=r["box"], count=r["count"])
print(f"{'alpha_0':>8} {'Re s':>13} {'Im s':>12}  source")
for al in sorted(stars, reverse=True):
    s = stars[al]
    print(f"{al:8.5f} {s.real:13.5e} {s.imag:12.8f}  {'#527 ' + root_src if al == A0 else '#520 projected D'}")
if root is not None and all(round(a, 5) in stars for a in (1.0125, 1.0128, 1.0131)):
    # descriptive plausibility only: neither is a check, an enclosure or an error bar
    xs3 = (1.0125, 1.0128, 1.0131)
    ys3 = [stars[round(a, 5)] for a in xs3]
    lag = sum(ys3[i] * __import__("math").prod((A0 - xs3[j]) / (xs3[i] - xs3[j]) for j in range(3) if j != i) for i in range(3))
    lin = ys3[0] + (ys3[1] - ys3[0]) * (A0 - xs3[0]) / (xs3[1] - xs3[0])
    print(f"quadratic through #520's 1.0125, 1.0128, 1.0131 at 1.01265: Re {lag.real:.4e} Im {lag.imag:.7f}; root minus it: Re {root.real - lag.real:+.2e} Im {root.imag - lag.imag:+.2e}")
    print(f"linear between #520's 1.0125 and 1.0128 at 1.01265:       Re {lin.real:.4e} Im {lin.imag:.7f}; root minus it: Re {root.real - lin.real:+.2e} Im {root.imag - lin.imag:+.2e}")
    a_x = A0 - root.real * (A0 - 1.0125) / (root.real - stars[1.0125].real)
    print(f"alpha_0 where the line through #520's 1.0125 and the root has Re s = 0: {a_x:.6f} (an estimator, not an enclosure; the bracket is (1.0125, 1.01265))")
print("strip boxes (Re s in [1e-6, 1e-4]):", ", ".join(f"{al}: count {winding(f'strip_a{al:.4f}')}" for al in STRIPS))
for b in sorted(tree.values(), key=lambda b: (len(b["name"]), b["name"])):
    print(f"box {b['name']:>12}: Re [{b['box'][0]:.4e}, {b['box'][1]:.4e}] Im [{b['box'][2]:.6f}, {b['box'][3]:.6f}] count {b['count']}")

W, M = 820, dict(l=76, r=100)
svg = Svg(W)
x, w = M["l"], W - M["l"] - M["r"]
y0 = 18
svg.text(x, y0 + 12, "s1 at alpha_0 = 1.01265: the zero sits at Re s > 0 and the strips below hold none", size=13, fill=INK, weight="bold")
svg.text(x, y0 + 28, "panel 1: Re s of s1 against alpha_0 (circles #520, diamond #527) and the strip 1e-6 <= Re s <= 1e-4 (bars, labeled with their count)", size=10)
svg.text(x, y0 + 42, "panel 2: argument-principle boxes at 1.01265 in the s plane, labeled with their name and count", size=10)
alo, ahi = 1.0117, 1.0133
py, h = y0 + 66, 220
rv = [s.real * 1e4 for s in stars.values()]
lo, hi_ = min(rv) * 1.1, max(rv) * 1.5
xm, ym = axes(svg, x, py, w, h, (alo, ahi), (lo, hi_), "alpha_0", "Re s (x 1e-4)", xfmt=lambda v: f"{v:.4f}", yfmt=lambda v: f"{v:.0f}")
svg.line(x, ym(0.0), x + w, ym(0.0), INK_SOFT)
for al in STRIPS:
    n = winding(f"strip_a{al:.4f}")
    svg.add(f'<rect x="{xm(al) - 6:.1f}" y="{ym(STRIP_RE[1] * 1e4):.1f}" width="12" height="{max(ym(STRIP_RE[0] * 1e4) - ym(STRIP_RE[1] * 1e4), 2):.1f}" fill="{SERIES[1]}" fill-opacity="0.8">'
            f'<title>strip box at alpha_0 {al}: Re s in [1e-6, 1e-4], winding count {n}</title></rect>')
    svg.text(xm(al), ym(STRIP_RE[1] * 1e4) - 6, f"{n}", size=10, anchor="middle", fill=INK)
for al in sorted(stars):
    s = stars[al]
    new = abs(al - A0) < 1e-9
    marker(svg, "diamond" if new else "circle", xm(al), ym(s.real * 1e4), SERIES[0] if new else SERIES[2],
           f"alpha_0 {al:.5f}: s = {s.real:.4e} + {s.imag:.8f}i" + (f" ({root_src})" if new else " (#520)"))
if root is not None:
    callout(svg, xm(A0), ym(root.real * 1e4), f"Re s = {root.real * 1e4:+.2f}e-4 at 1.01265", dx=-70, dy=40)
better_hint(svg, x, py, w, h, "axis", label="followed down", reverse=True)
legend(svg, x + w, py - 6, [("#527 at 1.01265", SERIES[0]), ("#520", SERIES[2]), ("strip box (count)", SERIES[1])])

py2, h2 = py + h + 70, 230
xs = [b["box"][1] * 1e4 for b in tree.values()] or [20.0]
xm2, ym2 = axes(svg, x, py2, w, h2, (0.0, 20.5), (0.3180, 0.3240), "Re s (x 1e-4)", "Im s", xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.4f}")
for b in sorted(tree.values(), key=lambda b: -len(b["name"])):
    bx0, bx1, by0, by1 = b["box"]
    col = SERIES[0] if b["count"] == 1 else SERIES[2]
    svg.add(f'<rect x="{xm2(bx0 * 1e4):.1f}" y="{ym2(by1):.1f}" width="{xm2(bx1 * 1e4) - xm2(bx0 * 1e4):.1f}" height="{ym2(by0) - ym2(by1):.1f}" fill="none" stroke="{col}" stroke-width="1.5">'
            f'<title>{b["name"]}: Re [{bx0:.4e}, {bx1:.4e}], Im [{by0:.6f}, {by1:.6f}], count {b["count"]}</title></rect>')
    short = b["name"].split(":", 1)[1] or "locR"
    svg.text(xm2(bx1 * 1e4) - 4, ym2(0.5 * (by0 + by1)) + 4, f"{short}: {b['count']}", size=10, anchor="end", fill=INK)
if root is not None:
    marker(svg, "diamond", xm2(root.real * 1e4), ym2(root.imag), SERIES[0], f"{root_src}: {root.real:.4e} + {root.imag:.8f}i")
    callout(svg, xm2(root.real * 1e4), ym2(root.imag), "the zero", dx=50, dy=-36)
legend(svg, x + w, py2 - 6, [("box, count 1", SERIES[0]), ("box, count 0", SERIES[2])])
warn = [] if root_src and root_src.startswith("polished root (secant") else ["the root is not a polished root with agreeing variants"]
height = footnote(svg, ["compact_polar_cross527*.py boxes, moment, polish (projected ray D, theta 0.6)", "#520 refine_track.json"],
                  host_specs(), warn, py2 + h2 + 50, repo_url="https://github.com/nmoinvaz/negative-mass-raw")
open(out, "w").write(svg.finish(height))
print("wrote", out)
