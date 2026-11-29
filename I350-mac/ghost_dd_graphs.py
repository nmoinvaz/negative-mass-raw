#!/usr/bin/env python3
"""Graphs of the I350-mac data (issue #350): `python3 ghost_dd_graphs.py` writes the SVGs beside this file, from the files beside it.

    zero_map_D{4,5,6,10}.svg   the located zeros of the test field at l = 0, 1, 2 in the lambda plane, with the sector's period (counts/zeros.jsonl,
                        logs/line_D*.log; notes/wormhole_next/ghost_dd.py --zeros, ghost_dd_line.py; l = 0 from the state's mu_0 and the structure of the sector)
    kt_constraint.svg   the constraint T q + y - c (p - m) / x at the end of each Taylor block against its end point, for the Taylor
                        orders kt = 36 (CLD's), 48 and 60 (results/kt_constraint_D4_M64.jsonl, from notes/wormhole_next/ghost_dd_kt.py)
"""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from data_graphs import (INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, caption, footnote, host_specs, legend,  # noqa: E402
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
                      xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"1e{round(math.log10(v))}" if abs(v / 10 ** round(math.log10(v)) - 1) < 1e-9 else "")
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
    h = footnote(svg, ["ghost_dd_kt.py (crate cf05377, Taylor orders kt = 36, 48, 60, random seed 3)", "CLD 794247c8, lowDn_D4.0000_M64, K = 11 blocks"], host_specs(),
                 ["the constraint is a property of the column the matrix uses, not of a physical mode: the zeros do not move (mu_0 to 1e-15)"],
                 Y + PH + 54, "https://github.com/nmoinvaz/negative-mass-raw/tree/main/I350-mac")
    open(os.path.join(HERE, "kt_constraint.svg"), "w").write(svg.finish(h))


CFG = {4: (1.823616922, -0.365120237200696), 5: (1.950268962, -0.4430361582119213), 6: (2.087795428, -0.5052240827037351),
       10: (2.492260460, -0.676124203429)}          # omega, mu_0 (section 1.3 of notes/wormhole_next.md)


def located(ell, D):
    """the located zeros (Re, Im) with Im > 0 from counts/zeros.jsonl (unplanted ones, the first state of the D) and the line zeros of logs/line_D*_l*.log"""
    out, state = {}, None
    for line in open(os.path.join(HERE, "counts", "zeros.jsonl")):
        r = json.loads(line)
        if r["ell"] != ell or int(round(r["D"])) != D:
            continue
        if D == 4 and not r["state"].endswith("M64.npz"):
            continue
        pl = [complex(*q) for q in r["plants"]]
        for z in r["zeros"]:
            zc = complex(*z["z"])
            if any(abs(zc - q) < 1e-6 for q in pl):
                continue
            out[(round(zc.real, 8), round(abs(zc.imag), 8))] = (zc.real, abs(zc.imag), "box " + str(tuple(r["box"])))
    om = CFG[D][0]
    for name in sorted(os.listdir(os.path.join(HERE, "logs"))):
        if not re.fullmatch(rf"line_D{D}_M(48|64)_l{ell}\.log", name) or (D == 4 and "M48" in name):
            continue
        t = open(os.path.join(HERE, "logs", name)).read()
        if not re.search(r"^exit 0", t, re.M):
            continue
        for a in re.findall(r"a zero on the line at (\S+) \+ i omega", t):
            out[(round(float(a), 8), round(om, 8))] = (float(a), om, "line scan")
    return sorted(out.values(), key=lambda t: (t[0], t[1]))


