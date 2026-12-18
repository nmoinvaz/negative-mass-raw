#!/usr/bin/env python3
"""Fitted mu against faster-mode amplitude r0, per criterion reading, from fits.jsonl and scan.jsonl (#37).

    python3 d5_faster_modes_graph.py       (writes d5_faster_modes.svg beside this file, prints the numbers)

fits.jsonl is the declared grid (r0 = 0, 0.01, 0.03, 0.1, 0.3, 1, 3), scan.jsonl the post hoc finer r0 axis.
Window W1 = [-2, 13.5]. Per point: both families, 8 phases = 16 fits; solid = lowest of the 16, dotted = their mean.
Standard library only; data_graphs.py is the vendored copy.
"""
import json
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data_graphs import (INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, caption,  # noqa: E402
                         footnote, host_specs, legend, marker)

MU1 = -0.4430361582119213
WIN = (-0.450, -0.446)
READINGS = ["R1", "R2", "R3", "R4", "R5", "R6"]
SETS = ["J", "M2-F", "M2-N", "M3(-1.511039)"]            # slot order = series order
LABEL = {"J": "J: M2-F + M3(-1.511)", "M2-F": "M2-F: -0.95 + i w, odd shape", "M2-N": "M2-N: same, even shape",
         "M3(-1.511039)": "M3 at -1.511"}


FAM = {}                                                         # (modeset, reading, r0, family) -> 8 mu


def load(name):
    return [json.loads(ln) for ln in open(os.path.join(HERE, name))]


def table(rows):
    """(modeset, reading, r0) -> the 16 mu of window W1, NaN kept."""
    t = {}
    for r in rows:
        if r["window"] == "W1" and r["modeset"] in SETS and r["r0"] > 0:
            t.setdefault((r["modeset"], r["reading"], r["r0"]), []).append(r["mu"])
            FAM.setdefault((r["modeset"], r["reading"], r["r0"], r["family"]), []).append(r["mu"])
    return t


fits, scan = load("fits.jsonl"), load("scan.jsonl")
grid, fine = table(fits), table(scan)
r0_fine = sorted({k[2] for k in fine if k[2] <= 1.0 + 1e-9})
r0_grid = sorted({k[2] for k in grid if k[2] <= 1.0})
nan_scan = sum(1 for v in fine.values() for m in v if m != m)


def best(v):
    f = [m for m in v if m == m]
    return min(f) if f else None


def mean(v):
    return sum(v) / len(v) if all(m == m for m in v) else None


def first_cross(ms, rd, f):
    """Smallest scanned r0 <= 1 where f(16 fits) is at or below the window's upper edge (None if never)."""
    for x in r0_fine:
        y = f(fine[(ms, rd, x)])
        if y is not None and y <= WIN[1]:
            return x
    return None


def in_window(ms, rd):
    """r0 range where the 8-phase mean is inside the window for both families (the declared E-robust test)."""
    xs = [x for x in r0_fine if all((m := mean(FAM[(ms, rd, x, fam)])) is not None and WIN[0] <= m <= WIN[1]
                                    for fam in ("A", "B"))]
    return (min(xs), max(xs)) if xs else None


print("Best phase (lowest of 16) reaches the window's upper edge, W1 (post hoc scan, r0 step x1.122):")
print("| mode set | " + " | ".join(READINGS) + " |")
print("|" + "---|" * (len(READINGS) + 1))
for ms in SETS:
    print(f"| {ms} | " + " | ".join(
        (f"{x:.3f}" if (x := first_cross(ms, rd, best)) else "never") for rd in READINGS) + " |")
print("\n8-phase mean inside the window for both families, r0 range of the scan points in it:")
print("| mode set | " + " | ".join(READINGS) + " |")
print("|" + "---|" * (len(READINGS) + 1))
for ms in SETS:
    print(f"| {ms} | " + " | ".join(
        ("%.3f to %.3f" % w if (w := in_window(ms, rd)) else "none") for rd in READINGS) + " |")
print("\nDeclared grid, W1: lowest / mean of the 16 fits")
print("| mode set | reading | " + " | ".join(f"r0 = {x:g}" for x in r0_grid) + " |")
print("|" + "---|" * (len(r0_grid) + 2))
for ms in SETS:
    for rd in READINGS:
        print(f"| {ms} | {rd} | " + " | ".join(
            f"{best(grid[(ms, rd, x)]):.4f} / {mean(grid[(ms, rd, x)]):.4f}" for x in r0_grid) + " |")

