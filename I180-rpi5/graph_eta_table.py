#!/usr/bin/env python3
"""Draw η_R against |C| from logs/eta_table.csv (#180). Standard library only.

Run from this folder:  python3 graph_eta_table.py   ->  eta_R_vs_C.svg and a table on stdout.
"""
import csv, math, os, sys

import data_graphs as dg

HERE = os.path.dirname(os.path.abspath(__file__))
FS = [0.001, 0.25, 1.0, 8.0, 128.0]                   # one series each, in palette order
ROWS = list(csv.DictReader(open(os.path.join(HERE, "logs", "eta_table.csv"), encoding="utf-8")))
ETA = {(float(r["F_inf"]), float(r["C"])): int(r["eta_R"]) for r in ROWS}
CS = sorted({abs(c) for (_, c) in ETA if c != 0})
EXPECT = 980
if len(ETA) != EXPECT:
    sys.exit(f"eta_table.csv has {len(ETA)} pairs, expected {EXPECT}")


def decade(v):
    e = round(math.log10(v))
    return f"1e{e}" if abs(v - 10 ** e) < 1e-9 * v else ""


svg = dg.Svg(820)
svg.text(16, 24, "Certified start η_R of Theorem D against |C|, five values of F∞", size=14, fill=dg.INK, weight="bold")
svg.text(16, 40, "Smallest integer η₀ at which all five conditions hold; 980 pairs, each rechecked at 1.5 and 2 η_R. "
         "C = 0 is not drawn (log axis).", size=10)
leg_right = 700
dg.legend(svg, leg_right, 62, [(f"F∞ = {f:g}", dg.SERIES[i]) for i, f in enumerate(FS)])
kx = 712
dg.marker(svg, "circle", kx, 58, dg.INK_SOFT, "C > 0")
svg.text(kx + 10, 62, "C > 0", size=11, fill=dg.INK)
dg.marker(svg, "square", kx + 66, 58, dg.INK_SOFT, "C < 0")
svg.text(kx + 76, 62, "C < 0", size=11, fill=dg.INK)

X, Y, W, H = 100, 84, 600, 360
LO, HI = 20, 3e6
xm, ym = dg.axes(svg, X, Y, W, H, (1, 1e8, "log"), (LO, HI, "log"), "|C| (dimensionless)",
                 "certified start η_R (lower is better)", xfmt=decade, yfmt=lambda v: f"{int(round(v)):,}")
dg.better_hint(svg, X, Y, W, H, "right", label="earlier start", reverse=True)

y200 = ym(200)
svg.add(f'<line x1="{X}" y1="{y200:.1f}" x2="{X + W}" y2="{y200:.1f}" stroke="{dg.INK_SOFT}" '
        f'stroke-width="1.2" stroke-dasharray="5 4"/>')
svg.text(X + W - 6, y200 + 14, "η = 200: start of the #167 and #183 scans", size=10, fill=dg.INK_SOFT, anchor="end")

pts, key = {}, {}
for s, f in enumerate(FS):
    for sg, (shape, sign) in enumerate((("circle", 1), ("square", -1))):
        i = 2 * s + sg
        pts[i], key[i] = {}, (s, shape, sign)
        for k, c in enumerate(CS):
            pts[i][k] = (xm(c), ym(ETA[(f, sign * c)]))
moved = dg.dodge_markers(pts, step=4.0, tol=3.0)
for i, (s, shape, sign) in key.items():
    col = dg.SERIES[s]
    seq = [pts[i][k] for k in range(len(CS))]                    # lines keep the true x
    svg.add(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in seq)}" fill="none" '
            f'stroke="{col}" stroke-width="1" opacity="0.5"/>')
for i, (s, shape, sign) in key.items():
    for k, c in enumerate(CS):
        x, y = moved[i][k]
        v = ETA[(FS[s], sign * c)]
        dg.marker(svg, shape, x, y, dg.SERIES[s], f"F∞ = {FS[s]:g}, C = {sign * c:g}: η_R = {v}")

top = max(ETA.items(), key=lambda kv: kv[1])
(tf, tc), tv = top
dg.callout(svg, xm(abs(tc)), ym(tv), f"max {tv:,} (F∞ = {tf:g}, C = {tc:g})", dx=-20, dy=-14)
fl = ETA[(1.0, 100.0)]
dg.callout(svg, xm(100), ym(fl), f"F∞ = 1, C = 100: {fl}", dx=40, dy=16)

c0 = [ETA[(f, 0.0)] for f in sorted({f for f, _ in ETA})]
height = dg.footnote(
    svg,
    ["conical_params.py d95d81d (run of record)", "logs/eta_table.csv", "negative-mass #180"],
    dg.host_specs(),
    ["η_R is a certified start, not the least one",
     f"C = 0 not drawn (η_R {min(c0)} to {max(c0)} over the 28 F∞)"],
    body_bottom=Y + H + 46,
    repo_url="https://github.com/nmoinvaz/negative-mass-raw")
out = os.path.join(HERE, "eta_R_vs_C.svg")
open(out, "w", encoding="utf-8").write(svg.finish(height))

print(f"{'F_inf':>7} {'C':>12} {'eta_R':>9}")
for f in FS:
    for sign in (1, -1):
        for c in CS:
            print(f"{f:7g} {sign * c:12g} {ETA[(f, sign * c)]:9d}")
print(f"wrote {out}; max eta_R {tv} at (F∞ {tf:g}, C {tc:g}); C = 0 range {min(c0)}..{max(c0)}")
