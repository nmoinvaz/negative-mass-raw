#!/usr/bin/env python3
"""Figure of #344: M - predicted at the held-out nine (N1 to N3, X1 to X3, Y1 to Y3) and at e12 against the departure threshold eps from 1e-4 to 2e-2, after refitting the frozen form over the fifteen (e12 in the fit)
and over the fourteen (e12 out) at each eps (h = 0.005). #323's eps (1e-3 to 2e-2) and this issue's (1e-4, 3e-4) are drawn together.
usage: python3 eps_below_graph.py [OUT.svg]     (numbers from the same functions as settled_mass_eps_below.py analyze; stored runs read from this raw clone)
Lines run through the fine grid (post hoc); marks are the declared eps (1e-4, 3e-4, 1e-3, 2e-3, 5e-3, 1e-2); 2e-2 is post hoc. Panels: reference reading and reference with B0's reading at the same eps subtracted (V3),
each over the fifteen and over the fourteen. In the fourteen's panels the pink line is e12's own miss under the fit that does not hold it.
The graph primitives are phase2/nonradial/data_graphs.py (the arriba graph-data skill's), unchanged."""
import os
import subprocess
import sys

import numpy as np

RAWDIR = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("NM_REPO", os.path.expanduser("~/Source/negative-mass-i344"))
sys.path.insert(0, os.path.join(REPO, "notes", "wormhole_evolution"))
sys.path.insert(0, os.path.join(REPO, "phase2", "nonradial"))
import data_graphs as dg                  # noqa: E402
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RAWDIR, "eps_below_graph.svg")
sys.argv = ["x"]
import settled_mass_eps_below as B        # noqa: E402

S = B.S
B.install_guard()
P, B0 = S.load("record")
Mv = {p["name"]: p["M"] for p in P}
epss = sorted(e_ for e_ in set(B.FINE) | set(B.NEW) | set(B.CTRL) | set(S.GRID_FINE) | set(S.GRID_EXT) if e_ <= 2e-2 * (1 + 1e-9))      # 1e-4 to 2e-2 (5e-2 is off the axis)
res, e12 = {}, {}
for eps in epss:
    R, _, _ = S.reading_sets(P, B0, eps)
    for fk, names in B.FITS.items():
        for k in ("REF", "REF-V3"):
            res[(eps, fk, k)] = S.scan(R[k], Mv, names, S.HELD)["res"]
    for k in ("REF", "REF-V3"):
        e12[(eps, k)] = S.scan(R[k], Mv, B.F14, ("e12",))["res"][0]
print("fit reading eps       " + "  ".join(S.HELD) + "  e12(14)")
for fk in B.FITS:
    for k in ("REF", "REF-V3"):
        for eps in epss:
            print(f"{fk} {k:7s} {eps:9.4g}  " + "  ".join(f"{x:+.2e}" for x in res[(eps, fk, k)]) + (f"  {e12[(eps, k)]:+.2e}" if fk == "14" else ""))

LIM = 5e-4                       # X's largest miss is 4.7e-4; Y at 1e-4 (2e-3) and the post hoc 2e-2, 5e-2 values lie beyond and are drawn at the frame (stated in the footnote)
clipped = sorted({e_ for (e_, fk, k), v in res.items() if float(np.max(np.abs(v))) > LIM})
print(f"y limit +-{LIM:.1e}; eps with values beyond it (drawn clipped at the frame): {[f'{x:g}' for x in clipped]}")
svg = dg.Svg(780)
X0, PW, PH = 92, 600, 150
y = 28
titles = {("REF", "15"): "reference reading, fit over the fifteen (e12 in)", ("REF", "14"): "reference reading, fit over the fourteen (e12 out)",
          ("REF-V3", "15"): "reference, B0's second-order part subtracted, fifteen (e12 in)", ("REF-V3", "14"): "reference, B0's second-order part subtracted, fourteen (e12 out)"}
