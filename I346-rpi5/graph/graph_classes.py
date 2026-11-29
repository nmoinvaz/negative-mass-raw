#!/usr/bin/env python3
"""Graph of the convergence of the two classes of #346 to their balances (reads ../record/<run>/series.json).

    python3 graph_classes.py [run_03]    writes conical_classes_convergence.svg beside this script

Panel A: class 1 (F -> +-(3/2) T^(-1/2)), the largest of |F/F_bal - 1|, |P/P_bal - 1|, |Q/Q_bal - 1| against T = -ln(eta).
Panel B: class 2 (F -> infinity), |u + 2/5| = |P/F + 2/5| against T for the five starts.
Log axes are drawn as linear axes in log10 with decade labels (the vendored log ticks crowd over many decades).
Standard library only; data_graphs.py is the vendored canonical copy.
"""
import json
import math
import os
import sys

from data_graphs import (INK, INK_SOFT, SERIES, SHAPES, Svg, axes, better_hint, callout, caption, footnote, legend, marker)

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = sys.argv[1] if len(sys.argv) > 1 else "run_03"
RUNDIR = os.path.join(HERE, "..", "record", RUN)
data = json.load(open(os.path.join(RUNDIR, "series.json")))
commit = open(os.path.join(RUNDIR, "script_commit.txt")).read().strip()[:7]

W, X0, PW, PH = 860, 96, 640, 215
L = math.log10


def dec(v):
    """label of a log10 tick value"""
    return "1" if abs(v) < 1e-9 else f"1e{v:+.0f}".replace("+", "")


def pct_text(v):
    return f"{v * 100:.2g} %"


def dashed(svg, x1, y1, x2, y2, color=INK_SOFT, dash="5 4", width=1):
    svg.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash}"/>')


svg = Svg(W)
rows = []  # the table printed on stdout

# ---- panel A: class 1
y = caption(svg, 16, 24, "Class 1: F → ±(3/2) T^(−1/2), the saddle orbit found by shooting on P₀",
            "largest relative deviation of F, P, Q from the balance (3/2)T^(−1/2), cγT^(−γ−1), cγ(γ+1)T^(−γ−2); F₀ = −0.25 is the mirror of 0.25 and coincides with it")
pa = y + 4
xm, ym = axes(svg, X0, pa, PW, PH, (1.0, 7.0), (-7.0, 0.0), "depth T = −ln η", "|ratio to balance − 1|", xfmt=lambda v: dec(v), yfmt=lambda v: dec(v))
labels = {"0.5": "F₀ = 0.5", "0.25": "F₀ = 0.25 (and −0.25)", "0.1": "F₀ = 0.1"}
items = []
for slot, key in enumerate(("0.5", "0.25", "0.1")):
    pts = data["alg"][key]
    dev = [(T, max(abs(a - 1), abs(b - 1), abs(c - 1))) for T, a, b, c in pts]
    path = " ".join(f"{'M' if i == 0 else 'L'}{xm(L(T)):.1f} {ym(L(max(d, 1e-7))):.1f}" for i, (T, d) in enumerate(dev))
    svg.add(f'<path d="{path}" fill="none" stroke="{SERIES[slot]}" stroke-width="2"/>')
    at5 = next(p for p in pts if abs(p[0] - 1e5) < 1e-6)
    d5 = max(abs(at5[1] - 1), abs(at5[2] - 1), abs(at5[3] - 1))
    marker(svg, SHAPES[slot], xm(5.0), ym(L(d5)), SERIES[slot], f"{labels[key]}: T = 1e5, worst ratio deviation {d5:.3g}")
    items.append((labels[key], SERIES[slot]))
    rows.append(("class 1", labels[key], 1e5, d5))
