#!/usr/bin/env python3
"""Graphs of the #440 runs: (a) the height of f_k's relation against the capacity of the PSLQ bases, (b) PSLQ time against the vector length,
(c) the independent check X6 (#195's W^2) against its bar and two controls.

    python3 order10_graph.py            (writes order10_graph.svg beside this file, prints the same numbers as a table)

Reads the logs of the runs of record in this folder (run_05_values_remainder.log, run_06a_pslq_F.log, dev_13_planted_pslq_F_X1.log,
run_06x_planted_X2.log, run_06x_planted_X3.log, ctl_t1_wrong_c10.log, ctl_t1_wrong_Om7.log). The heights of f4 .. f8 are those printed in omega7.md.
Standard library only (data_graphs.py is the vendored canonical copy).
"""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data_graphs import (INK, INK_SOFT, SERIES, Svg, axes, callout, caption, dodge_markers, footnote,  # noqa: E402
                         host_specs, legend, marker)


def rd(name):
    return open(os.path.join(HERE, name)).read()


# ---- (a) heights: f4 .. f8 from omega7.md ("Recommended tasks"), f9 from the F8 relation of run_06a ----
HEIGHTS = {4: 1.7e4, 5: 4.7e5, 6: 2.3e7, 7: 2.76e9, 8: 2.93e10}
rel = [int(v) for v in re.search(r"REAL F8: FOUND \(counts\) relation \[([-\d, ]+)\]", rd("run_06a_pslq_F.log")).group(1).split(",")]
HEIGHTS[9] = float(max(abs(v) for v in rel))
CAP = {}
for b, fn in (("X1", "dev_13_planted_pslq_F_X1.log"), ("X2", "run_06x_planted_X2.log"), ("X3", "run_06x_planted_X3.log")):
    CAP[b] = float(re.search(rf"PX{b[1]}: .*?, H = (\d+), d = 640", rd(fn)).group(1))

# ---- (b) PSLQ times at d = 640: planted relation recovered, and the real "not found" runs ----
PL = {}
for fn in ("run_06a_pslq_F.log", "dev_13_planted_pslq_F_X1.log", "run_06x_planted_X2.log", "run_06x_planted_X3.log"):
    for m in re.finditer(r"P[FX]\w+: (F\d+m?|X\d) = \{.*?\}, n = (\d+), H = \d+, d = 640: planted relation .*? recovered: True \((\d+) s\)", rd(fn)):
        if fn.startswith("dev_13") and m.group(1) != "X1":
            continue                                          # dev_13 is PX1's run of record; its PF lines repeat run_06a's
        PL[m.group(1)] = (int(m.group(2)), int(m.group(3)))
NF = {m.group(1): int(m.group(2)) for m in re.finditer(r"REAL (F\d+m?): not found at H = \d+ \((\d+) s\)", rd("run_06a_pslq_F.log"))}
LEN = {b: PL[b][0] for b in PL}
pts = sorted((n, t, b) for b, (n, t) in PL.items() if t >= 1 and n >= 10)
lx = [math.log(n) for n, _, _ in pts]
ly = [math.log(t) for _, t, _ in pts]
mx, my = sum(lx) / len(lx), sum(ly) / len(ly)
SLOPE = sum((a - mx) * (b - my) for a, b in zip(lx, ly)) / sum((a - mx) ** 2 for a in lx)


# ---- (c) X6 ----
def x6(fn, grid="G1"):
    line = next(ln for ln in rd(fn).split("\n") if ln.startswith(("PASS    X6", "FAIL    X6")))
    seg = re.search(rf"{grid}: ((?:K = \d+ [\d.e+-]+(?:, )?)+)", line).group(1)
    return [(int(k), float(v)) for k, v in re.findall(r"K = (\d+) ([\d.e+-]+)", seg)]


X6 = {"G1": x6("run_05_values_remainder.log", "G1"), "G2": x6("run_05_values_remainder.log", "G2"),
      "wrong_c10": x6("ctl_t1_wrong_c10.log"), "wrong_Om7": x6("ctl_t1_wrong_Om7.log")}
BAR = 1e-10

# ---- stdout: the same numbers ----
print("(a) height of the integer vector of f_k's relation (f4 .. f8: omega7.md; f9: run_06a F8):")
for k, h in HEIGHTS.items():
    print(f"  f{k}: {h:.3g}" + (f"   x{h / HEIGHTS[k - 1]:.3g} on f{k - 1}" if k - 1 in HEIGHTS else ""))
print("  capacity H of the bases with ln 2 at d = 640: " + ", ".join(f"{b} {h:.0e}" for b, h in CAP.items()))
print("(b) PSLQ at d = 640 (vector length, seconds): planted relation recovered: " + ", ".join(f"{b} ({n}, {t})" for b, (n, t) in PL.items()))
print("    real run, not found: " + ", ".join(f"{b} {t} s" for b, t in NF.items()) + f"; log-log slope of the planted times for length >= 10: {SLOPE:.2f}")
print("(c) X6 |Omega8 - extrapolation of #195's W^2| by window K:")
for name, v in X6.items():
    print(f"  {name:10s} " + ", ".join(f"K={k} {x:.1e}" for k, x in v))
print(f"  bar {BAR:g}")

# ---- the chart ----
W = 780
svg = Svg(W)
svg.text(16, 26, "#440: the order-10 relation of f₉, what PSLQ could hold, and the check that sees Ω₈", size=14, fill=INK, weight="bold")
px, pw, ph = 96, 580, 210

# (a)
py = caption(svg, 16, 54, f"(a) The height of f_k's relation grew by {HEIGHTS[9] / HEIGHTS[8]:.0f} at k = 9",
             "largest |coefficient| of the integer vector (log scale) against the height H each PSLQ basis holds at d = 640 digits (dashed).")
