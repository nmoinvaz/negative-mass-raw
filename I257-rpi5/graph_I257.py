#!/usr/bin/env python3
"""graph_I257.py RUNS_DIR ANALYZE_TXT: draws I257_convergence.svg and I257_roundoff.svg beside this file (#257)."""
import json
import os
import re
import sys

import data_graphs as dg

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "https://github.com/nmoinvaz/negative-mass"
MACHINE = "rpi5-ubuntu (Raspberry Pi 5)"
runs, report = sys.argv[1], open(sys.argv[2]).read()


def record(name):
    return json.load(open(os.path.join(runs, name + ".json")))


def hfmt(v):
    return f"{v:g}"


def poly(svg, pts, color, dash=None):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    svg.add(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="1.6"{extra}/>')


SERIES = [("summed, float64", "sm", "blo", "summed", "circle"), ("summed, binary128", "sqm", "bqlo", "summed", "diamond"),
          ("per cell, float64", "sm", "blo", "cell", "triangle"), ("max |C|, float64", "sm", "blo", "C", "square")]
colors = dg.SERIES[:4]

svg = dg.Svg(980)
svg.text(16, 26, "The flux residual summed from the ray keeps falling by 4 per halving where max |C| stops", size=15, fill=dg.INK, weight="bold")
dg.legend(svg, 964, 48, [(s[0], c) for s, c in zip(SERIES, colors)] + [("h² (dashed)", dg.INK_SOFT)])
table = []
for row, D in enumerate((5, 6)):
    for col, (title, key) in enumerate((("p*ₕ − 1e-8", 1), ("bracket lo", 2))):
        x, y = 84 + col * 480, 100 + row * 310
        dg.caption(svg, x - 68, y - 26, f"D = {D}, {title}", "")
        hs = [record(f"sm_D{D}_k{k}")["h"] for k in range(4)]
        data = {}
        for i, (label, smem, bmem, q, _) in enumerate(SERIES):
            member = smem if key == 1 else bmem
            v = [record(f"{member}_D{D}_k{k}")[q] for k in range(4)]
            data[i] = [a / v[0] for a in v]
            table.append((D, title, label, v))
        lo = min(min(v) for v in data.values())
        lo = min(lo, (hs[-1] / hs[0]) ** 2) * 0.7
        hi = max(max(v) for v in data.values()) * 1.5
        xm, ym = dg.axes(svg, x, y, 380, 220, (hs[-1] / 1.15, hs[0] * 1.15, "log"), (lo, hi, "log"), "grid step h",
                         "maximum / its value at the coarsest h (lower is better)", xfmt=hfmt, yfmt=hfmt) if False else (None, None)
        xm = dg.Axis(hs[-1] / 1.15, hs[0] * 1.15, x, x + 380, log=True)
        ym = dg.Axis(lo, hi, y + 220, y, log=True)
        for h in hs:
            svg.line(xm(h), y, xm(h), y + 220, dg.GRID)
            svg.text(xm(h), y + 235, f"{h:.3g}", size=11, anchor="middle", tabular=True)
        for v in dg.nice_log_ticks(lo, hi):
            svg.line(x, ym(v), x + 380, ym(v), dg.GRID)
            svg.text(x - 6, ym(v) + 4, f"{v:g}", size=11, anchor="end", tabular=True)
        svg.line(x, y + 220, x + 380, y + 220, dg.INK_SOFT)
        svg.line(x, y, x, y + 220, dg.INK_SOFT)
        svg.text(x + 190, y + 254, "grid step h", size=12, fill=dg.INK, anchor="middle")
        svg.add(f'<text x="{x - 52}" y="{y + 110}" font-size="11" fill="{dg.INK}" text-anchor="middle" '
                f'transform="rotate(-90 {x - 52} {y + 110})">max(h) / max(coarsest h), lower is better</text>')
        poly(svg, [(xm(h), ym((h / hs[0]) ** 2)) for h in hs], dg.INK_SOFT, "5 4")
        pts = {i: {k: (xm(hs[k]), ym(data[i][k])) for k in range(4)} for i in data}
        for i in data:
            poly(svg, [pts[i][k] for k in range(4)], colors[i])
        moved = dg.dodge_markers(pts, step=8.0, tol=4.0)
        for i, (label, _, _, _, shape) in enumerate(SERIES):
            for k in range(4):
                dg.marker(svg, shape, *moved[i][k], colors[i], f"{label}, h = {hs[k]:.3g}: {data[i][k]:.4g} of the coarsest")
        if row == 1 and col == 0:
            dg.callout(svg, *pts[3][3], "max |C| rises", dx=34, dy=-30)
            dg.callout(svg, *pts[0][3], "summed: still h²", dx=34, dy=18)
dg.better_hint(svg, 84, 100, 380, 220, "inside", label="better", reverse=True)
height = dg.footnote(svg, ["constraint_flux.py 58cad76 (#257)", "max |C| as in constraint_plateau.py (#226)"], MACHINE, [], 676, REPO)
open(os.path.join(HERE, "I257_convergence.svg"), "w").write(svg.finish(height))

print("D  slab        series              k=0 .. k=3")
for D, title, label, v in table:
    print(f"{D}  {title:10s}  {label:18s}  " + "  ".join(f"{a:.3e}" for a in v))

svg = dg.Svg(980)
svg.text(16, 26, "Roundoff over truncation: the summed form grows as h^-7/2, per cell as h^-9/2", size=15, fill=dg.INK, weight="bold")
dg.legend(svg, 964, 48, [("summed", colors[0]), ("per cell", colors[2]), ("predicted slopes (dashed)", dg.INK_SOFT)])
for col, D in enumerate((5, 6)):
    x, y = 84 + col * 480, 90
    dg.caption(svg, x - 68, y - 26, f"D = {D}, p*ₕ − 1e-8", "")
    hs = [record(f"sm_D{D}_k{k}")["h"] for k in (1, 2, 3)]
    series = []
    for label, slope in (("summed", 3.5), ("per cell", 4.5)):
        line = re.search(rf"R5\s+D={D} {label}: p = ([0-9.-]+) .*?\[(.*)\]", report)
        q = [float(n) / float(t) for n, t in re.findall(r"N ([0-9.e+-]+) T ([0-9.e+-]+)", line.group(2))]
        series.append((label, slope, float(line.group(1)), q))
        print(f"D={D} {label}: p = {line.group(1)}, N/T " + ", ".join(f"{v:.3e}" for v in q))
    lo = min(min(s[3]) for s in series) / 3
    hi = max(max(s[3] + [s[3][0] * (hs[0] / hs[2]) ** s[1]]) for s in series) * 3
    xm = dg.Axis(hs[-1] / 1.15, hs[0] * 1.15, x, x + 380, log=True)
    ym = dg.Axis(lo, hi, y + 220, y, log=True)
    for h in hs:
        svg.line(xm(h), y, xm(h), y + 220, dg.GRID)
        svg.text(xm(h), y + 235, f"{h:.3g}", size=11, anchor="middle", tabular=True)
    e = int(__import__("math").floor(__import__("math").log10(lo))) + 1
    while 10.0 ** e <= hi:
        svg.line(x, ym(10.0 ** e), x + 380, ym(10.0 ** e), dg.GRID)
        svg.text(x - 6, ym(10.0 ** e) + 4, f"1e{e}", size=11, anchor="end", tabular=True)
        e += 1
    svg.line(x, y + 220, x + 380, y + 220, dg.INK_SOFT)
    svg.line(x, y, x, y + 220, dg.INK_SOFT)
    svg.text(x + 190, y + 254, "grid step h", size=12, fill=dg.INK, anchor="middle")
    svg.add(f'<text x="{x - 52}" y="{y + 110}" font-size="11" fill="{dg.INK}" text-anchor="middle" '
            f'transform="rotate(-90 {x - 52} {y + 110})">rms(float64 − binary128) / rms(binary128)</text>')
    for i, (label, slope, p, q) in enumerate(series):
        color = colors[0] if label == "summed" else colors[2]
        poly(svg, [(xm(h), ym(q[0] * (hs[0] / h) ** slope)) for h in hs], dg.INK_SOFT, "5 4")
        poly(svg, [(xm(h), ym(v)) for h, v in zip(hs, q)], color)
        for h, v in zip(hs, q):
            dg.marker(svg, "circle" if label == "summed" else "triangle", xm(h), ym(v), color, f"{label}, h = {h:.3g}: {v:.3e}")
        svg.text(xm(hs[-1]) + 8, ym(q[-1]) - 8, f"h^-{p:.2f}", size=11, fill=dg.INK, weight="bold")
height = dg.footnote(svg, ["constraint_flux.py 58cad76 (#257)", "S −, lattice nodes shared by k = 1, 2, 3"], MACHINE, [], 360, REPO)
open(os.path.join(HERE, "I257_roundoff.svg"), "w").write(svg.finish(height))
