#!/usr/bin/env python3
"""Graphs of the I350-mac data (issue #350): `python3 ghost_dd_graphs.py` writes the SVGs beside this file, from the files beside it.

    kt_constraint.svg   the constraint T q + y - c (p - m) / x at the end of each Taylor block against its end point, for the Taylor
                        orders kt = 36 (CLD's), 48 and 60 (results/kt_constraint_D4_M64.jsonl, from notes/wormhole_next/ghost_dd_kt.py)
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from data_graphs import (SERIES, Svg, axes, better_hint, callout, caption, footnote, host_specs, legend,  # noqa: E402
                         marker)


def kt_constraint():
    path = os.path.join(HERE, "results", "kt_constraint_D4_M64.jsonl")
    rows = [json.loads(l) for l in open(path)]
    kts = sorted({r["kt"] for r in rows})
    floor = 1e-15       # the float64 evaluation of the check itself (random inputs, numpy)
    W, X, Y, PW, PH = 760, 90, 70, 600, 300
    svg = Svg(W)
    y0 = caption(svg, 16, 24, "Constraint of the (q, y) flow along the Taylor blocks, D = 4, M = 64",
                 "a random complex column through each block at lambda = -0.2 + 0.3 i; the exact flow keeps it at 0")
    xs = [r["x1"] for r in rows]
    xmap, ymap = axes(svg, X, Y, PW, PH, (0.0, 0.8), (1e-16, 1e0, "log"), "end of the Taylor block, x",
                      "|T q + y - c (p - m) / x|, relative to max |y| (lower is better)",
                      xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.0e}".replace("e-0", "e-").replace("e+0", "e"))
    items = []
    print(f"{'block':>6} {'x end':>7} " + " ".join(f"kt {k:>2}".rjust(10) for k in kts))
    series = {}
    for i, kt in enumerate(kts):
        pts = sorted((r["x1"], max(r["constraint"], 1e-16), r["block"]) for r in rows if r["kt"] == kt)
        series[kt] = pts
        col = SERIES[i]
        d = ""
        for j, (x, v, b) in enumerate(pts):
            d += ("M" if j == 0 else "L") + f"{xmap(x):.1f},{ymap(v):.1f} "
        svg.add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.5"/>')
        for x, v, b in pts:
            marker(svg, "circle" if i == 0 else ("square" if i == 1 else "diamond"), xmap(x), ymap(v), col,
                   f"kt {kt}, block {b} (end x {x:g}): {v:.2e}")
        items.append((f"kt = {kt}" + (" (CLD's layout)" if kt == 36 else ""), col))
    blocks = sorted({r["block"] for r in rows})
    for b in blocks:
        x1 = next(r["x1"] for r in rows if r["block"] == b)
        print(f"{b:>6} {x1:>7.3f} " + " ".join(f"{next(r['constraint'] for r in rows if r['kt'] == k and r['block'] == b):>10.2e}" for k in kts))
    legend(svg, X + PW, Y - 12, items)
    better_hint(svg, X, Y, PW, PH, "right", label="lower", reverse=True)
    last36 = series[kts[0]][-1]
    callout(svg, xmap(last36[0]), ymap(last36[1]), f"{last36[1]:.0e} at x = {last36[0]:g}", dx=-120, dy=36)
    svg.add(f'<line x1="{X}" y1="{ymap(floor):.1f}" x2="{X + PW}" y2="{ymap(floor):.1f}" stroke="{SERIES[-1]}" stroke-dasharray="4 3"/>')
    svg.text(X + 6, ymap(floor) - 5, "float64 floor of the check itself (numpy)", size=10)
    h = footnote(svg, ["ghost_dd_kt.py, crate cf05377", "CLD 794247c8, lowDn_D4.0000_M64, K = 11"], host_specs(),
                 ["the constraint is a property of the column the matrix uses, not of a physical mode: the zeros do not move (mu_0 to 1e-15)"],
                 Y + PH + 54, "https://github.com/nmoinvaz/negative-mass-raw/tree/main/I350-mac")
    open(os.path.join(HERE, "kt_constraint.svg"), "w").write(svg.finish(h))


if __name__ == "__main__":
    kt_constraint()