def zero_map(D=4):
    W, X, Y, PW, PH = 800, 90, 70, 560, 420
    w2, MU0 = CFG[D]
    svg = Svg(W)
    svg.text(16, 24, f"Zeros of the test field on Choptuik's D = {D} solution, l = 0, 1, 2", size=12, fill=INK)
    svg.text(16, 40, "lambda plane, one period of the odd sector (Im from -3 omega / 2 to 3 omega / 2); the zero set repeats every 2 omega and under lambda -> conj(lambda)", size=10)
    svg.text(16, 56, "l = 0 marks: lambda = 0, mu_0, and the constant psi at i omega (counted by the (q, y) form); l = 1, 2: located zeros (ghost_dd.py --zeros, ghost_dd_line.py)", size=10)
    xmap, ymap = axes(svg, X, Y + 20, PW, PH, (-2.8, 0.4), (-2.9 * w2 / CFG[4][0], 2.9 * w2 / CFG[4][0]), "Re lambda (growth rate; negative = decaying)", "Im lambda",
                      xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
    Y += 20
    for k, lab in ((-3, "-3 omega / 2"), (-1, "-omega / 2"), (1, "omega / 2"), (3, "3 omega / 2")):
        svg.add(f'<line x1="{X}" y1="{ymap(k * w2 / 2):.1f}" x2="{X + PW}" y2="{ymap(k * w2 / 2):.1f}" stroke="{INK_SOFT}" stroke-dasharray="5 4"/>')
        svg.text(X + 4, ymap(k * w2 / 2) - 4, lab, size=10)
    svg.add(f'<line x1="{xmap(MU0):.1f}" y1="{Y}" x2="{xmap(MU0):.1f}" y2="{Y + PH}" stroke="{SERIES[0]}" stroke-dasharray="2 3"/>')
    pts = {0: [(0.0, 0.0), (MU0, 0.0), (0.0, w2)], 1: [], 2: []}      # lambda = 0, mu_0 (B0), the constant psi at i omega (U0)
    rows = []
    for ell in (1, 2):
        for (re, im, box) in located(ell, D):
            pts[ell].append((re, im))
            rows.append((ell, re, im, box))
        for (re, im) in [q for q in pts[ell] if q[1] > w2 / 2 + 1e-6]:       # the image of a U0 zero under lambda -> conj(lambda) + 2 i omega
            img = 2 * w2 - im
            if all(abs(img - j) > 1e-6 or abs(re - r) > 1e-6 for r, j in pts[ell]):
                pts[ell].append((re, img))
    print(f"D = {D}: {'l':>2} {'Re':>16} {'Im':>16}  where")
    for ell, re, im, box in rows:
        print(f"{'':>6}{ell:>2} {re:>16.10f} {im:>16.10f}  {box}")
    shapes = {0: "circle", 1: "square", 2: "diamond"}
    items = []
    for ell in (0, 1, 2):
        col = SERIES[ell]
        if not pts[ell]:
            continue
        for (re, im) in pts[ell]:
            for sg in (1, -1):
                if im == 0.0 and sg < 0:
                    continue
                marker(svg, shapes[ell], xmap(re), ymap(sg * im), col, f"l = {ell}: {re:+.9f} {sg * im:+.9f} i")
        items.append((f"l = {ell}", col))
    legend(svg, X + PW, Y - 14, items)
    better_hint(svg, X, Y, PW, PH, "axis", label="faster decay*", reverse=True)
    callout(svg, xmap(MU0), ymap(0.0), f"mu_0 = {MU0:.5f} (l = 0)", dx=-120, dy=34)
    for ell, dx, dy in ((1, -140, -46), (2, -30, 50)):
        c = [q for q in pts[ell] if 0 < q[1] <= 1.5 * w2 + 1e-6]
        if c:
            q = max(c, key=lambda q: q[0])               # the least damped located zero
            callout(svg, xmap(q[0]), ymap(q[1]), f"l = {ell}: {q[0]:.4f} +- {q[1]:.4f} i", dx=dx, dy=dy)
    note = {4: "D = 4: all zeros in |Re| < 2.5 of the full period are located (counts 2, 2 and 1)",
            5: "D = 5: l = 1 has one image pair of zeros in the wide U0 box not located (count 4, two on the line)",
            6: "D = 6: l = 1 and l = 2 each have one image pair in the wide U0 box not located (counts 4, 3 at M 32 and M 64; M 48 gave 6, 5)",
            10: "D = 10: l = 1 accounted (count 2 = the two line zeros); l = 2 has one image pair not located (count 3; M 48 gave 3, 4)"}[D]
    svg.text(16, Y + PH + 58, note, size=10)
    h = footnote(svg, ["ghost_dd.py --zeros / --polish, ghost_dd_line.py, crate cf05377+, kt 36 (kt 60: shifts below 1e-12)", "CLD 794247c8, " + {4: "lowDn_D4.0000_M64, K = 11", 5: "down_D5.0000 (M 48)", 6: "down_D6.0000 (M 48)", 10: "up_D10.0000 (M 48)"}[D]], host_specs(),
                 ["* left = faster decay, not better or worse", "zeros known to the layout spread, not a bound"],
                 Y + PH + 74, "https://github.com/nmoinvaz/negative-mass-raw/tree/main/I350-mac")
    open(os.path.join(HERE, f"zero_map_D{D}.svg"), "w").write(svg.finish(h))


if __name__ == "__main__":
    for D in (4, 5, 6, 10):
        zero_map(D)
    if os.path.exists(os.path.join(HERE, "results", "kt_constraint_D4_M64.jsonl")):
        kt_constraint()