xm, ym = axes(svg, px, py, pw, ph, (3.5, 9.5), (3, 17), "order k (f_k, the coefficient of ε^k in F)", "height of the relation",
              xfmt=lambda v: str(int(v)) if v == int(v) else "", yfmt=lambda v: f"1e{int(v)}")
ser = [(xm(k), ym(math.log10(h))) for k, h in HEIGHTS.items()]
svg.add('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in ser) + f'" fill="none" stroke="{SERIES[0]}" stroke-width="2"/>')
for (k, h), (x, y) in zip(HEIGHTS.items(), ser):
    marker(svg, "circle", x, y, SERIES[0], f"f{k}: height {h:.3g}")
for (b, h), col in zip(CAP.items(), (SERIES[2], SERIES[3], SERIES[1])):
    y = ym(math.log10(h))
    svg.add(f'<line x1="{px}" y1="{y:.1f}" x2="{px + pw}" y2="{y:.1f}" stroke="{col}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    svg.text(px + 6, y - 5, f"{b} holds H = {h:.0e}".replace("e+", "e"), size=11, fill=INK)
callout(svg, *ser[-1], f"f₉: {HEIGHTS[9]:.3g}; X2, X3 not run (height above their H)".replace("e+", "e"), dx=-30, dy=-30)
callout(svg, *ser[-2], f"f₈: {HEIGHTS[8]:.3g}".replace("e+", "e"), dx=-40, dy=52)

# (b)
py2 = caption(svg, 16, py + ph + 62, f"(b) PSLQ time grows as length^{SLOPE:.1f}",
              "seconds to recover the planted relation at d = 640 digits (one process, nice 10, a loaded machine); the real runs that found nothing are shown for comparison.")
ph2 = 210
xm2, ym2 = axes(svg, px, py2, pw, ph2, (5, 70, "log"), (0, 4.5), "length of the vector (the constants and f₉)", "wall time (s)",
                xfmt=lambda v: f"{v:g}", yfmt=lambda v: {0: "1", 1: "10", 2: "100", 3: "1000", 4: "10⁴"}.get(int(v), "") if v == int(v) else "")
for b, (n, t) in PL.items():
    if t >= 1:
        marker(svg, "circle", xm2(n), ym2(math.log10(t)), SERIES[0], f"{b}: planted relation recovered, length {n}, {t} s")
for b, t in NF.items():
    n = LEN[b]
    if t >= 1:
        marker(svg, "diamond", xm2(n), ym2(math.log10(t)), SERIES[1], f"{b}: real f9, not found, length {n}, {t} s")
legend(svg, px + pw, py2 - 12, [("planted relation recovered", SERIES[0]), ("real f₉, not found", SERIES[1])])
callout(svg, xm2(PL["X3"][0]), ym2(math.log10(PL["X3"][1])), f"X3: {PL['X3'][1] / 3600:.1f} h", dx=-40, dy=-34)

# (c)
py3 = caption(svg, 16, py2 + ph2 + 62, "(c) X6 is the check that sees an error of Ω₈ at the 1e−3 level",
              "|Ω₈ − the extrapolation in 1/s of #195's 64 values of W²| for windows of the K largest s, against its bar; the controls change c₁₀ and Ω₇ and are caught.")
ph3 = 210
xm3, ym3 = axes(svg, px, py3, pw, ph3, (10, 48), (-16, -1), "window K (the largest s of #195's W²)", "|difference| (absolute)",
                xfmt=lambda v: str(int(v)) if v == int(v) else "", yfmt=lambda v: f"1e{int(v)}")
names = [("G1", SERIES[0], "circle", "G1 (nominal)"), ("G2", SERIES[1], "square", "G2 (nominal)"),
         ("wrong_c10", SERIES[2], "triangle", "control: wrong c₁₀"), ("wrong_Om7", SERIES[3], "cross", "control: wrong Ω₇ input")]
slot = {i: {k: (xm3(k), ym3(math.log10(v))) for k, v in X6[nm]} for i, (nm, _, _, _) in enumerate(names)}
slot = dodge_markers(slot)
for i, (nm, col, shp, _) in enumerate(names):
    ks = sorted(slot[i])
    svg.add('<polyline points="' + " ".join(f"{xm3(k):.1f},{slot[i][k][1]:.1f}" for k in ks) + f'" fill="none" stroke="{col}" stroke-width="1.5"/>')
    for k, v in X6[nm]:
        marker(svg, shp, slot[i][k][0], slot[i][k][1], col, f"{nm}, K = {k}: {v:.2e}")
yb = ym3(math.log10(BAR))
svg.add(f'<line x1="{px}" y1="{yb:.1f}" x2="{px + pw}" y2="{yb:.1f}" stroke="{SERIES[-1]}" stroke-width="1.5" stroke-dasharray="6 4"/>')
svg.text(px + pw - 4, yb - 5, "bar 1e−10 (set before the grids)", size=11, fill=INK, anchor="end")
legend(svg, px + pw, py3 - 12, [(lab, col) for _, col, _, lab in names])

h = footnote(svg, ["order10.py f05c491 (wip/i440-omega8)", "raw I440-dh610: run_05, run_06a, run_06x_*, dev_13, ctl_t1_*", "heights of f₄ … f₈: omega7.md"], host_specs(),
             ["machine shared with another project (load 17 to 20 of 20 threads): times are wall time and unrepresentative of an idle machine"],
             py3 + ph3 + 44, "https://github.com/nmoinvaz/negative-mass")
open(os.path.join(HERE, "order10_graph.svg"), "w").write(svg.finish(h))
print("wrote", os.path.join(HERE, "order10_graph.svg"))