SH = ("circle", "square", "triangle")
colors = {"N": dg.SERIES[-1], "X": dg.SERIES[1], "Y": dg.SERIES[0]}
E12C = dg.SERIES[4]
declared = tuple(sorted(set(B.NEW) | set(B.CTRL)))
for k in ("REF", "REF-V3"):
    for fk in ("15", "14"):
        y = dg.caption(svg, 16, y, f"M - predicted against the departure threshold: {titles[(k, fk)]}",
                       "h = 0.005; refit of the frozen form at each eps; dashed: the bar 6e-5; mark shape = member 1, 2, 3 of its group" + ("; pink: e12 under this fit" if fk == "14" else ""))
        leg = [("N1 to N3", colors["N"]), ("X1 to X3", colors["X"]), ("Y1 to Y3", colors["Y"])] + ([("e12", E12C)] if fk == "14" else [])
        dg.legend(svg, X0 + PW, y - 10, leg)
        xm, ym = dg.axes(svg, X0, y, PW, PH, (1e-4, 2e-2, "log"), (-LIM, LIM), "departure threshold eps", "M - predicted", xfmt=lambda v: f"{v:g}", yfmt=lambda v: "0" if abs(v) < 1e-12 else f"{v * 1e4:+.0f}e-4")
        yc = lambda v: ym(max(-LIM, min(LIM, v)))        # noqa: E731
        for s_ in (+6e-5, -6e-5):
            svg.add(f'<line x1="{X0}" y1="{ym(s_):.1f}" x2="{X0 + PW}" y2="{ym(s_):.1f}" stroke="{dg.INK_SOFT}" stroke-width="1" stroke-dasharray="5 4"><title>bar {s_:+.0e}</title></line>')
        svg.line(X0, ym(0.0), X0 + PW, ym(0.0), "#9aa0a6", 1)
        for q, nm in enumerate(S.HELD):
            G = nm[0]
            pts = " ".join(f"{xm(e_):.1f},{yc(res[(e_, fk, k)][q]):.1f}" for e_ in epss)
            svg.add(f'<polyline points="{pts}" fill="none" stroke="{colors[G]}" stroke-width="1.5" opacity="0.8"/>')
            for e_ in declared:
                dg.marker(svg, SH[q % 3], xm(e_), yc(res[(e_, fk, k)][q]), colors[G], f"{nm} at eps = {e_:g}: M - predicted = {res[(e_, fk, k)][q]:+.2e}")
        if fk == "14":
            pts = " ".join(f"{xm(e_):.1f},{yc(e12[(e_, k)]):.1f}" for e_ in epss)
            svg.add(f'<polyline points="{pts}" fill="none" stroke="{E12C}" stroke-width="1.5" stroke-dasharray="2 3"/>')
            for e_ in declared:
                dg.marker(svg, "diamond", xm(e_), yc(e12[(e_, k)]), E12C, f"e12 under the fourteen's fit at eps = {e_:g}: M - predicted = {e12[(e_, k)]:+.2e}")
        y += PH + 56
try:
    commit = subprocess.check_output(["git", "-C", REPO, "rev-parse", "--short", "HEAD"], text=True).strip()
except (subprocess.SubprocessError, OSError):
    commit = "?"
warn = ["marks are the declared eps (1e-4, 3e-4, 1e-3, 2e-3, 5e-3, 1e-2); the lines through the finer grid and 2e-2 are post hoc"]
if clipped:
    warn.append(f"values beyond +-{LIM * 1e4:.0f}e-4 at eps = {', '.join(f'{x:g}' for x in clipped)} are drawn at the frame")
height = dg.footnote(svg, [f"settled_mass_eps_below.py at negative-mass {commit}", "readings and refit: settled_mass_eps_scan.py (#323), speed #267, #255, WJ #314, V3 #296", "chain: #41 via #253", "member: #225 via #266",
                           "form: #295, frozen before the runs"], dg.host_specs(), warn, y + 10, repo_url="https://github.com/nmoinvaz/negative-mass")
open(out, "w").write(svg.finish(height))
print("wrote", out)
