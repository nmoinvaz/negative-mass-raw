#!/usr/bin/env python3
"""Graph of the I485-mac data (issue #485): `python3 ghost_dd_m48_graph.py` writes plan_sensitivity.svg beside this file, from the files beside it and I350-mac's cache.

    plan_sensitivity.svg   left: the Taylor segment plan of CLD's setup for the native D = 10 M 48 state against a relative perturbation of the state's low parts
                           (logs/dev_plan_sens_D10.log; total Taylor steps over the nine blocks);
                           right: the determinant of the wide U0 box (D = 10, l = 1) on the native state (plan A) against the rebuilt state (plan C, equal to 1e-21), at the points both runs
                           evaluated, |difference of ln|det||, ranked, at kt 36 (I350-mac's run against counts/m48_D10_R48a_kt36_l1_raw.jsonl) and at kt 60
                           (counts/m48_D10_N48_kt60_l1_raw.jsonl against counts/m48_D10_R48a_kt60_l1_raw.jsonl).
Prints the numbers as a table.
"""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from data_graphs import INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, caption, footnote, host_specs, legend, marker  # noqa: E402


def cache(path):
    d = {}
    for line in open(path):
        r = json.loads(line)
        d[(r["re"], r["im"])] = r
    return d


def diffs(a, b):
    out = []
    for k in sorted(set(a) & set(b)):
        out.append(abs(a[k]["lnabs"] - b[k]["lnabs"]))
    return sorted(out)


def main():
    base = open(os.path.join(HERE, "logs", "dev_plan_sens_D10.log")).read()
    own = [int(x) for x in re.search(r"own plan steps \[([\d, ]+)\]", base).group(1).split(",")]
    pts = []
    for m in re.finditer(r"eps (\S+) seed (\d): steps \[([\d, ]+)\]", base):
        eps = float(m.group(1))
        if eps > 0:
            pts.append((eps, int(m.group(2)), sum(int(x) for x in m.group(3).split(","))))
    a36 = cache(os.path.join(HERE, "..", "I350-mac", "counts", "cnt_D10_M48_U0wide_l1_raw.jsonl"))
    c36 = cache(os.path.join(HERE, "counts", "m48_D10_R48a_kt36_l1_raw.jsonl"))
    a60 = cache(os.path.join(HERE, "counts", "m48_D10_N48_kt60_l1_raw.jsonl"))
    c60 = cache(os.path.join(HERE, "counts", "m48_D10_R48a_kt60_l1_raw.jsonl"))
    d36, d60 = diffs(a36, c36), diffs(a60, c60)
    W, PW, PH, Y = 1010, 380, 300, 118
    svg = Svg(W)
    caption(svg, 16, 24, "The Taylor segment plan follows the state's noise; the kt 36 determinant follows the plan, the kt 60 one does not",
            "D = 10, l = 1, M 48: native state (plan A) and the state rebuilt from M 64 (equal to 1e-21, plan C)")
    # left: total steps against the perturbation
    X1 = 90
    # the shared log axis puts a tick at 1, 2, 5 of every decade (16 decades here): plot log10 on a linear axis instead
    xmap, ymap = axes(svg, X1, Y, PW, PH, (-31, -19), (25, 60), "log10 of the relative perturbation of the state's low parts", "Taylor steps over the 9 blocks",
                      xfmt=lambda v: f"1e{int(v)}", yfmt=lambda v: f"{v:g}")
    svg.text(X1, Y - 10, "plan against a perturbation of the state", size=12, fill=INK, weight="bold")
    better_hint(svg, X1, Y, PW, PH, "right", label="more steps*", reverse=True)
    svg.add(f'<line x1="{X1}" y1="{ymap(sum(own)):.1f}" x2="{X1 + PW}" y2="{ymap(sum(own)):.1f}" stroke="{INK_SOFT}" stroke-dasharray="5 4"/>')
    svg.text(X1 + PW - 6, ymap(sum(own)) - 6, f"unperturbed: {sum(own)}", size=11, fill=INK_SOFT, anchor="end")
    print(f"{'eps':>8} {'seed':>5} {'steps':>6}")
    for eps, seed, n in pts:
        marker(svg, "square", xmap(math.log10(eps)), ymap(n), SERIES[0], f"eps {eps:.0e}, seed {seed}: {n} steps (unperturbed {sum(own)})")
        print(f"{eps:>8.0e} {seed:>5} {n:>6}")
    # right: ranked differences
    X2 = 590
    xm, ym = axes(svg, X2, Y, PW, PH, (0, max(len(d36), len(d60)) + 2), (-16, 1), "point of the box (ranked by the difference)", "log10 |ln|det| native - ln|det| rebuilt|",
                  xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"1e{int(v)}")
    svg.text(X2, Y - 10, "determinant at the points both runs evaluated", size=12, fill=INK, weight="bold")
    better_hint(svg, X2, Y, PW, PH, "right", label="closer*", reverse=True)
    print(f"\n{'kt':>4} {'points':>7} {'max |dln|':>12} {'median':>12} {'min':>12}")
    for name, d, color, shape in (("kt 36", d36, SERIES[1], "diamond"), ("kt 60", d60, SERIES[2], "circle")):
        for i, v in enumerate(d):
            marker(svg, shape, xm(i + 1), ym(math.log10(max(v, 1e-16))), color, f"{name}: rank {i + 1}, |difference| {v:.2e}")
        print(f"{name:>4} {len(d):>7} {d[-1]:>12.2e} {d[len(d) // 2]:>12.2e} {d[0]:>12.2e}")
    callout(svg, xm(len(d36)), ym(math.log10(d36[-1])), f"kt 36: up to {d36[-1]:.1f}", dx=-60, dy=70)
    callout(svg, xm(len(d60)), ym(math.log10(max(d60[-1], 1e-16))), f"kt 60: at most {d60[-1]:.0e}", dx=-80, dy=30)
    legend(svg, W - 20, 78, [("kt 36 (the production order)", SERIES[1]), ("kt 60", SERIES[2])])
    h = footnote(svg, ["ghost_dd_m48_plan.py --sens (crate ghost_dd, CLD pin 794247c8, `Solver.plan(zh, zl, 1e-32, 0.05)`); counts/m48_D10_*_raw.jsonl and I350-mac's cnt_D10_M48_U0wide_l1_raw.jsonl"],
                 host_specs(), ["* more steps = a finer plan; closer = the determinants agree", "the plan follows the state's last bits (1e-30 changes it)", "0.0 drawn at 1e-16"], Y + PH + 60,
                 "https://github.com/nmoinvaz/negative-mass-raw/tree/main/I485-mac")
    open(os.path.join(HERE, "plan_sensitivity.svg"), "w").write(svg.finish(h))


if __name__ == "__main__":
    main()
