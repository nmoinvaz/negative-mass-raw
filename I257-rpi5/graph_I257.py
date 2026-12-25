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


def labels(*digits):
    """Tick labels for the given leading digits only, so that close log ticks do not collide."""
    return lambda v: f"{v:g}" if int(f"{v:e}"[0]) in digits else ""


def poly(svg, pts, color, dash=None):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    svg.add(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="1.6"{extra}/>')


SERIES = [("summed, float64", ("sm", "blo"), "summed", "circle"),
          ("summed, binary128", ("sqm", "bqlo"), "summed", "diamond"),
          ("per cell, float64", ("sm", "blo"), "cell", "triangle"),
          ("max |C|, float64", ("sm", "blo"), "C", "square")]
colors = dg.SERIES[:4]

svg = dg.Svg(980)
svg.text(16, 26, "The flux residual summed from the ray falls at every halving; max |C| does not", size=15,
         fill=dg.INK, weight="bold")
dg.legend(svg, 964, 48, [(s[0], c) for s, c in zip(SERIES, colors)] + [("h² (dashed)", dg.INK_SOFT)])
table = []
for row, D in enumerate((5, 6)):
    for col, title in enumerate(("p*ₕ − 1e-8", "bracket lo")):
        x, y = 90 + col * 480, 100 + row * 310
        hs = [record(f"sm_D{D}_k{k}")["h"] for k in range(4)]
        data, excised = {}, []
        for i, (label, members, q, _) in enumerate(SERIES):
            rec = [record(f"{members[col]}_D{D}_k{k}") for k in range(4)]
            data[i] = {k: r[q] / rec[0][q] for k, r in enumerate(rec) if not r["dead"]}
            excised += [k for k, r in enumerate(rec) if r["dead"]]
            table.append((D, title, label, [r[q] for r in rec], [r["dead"] for r in rec]))
        note = f", k = {excised[0]} left out: excised nodes" if excised else ""
        dg.caption(svg, x - 74, y - 26, f"D = {D}, {title}{note}", "")
        lo = min(min(min(v.values()) for v in data.values()), (hs[-1] / hs[0]) ** 2) * 0.7
        hi = max(max(v.values()) for v in data.values()) * 1.5
        xm, ym = dg.axes(svg, x, y, 370, 220, (hs[-1] / 1.15, hs[0] * 1.15, "log"), (lo, hi, "log"), "grid step h",
                         "maximum / maximum at the coarsest h", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
        poly(svg, [(xm(h), ym((h / hs[0]) ** 2)) for h in hs], dg.INK_SOFT, "5 4")
        pts = {i: {k: (xm(hs[k]), ym(v)) for k, v in data[i].items()} for i in data}
        for i in data:
            poly(svg, list(pts[i].values()), colors[i])
        moved = dg.dodge_markers(pts, step=8.0, tol=4.0)
        for i, (label, _, _, shape) in enumerate(SERIES):
            for k, v in data[i].items():
                dg.marker(svg, shape, *moved[i][k], colors[i], f"{label}, h = {hs[k]:.3g}: {v:.4g} of the coarsest")
        if row == 0 and col == 0:
            dg.callout(svg, *pts[3][3], "max |C| rises", dx=30, dy=-34)
            dg.callout(svg, *pts[0][3], "summed: still h²", dx=34, dy=14)
dg.better_hint(svg, 90, 100, 370, 220, "inside", label="better", reverse=True)
height = dg.footnote(svg, ["constraint_flux.py 58cad76 (#257)", "max |C| as in constraint_plateau.py (#226)"], MACHINE,
                     ["D = 5 bracket lo at the finest h has excised nodes (control K3 fails) and is not drawn"], 686, REPO)
open(os.path.join(HERE, "I257_convergence.svg"), "w").write(svg.finish(height))

print("D  slab        series              maximum at k = 0 .. 3 (excised nodes)")
for D, title, label, v, dead in table:
    print(f"{D}  {title:10s}  {label:18s}  " + "  ".join(f"{a:.3e}" + (f" ({n})" if n else "") for a, n in zip(v, dead)))

svg = dg.Svg(980)
svg.text(16, 26, "Roundoff over truncation: per cell grows more slowly than the predicted h^-9/2", size=15,
         fill=dg.INK, weight="bold")
dg.legend(svg, 964, 48, [("summed", colors[0]), ("per cell", colors[2]), ("predicted slope (dashed)", dg.INK_SOFT)])
for col, D in enumerate((5, 6)):
    x, y = 90 + col * 480, 90
    dg.caption(svg, x - 74, y - 26, f"D = {D}, p*ₕ − 1e-8", "")
    hs = [record(f"sm_D{D}_k{k}")["h"] for k in (1, 2, 3)]
    series = []
    for label, slope, i, shape in (("summed", 3.5, 0, "circle"), ("per cell", 4.5, 2, "triangle")):
        line = re.search(rf"R5\s+D={D} {label}: p = ([0-9.-]+) .*?\[(.*)\]", report)
        q = [float(n) / float(t) for n, t in re.findall(r"N ([0-9.e+-]+) T ([0-9.e+-]+)", line.group(2))]
        series.append((label, slope, float(line.group(1)), q, colors[i], shape))
        print(f"D={D} {label}: p = {line.group(1)}, N/T " + ", ".join(f"{v:.3e}" for v in q))
    lo = min(min(s[3]) for s in series) / 3
    hi = max(max(s[3] + [s[3][0] * (hs[0] / hs[2]) ** s[1]]) for s in series) * 3
    xm, ym = dg.axes(svg, x, y, 370, 220, (hs[-1] / 1.15, hs[0] * 1.15, "log"), (lo, hi, "log"), "grid step h",
                     "rms(float64 − binary128) / rms(binary128)", xfmt=labels(1, 2, 4, 6), yfmt=labels(1))
    for label, slope, p, q, color, shape in series:
        poly(svg, [(xm(h), ym(q[0] * (hs[0] / h) ** slope)) for h in hs], dg.INK_SOFT, "5 4")
        poly(svg, [(xm(h), ym(v)) for h, v in zip(hs, q)], color)
        for h, v in zip(hs, q):
            dg.marker(svg, shape, xm(h), ym(v), color, f"{label}, h = {h:.3g}: {v:.3e}")
        svg.text(xm(hs[-1]) + 6, ym(q[-1]) + 22, f"h^-{p:.2f}", size=11, fill=dg.INK, weight="bold")
height = dg.footnote(svg, ["constraint_flux.py 58cad76 (#257)", "S −, lattice nodes shared by k = 1, 2, 3"], MACHINE,
                     [], 370, REPO)
open(os.path.join(HERE, "I257_roundoff.svg"), "w").write(svg.finish(height))