dashed(svg, xm(1.0), ym(-2.0), xm(7.0), ym(-2.0))
svg.text(xm(7.0) - 4, ym(-2.0) + 15, "criterion: 1 %", size=11, fill=INK, anchor="end")
dashed(svg, xm(5.0), pa, xm(5.0), pa + PH, dash="2 4")
svg.text(xm(5.0) + 4, pa + PH - 6, "T = 10⁵", size=11, fill=INK)
dashed(svg, xm(3.0), ym(L(0.55)), xm(7.0), ym(L(0.55e-4)), color=SERIES[-1], dash="6 4", width=1.5)
svg.text(xm(3.0) + 6, ym(L(0.55)) - 8, "slope −1 (∝ 1/T)", size=11, fill=INK_SOFT)
worst = max(r[3] for r in rows if r[0] == "class 1")
callout(svg, xm(5.0), ym(L(worst)), f"{pct_text(worst)} worst of the three ratios", dx=34, dy=-34)
better_hint(svg, X0, pa, PW, PH, "right", label="closer", reverse=True)
legend(svg, X0 + PW, pa - 6, items)

# ---- panel B: class 2
top = pa + PH + 64
y = caption(svg, 16, top, "Class 2: F → ∞, F ~ c η^(−2/5), five starts, ln F integrated (F at T = 10⁵ is e^(4·10⁴))",
            "|u + 2/5| with u = P/F: the balance exponent is u → −2/5 and the approach is the η^(1/2) of the linearization; not drawn below 1e-30, where atol 1e-40 is near")
pb = y + 4
xm2, ym2 = axes(svg, X0, pb, PW, PH, (10.0, 150.0), (-30.0, 0.0), "depth T = −ln η", "|u + 2/5|", xfmt=lambda v: f"{v:g}", yfmt=lambda v: dec(v))
items2 = []
for slot, key in enumerate(data["big"]):
    pts = [(T, abs(d)) for T, d, _ in data["big"][key] if abs(d) > 1e-30 and T <= 150]
    path = " ".join(f"{'M' if i == 0 else 'L'}{xm2(T):.1f} {ym2(L(d)):.1f}" for i, (T, d) in enumerate(pts))
    svg.add(f'<path d="{path}" fill="none" stroke="{SERIES[slot]}" stroke-width="2"/>')
    for T, d in pts[::3]:
        marker(svg, SHAPES[slot % len(SHAPES)], xm2(T), ym2(L(d)), SERIES[slot], f"start (F₀, u₀) = ({key}): T = {T:.3g}, |u + 2/5| = {d:.3g}")
    f0, u0 = key.split(",")
    items2.append((f"({f0}, {u0})", SERIES[slot]))
    for Tq in (20.0, 40.0, 100.0):
        rows.append(("class 2", f"(F0, u0) = ({key})", Tq, abs(next(d for T, d, _ in data["big"][key] if abs(T - Tq) < 1e-9))))
a = 1e-10
dashed(svg, xm2(40.0), ym2(L(a)), xm2(130.0), ym2(L(a) - 90.0 / 2 * L(math.e)), color=SERIES[-1], dash="6 4", width=1.5)
svg.text(xm2(88.0), ym2(L(a) - 48.0 / 2 * L(math.e)) + 30, "e^(−T/2) = η^(1/2)", size=11, fill=INK_SOFT, anchor="middle")
t40 = next(d for T, d, _ in data["big"]["3,-0.4"] if abs(T - 40.0) < 1e-9)
callout(svg, xm2(40.0), ym2(L(abs(t40))), "T_ref = 40: c read here", dx=40, dy=-44)
better_hint(svg, X0, pb, PW, PH, "right", label="closer", reverse=True)
legend(svg, X0 + PW, pb - 6, items2)

height = footnote(svg, [f"conical_classes.py {commit} on wip/i346-conical-classes", "conical_eta0.py (#185)", f"record {RUN}"],
                  "rpi5-ubuntu, Raspberry Pi 5 (aarch64), Python 3.14, DOP853 rtol 1e-12", [], pb + PH + 44,
                  repo_url="https://github.com/nmoinvaz/negative-mass/issues/346")
out = os.path.join(HERE, "conical_classes_convergence.svg")
open(out, "w").write(svg.finish(height))
print(f"wrote {out}\n{'class':8} {'series':26} {'T':>10} {'value':>12}")
for r in rows:
    print(f"{r[0]:8} {r[1]:26} {r[2]:10.4g} {r[3]:12.4g}")
