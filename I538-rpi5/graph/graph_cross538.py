#!/usr/bin/env python3
"""#538: s1 at alpha_0 = 1.012575, its side of the cut Re s = 0, and the boxes N and W that straddle the cut.

    python3 graph_cross538.py [--out=cross538.svg]

Panel 1: Re s of s1 against alpha_0 (history roots of #520 and #527, the root of this task, and the development root at 1.0126 when it was run).
Panel 2: the boxes N (|Re s| < 1e-6) and W (Re s in [-1.5e-4, 2.6e-4]) at alpha_0 = 1.012575 in the s plane, labeled with their count; the root is marked.
Reads ../runs/hist538.json, ../runs/real538.json, ../runs/final538.json, ../runs/dev_real_a1.0126.json (if present).  Prints the plotted numbers as a table.
Standard library only.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data_graphs import (INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, footnote, host_specs, legend, marker)  # noqa: E402

args = dict(a.split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
out = args.get("--out", os.path.join(HERE, "cross538.svg"))
RUNS = os.path.join(HERE, "..", "runs")
A0 = 1.012575


def load(name):
    p = os.path.join(RUNS, name)
    return json.load(open(p)) if os.path.exists(p) else None


hist = load("hist538.json")
real = load("real538.json")
fin = load("final538.json")
devr = load("dev_real_a1.0126.json")
nodes = {}
for n in hist["stars"]:
    nodes[round(float(n["alpha"]), 6)] = complex(*n["s"])
root = complex(*real["stars"][0]["s"]) if real else None
dev1 = complex(*devr["stars"][0]["s"]) if devr else None
spread = real["stars"][0].get("spread") if real else None

print(f"{'alpha_0':>9} {'Re s':>14} {'Im s':>13}  source")
for al in sorted(nodes, reverse=True):
    print(f"{al:9.6f} {nodes[al].real:14.6e} {nodes[al].imag:13.9f}  history ({'#527' if abs(al - 1.01265) < 1e-9 else '#520'})")
if dev1 is not None:
    print(f"{1.0126:9.6f} {dev1.real:14.6e} {dev1.imag:13.9f}  development root (cubic start)")
if root is not None:
    print(f"{A0:9.6f} {root.real:14.6e} {root.imag:13.9f}  this task (spread over 11 variants {spread})")
if root is not None:
    # descriptive only: neither estimate is a check, an enclosure or an error bar; the bracket is the one the signs of Re s leave
    pr = {a: v for a, v in {**nodes, A0: root, **({1.0126: dev1} if dev1 is not None else {})}.items() if 1.0124 < a < 1.0127}
    al = sorted(pr)
    lo_, hi2 = 1.0125, A0
    lin = lo_ - pr[lo_].real * (hi2 - lo_) / (pr[hi2].real - pr[lo_].real)
    xs = al[:]

    def lag(a):
        return sum(pr[xi].real * __import__("math").prod((a - xj) / (xi - xj) for xj in xs if xj != xi) for xi in xs)
    a, b = lo_, hi2
    for _ in range(80):
        m = 0.5 * (a + b)
        a, b = (m, b) if lag(a) * lag(m) > 0 else (a, m)
    print(f"alpha_0 where Re s = 0: linear through 1.0125 and 1.012575: {lin:.7f}; Lagrange through {', '.join(f'{x:.6f}' for x in xs)}: {0.5 * (a + b):.7f} (estimators; #527's line through 1.0125 and 1.01265: 1.012546)")
if fin:
    print("counts:", fin["counts"], "root in N:", fin["in_N"], "root in W:", fin["in_W"], "bracket:", fin["bracket"])

W, M = 820, dict(l=76, r=100)
svg = Svg(W)
x, w = M["l"], W - M["l"] - M["r"]
y0 = 18
svg.text(x, y0 + 12, "s1 near the crossing of the cut Re s = 0, alpha_0 = 1.012575", size=13, fill=INK, weight="bold")
svg.text(x, y0 + 28, "panel 1: Re s of s1 against alpha_0 (circles #520, diamond #527, square this task)", size=10)
svg.text(x, y0 + 42, "panel 2: boxes N and W at 1.012575 in the s plane, labeled with their count", size=10)
pts = dict(nodes)
if root is not None:
    pts[A0] = root
if dev1 is not None:
    pts[1.0126] = dev1
rv = [s.real * 1e4 for s in pts.values()]
py, h = y0 + 66, 220
span = max(rv) - min(rv)
lo, hi_ = min(rv) - 0.15 * span, max(rv) + 0.15 * span
xm, ym = axes(svg, x, py, w, h, (1.0121, 1.0129), (lo, hi_), "alpha_0", "Re s (x 1e-4)", xfmt=lambda v: f"{v:.4f}", yfmt=lambda v: f"{v:.1f}")
svg.line(x, ym(0.0), x + w, ym(0.0), INK_SOFT)
for al in sorted(pts):
    s = pts[al]
    new = abs(al - A0) < 1e-9
    dev = abs(al - 1.0126) < 1e-9
    kind = "square" if new else ("triangle" if dev else ("diamond" if abs(al - 1.01265) < 1e-9 else "circle"))
    col = SERIES[0] if new else (SERIES[1] if dev else SERIES[2])
    src = "this task" if new else ("development root" if dev else ("#527" if abs(al - 1.01265) < 1e-9 else "#520"))
    marker(svg, kind, xm(al), ym(s.real * 1e4), col, f"alpha_0 {al:.6f}: s = {s.real:.5e} + {s.imag:.9f}i ({src})")
if root is not None:
    callout(svg, xm(A0), ym(root.real * 1e4), f"Re s = {root.real * 1e4:+.3f}e-4 at 1.012575", dx=-80, dy=-40)
better_hint(svg, x, py, w, h, "axis", label="followed down", reverse=True)
legend(svg, x + w, py - 6, [("this task", SERIES[0]), ("development, 1.0126", SERIES[1]), ("history", SERIES[2])])

py2, h2 = py + h + 70, 230
ymin, ymax = 0.3180, 0.3240
xm2, ym2 = axes(svg, x, py2, w, h2, (-1.6, 2.7), (ymin, ymax), "Re s (x 1e-4)", "Im s", xfmt=lambda v: f"{v:.1f}", yfmt=lambda v: f"{v:.4f}")
svg.line(xm2(0.0), py2, xm2(0.0), py2 + h2, INK_SOFT)
boxes = (("W", -1.5e-4, 2.6e-4), ("N", -2.0e-6, 2.6e-6))
for nm, bx0, bx1 in boxes:
    n = fin["counts"].get(nm) if fin else None
    col = SERIES[0] if n == 1 else SERIES[2]
    bw = max(xm2(bx1 * 1e4) - xm2(bx0 * 1e4), 2.0)
    svg.add(f'<rect x="{xm2(bx0 * 1e4):.1f}" y="{ym2(0.3235):.1f}" width="{bw:.1f}" height="{ym2(0.3185) - ym2(0.3235):.1f}" fill="none" stroke="{col}" stroke-width="1.5">'
            f'<title>box {nm}: Re [{bx0:.1e}, {bx1:.1e}], Im [0.3185, 0.3235], count {n}</title></rect>')
    xl = xm2(bx1 * 1e4) - 4 if nm == "W" else xm2(bx1 * 1e4) + 6
    svg.text(xl, ym2(0.3235) + 14 if nm == "W" else ym2(0.3235) - 4, f"{nm}: {n}", size=10, anchor="end" if nm == "W" else "start", fill=INK)
if root is not None:
    marker(svg, "square", xm2(root.real * 1e4), ym2(root.imag), SERIES[0], f"root: {root.real:.5e} + {root.imag:.9f}i")
    callout(svg, xm2(root.real * 1e4), ym2(root.imag), "the zero", dx=50, dy=-36)
legend(svg, x + w, py2 - 6, [("box, count 1", SERIES[0]), ("box, count 0", SERIES[2])])
warn = [] if (spread is not None and spread <= 1e-8) else ["the root's variant spread is not within 1e-8 or was not run"]
height = footnote(svg, ["compact_polar_cross538*.py boxes and root (projected ray D, theta 0.6, k- continued through the cut)", "#520 refine_track.json, #527 polish527.json"],
                  host_specs(), warn, py2 + h2 + 50, repo_url="https://github.com/nmoinvaz/negative-mass-raw")
open(out, "w").write(svg.finish(height))
print("wrote", out)
