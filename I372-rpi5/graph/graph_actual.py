#!/usr/bin/env python3
"""Graph of the check of #372: rho^3 O+ of the integrated jets against #347's series, eta = 1000 -> 100.

    python3 graph_actual.py [trace.csv]    writes conical_actual_agreement.svg beside this script

Reads ../record/run_01/trace.csv (columns F_inf, C, eta, Op, Om, rel_k8_Op, rel_k8_Om, rel_k13_Op, rel_k13_Om, written by
conical_actual_ind.py --trace=FILE). Panel A: larger of the relative differences of O+ and O- from the K = 8 O series. Panel B: from the K = 13 O series.
Log axes are linear axes in log10 with decade labels. Standard library only; data_graphs.py is the vendored canonical copy.
"""
import csv
import math
import os
import sys

from data_graphs import (INK, INK_SOFT, SERIES, SHAPES, Svg, axes, better_hint, callout, caption, footnote, host_specs, legend, marker)

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "record", "run_01", "trace.csv")
COMMIT = open(os.path.join(os.path.dirname(CSV), "script_commit.txt")).read().strip()[:7] if os.path.exists(
    os.path.join(os.path.dirname(CSV), "script_commit.txt")) else "uncommitted"
L = math.log10
W, X0, PW, PH = 860, 96, 640, 200

rows = list(csv.DictReader(open(CSV)))
pairs = []
for r in rows:
    k = (r["F_inf"], r["C"])
    if k not in pairs:
        pairs.append(k)


def dec(v):
    return "1" if abs(v) < 1e-9 else f"1e{v:+.0f}".replace("+", "")


def dashed(svg, x1, y1, x2, y2):
    svg.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK_SOFT}" stroke-width="1" '
            f'stroke-dasharray="5 4"/>')


svg = Svg(W)
table = []
panels = [("K = 8", "rel_k8", (-15.0, -5.0), "Panel A: against #347's K = 8 O series (the task's acceptance, 1e-8)"),
          ("K = 13", "rel_k13", (-26.0, -6.0), "Panel B: against #347's K = 13 O series (the order #172 used)")]
y = 24
worst = {}
for pname, col, yr, title in panels:
    y = caption(svg, 16, y, title, "larger of the relative differences of rho^3 O+ and rho^3 O- of the integrated jets (K = 8 start at eta = 1000, N = 0 integrated "
                "inward, 40 digits) from the series; the dashed line is the acceptance 1e-8")
    pa = y + 20
    xm, ym = axes(svg, X0, pa, PW, PH, (2.0, 3.0), yr, "eta (log scale)", "worst relative difference of O+, O-",
                  xfmt=lambda v: f"{10 ** v:.0f}", yfmt=dec)
    dashed(svg, X0, ym(-8.0), X0 + PW, ym(-8.0))
    svg.text(X0 + PW - 4, ym(-8.0) + 13, "acceptance 1e-8", size=10, anchor="end")
    items = []
    for slot, (F, C) in enumerate(pairs):
        pts = [(float(r["eta"]), max(float(r[col + '_Op']), float(r[col + '_Om']), 1e-30)) for r in rows if (r["F_inf"], r["C"]) == (F, C)]
        path = " ".join(f"{'M' if i == 0 else 'L'}{xm(L(e)):.1f} {ym(L(d)):.1f}" for i, (e, d) in enumerate(pts))
        svg.add(f'<path d="{path}" fill="none" stroke="{SERIES[slot]}" stroke-width="2"/>')
        for e, d in pts:
            if abs(L(e) * 4 - round(L(e) * 4)) < 1e-9 or abs(e - 100) < 1e-6 or abs(e - 200) < 3:
                marker(svg, SHAPES[slot], xm(L(e)), ym(L(d)), SERIES[slot], f"(F_inf, C) = ({F}, {C}), eta = {e:.0f}: {d:.3g}")
        label = f"({F}, {C})"
        items.append((label, SERIES[slot]))
        e100 = pts[-1]
        worst[(pname, label)] = e100[1]
        table.append((pname, label, e100[0], e100[1]))
    legend(svg, X0 + PW, pa - 8, items)
    if pname == "K = 8":
        top = max((v, k[1]) for k, v in worst.items() if k[0] == "K = 8")
        callout(svg, xm(2.0), ym(L(top[0])), f"{top[0]:.2g} at eta = 100, {top[1]}", dx=60, dy=-20)
    better_hint(svg, X0, pa, PW, PH, "right", label="closer", reverse=True)
    y = pa + PH + 62

height = footnote(svg, [f"conical_actual_ind.py {COMMIT} on wip/i372-conical-actual", "conical_closure_ind.py (#347)",
                        "conical_limit.py (#159)"], host_specs(), [], y - 20,
                  repo_url="https://github.com/nmoinvaz/negative-mass/issues/372")
out = os.path.join(HERE, "conical_actual_agreement.svg")
open(out, "w").write(svg.finish(height))
print("series, (F_inf, C), eta, worst relative difference of O+, O-")
for pname, label, e, d in table:
    print(f"K = {pname[3:]:3s} {label:12s} {e:6.0f} {d:.3e}")
print("wrote", out)