W, PW, PH, PX0, DX, DY = 930, 210, 150, 84, 300, 238
svg = Svg(W)
top = caption(svg, 16, 26, "A faster mode of 3% to 20% amplitude moves the fitted rate to the MGM26 window at a favorable phase",
              "Fitted mu of a planted D = 5 ghost signal against the faster-mode amplitude r0, six readings of the "
              "equal-peaks criterion. Window [-0.450, -0.446] shaded.")
xfmt = lambda v: f"{v:g}"                                       # noqa: E731
yfmt = lambda v: f"{v:.2f}"                                     # noqa: E731
callouts = {}
for i, rd in enumerate(READINGS):
    px, py = PX0 + DX * (i % 3), top + 14 + DY * (i // 3)
    xm, ym = axes(svg, px, py, PW, PH, (0.01, 1, "log"), (-0.52, -0.40), "r0 (faster-mode amplitude)",
                  "fitted mu", xfmt=xfmt, yfmt=yfmt)
    svg.text(px + 4, py + 12, rd, size=12, fill=INK, weight="bold")
    svg.add(f'<rect x="{px}" y="{ym(WIN[1]):.1f}" width="{PW}" height="{ym(WIN[0]) - ym(WIN[1]):.1f}" '
            f'fill="{INK_SOFT}" opacity="0.4"><title>MGM26 window, D = 5 evolutions: {WIN[0]} to {WIN[1]}</title></rect>')
    svg.add(f'<line x1="{px}" y1="{ym(MU1):.1f}" x2="{px + PW}" y2="{ym(MU1):.1f}" stroke="{INK_SOFT}" '
            f'stroke-width="1" stroke-dasharray="5 4"/>')
    for slot, ms in enumerate(SETS):
        col = SERIES[slot]
        for f, dash in ((best, ""), (mean, ' stroke-dasharray="2 3"')):
            pts = [(xm(x), ym(y)) for x in r0_fine if (y := f(fine[(ms, rd, x)])) is not None and y >= -0.52]
            svg.add(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{col}" '
                    f'stroke-width="1.5" opacity="0.9"{dash}/>')
        for x in r0_grid:
            y = best(grid[(ms, rd, x)])
            if y is not None and y >= -0.52:
                marker(svg, "circle", xm(x), ym(y), col, f"{ms} {rd} r0 = {x:g}: lowest of 16 fits mu = {y:.5f}")
    if i % 3 == 2:
        better_hint(svg, px, py, PW, PH, where="right", label="more damped", reverse=True)
    x = first_cross("J", rd, best)
    if rd == "R2" and x:
        callouts[rd] = (xm(x), ym(best(fine[("J", rd, x)])), f"J reaches the window at r0 = {x:.3f}")
    w = in_window("M3(-1.511039)", "R5")
    if rd == "R5" and w:
        m = mean(fine[("M3(-1.511039)", "R5", w[0])])
        callouts[rd] = (xm(w[0]), ym(m), "M3 phase mean in window")
    if rd in callouts:
        cx, cy, lab = callouts[rd]
        callout(svg, cx, cy, lab, dx=18 if rd == "R2" else -12, dy=-40)
ybase = top + 14 + 2 * DY - 12
legend(svg, W - 16, ybase, [(LABEL[ms], SERIES[s]) for s, ms in enumerate(SETS)])
svg.text(16, ybase + 32, "Dashed gray line = mu1 = -0.44304, the D = 5 rate here. Gray band = MGM26 window [-0.450, -0.446].", size=10)
svg.text(16, ybase + 18, "Per point: 2 families x 8 phases = 16 fits, window [-2, 13.5]. Solid line and dots = lowest of the 16 "
         "(dots: declared grid, line: post hoc finer r0), dotted = their mean.", size=10)
try:
    h = subprocess.check_output(["git", "-C", HERE, "log", "-1", "--format=%h"], text=True).strip()
except (subprocess.SubprocessError, OSError):
    h = ""
warn = [f"the finer r0 line is post hoc, not in the declared verdict ({nan_scan} scan fits had no root in [-0.60, -0.30])"]
hh = footnote(svg, ["fits.jsonl, scan.jsonl (d5_faster_modes.py, negative-mass #37)"],
              host_specs(), warn, ybase + 36, "https://github.com/nmoinvaz/negative-mass")
out = os.path.join(HERE, "d5_faster_modes.svg")
open(out, "w").write(svg.finish(hh))
print(f"wrote {out}")
