#!/usr/bin/env python3
"""Graph of the l = 3 planted-mode diagnostics (README Addenda 4 and 5): distance of #501's solver's s_3a from #6's
value versus L (top), and the conditioning of M(s) versus L (bottom). Reads logs/ell3/*.log, prints both tables, writes
graph/l3_offset_vs_L.svg.   usage (from I528-rpi5):  python3 scripts/graph_l3_offset.py"""
import glob, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data_graphs import (INK, INK_SOFT, SERIES, SURFACE, Svg, axes, better_hint, caption, callout, dodge_markers,
                         footnote, host_specs, legend, marker)

REF3A = complex(-1.062289865e-07, 0.133217383804)
PAT = re.compile(r"NEWTON (\S+) .*? N=(\d+) L=([\d.]+) .*? start=(\S+)\s*converged=(\w+) its=(\d+) s = (\S+) (\S+)i")


def newton_rows():
    out = []
    for f in sorted(glob.glob("logs/ell3/D*.log")):
        for ln in open(f):
            m = PAT.search(ln)
            if m:
                tag, N, L, st, conv, its, re_, im_ = m.groups()
                out.append(dict(tag=tag, N=int(N), L=float(L), start=complex(st.replace("i", "j")),
                                conv=conv == "yes", s=complex(float(re_), float(im_))))
    return out


rows = [r for r in newton_rows() if abs(r["start"] - 0.1335j) < 1e-12 and not r["tag"].startswith(("D2", "D5"))]
pts = {0: {}, 1: {}, 2: {}}   # series -> L -> (dist, converged, N list)
for r in rows:
    d = abs(r["s"] - REF3A)
    if r["N"] == 541:
        pts[0][r["L"]] = (d, r["conv"], [541])
    if r["N"] == 9 * int(r["L"]) + 1 or (r["L"], r["N"]) == (50.0, 451.0):
        pts[1][r["L"]] = (d, r["conv"], [r["N"]])
    if r["L"] == 50.0 and r["tag"].startswith(("D6b", "D1_")):
        old = pts[2].get(50.0, (0, True, []))
        pts[2][50.0] = (max(old[0], d), old[1] and r["conv"], sorted(old[2] + [r["N"]]))
names = ["N = 541 (L varies)", "N = 9 L + 1 (L varies)", "L = 50, N from 341 to 841"]
print("| series | L | N | converged | dist to s_3a |\n|---|---|---|---|---|")
for i in (0, 1, 2):
    for L, (d, c, ns) in sorted(pts[i].items()):
        print(f"| {names[i]} | {L:g} | {','.join(map(str, ns))} | {'yes' if c else 'no (last iterate)'} | {d:.2e} |")

cond = []
for ln in open("logs/ell3/D8_cond.log"):
    m = re.match(r"D8 L=(\S+) N=(\d+) .*? raw sigma_n/sigma_1 \S+ sigma_\(n-1\)/sigma_1 (\S+) \| eq sigma_n/sigma_1 \S+ "
                 r"sigma_\(n-1\)/sigma_1 (\S+) \| rd (\S+)", ln)
    if m:
        cond.append((float(m.group(1)), int(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5))))
cond.sort()
print("\n| L | N | raw sigma_(n-1)/sigma_1 | equilibrated sigma_(n-1)/sigma_1 | rd |\n|---|---|---|---|---|")
for L, N, a, b, rd in cond:
    print(f"| {L:g} | {N} | {a:.2e} | {b:.2e} | {rd:.1e} |")

W, X, PW, PH = 780, 96, 590, 220
svg = Svg(W)
y0 = caption(svg, 16, 26, "Offset of the l = 3 mode from #6's value, versus box size L",
             "mini boson star, s_3a from start 0.1335 i. Circle: converged. Cross: last iterate of a Newton run that did not converge.")
legend(svg, X + PW, y0 - 4, [(n, SERIES[i]) for i, n in enumerate(names)])
xm, ym = axes(svg, X, y0 + 6, PW, PH, (30, 100), (5e-7, 1e-2, "log"), "box size L", "|s - s_3a (#6)|",
              xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.0e}".replace("e-0", "e-"))
better_hint(svg, X, y0 + 6, PW, PH, "right", label="closer", reverse=True)
yb = ym(1e-6)
svg.add(f'<line x1="{X}" y1="{yb:.1f}" x2="{X + PW}" y2="{yb:.1f}" stroke="{INK}" stroke-width="1" stroke-dasharray="5 4"/>')
svg.text(X + PW - 4, yb - 5, "bar 1e-6", size=10, fill=INK, anchor="end")
px = {i: {L: (xm(L), ym(d)) for L, (d, c, ns) in pts[i].items()} for i in pts}
dp = dodge_markers(px, step=7.0)
for i in pts:
    for L, (d, c, ns) in pts[i].items():
        x, y = dp[i][L]
        marker(svg, "diamond" if i == 2 else ("circle" if c else "cross"), x, y, SERIES[i],
               f"{names[i]}: L = {L:g}, N = {','.join(map(str, ns))}, {'converged' if c else 'not converged'}, {d:.2e}")
callout(svg, *dp[0][60.0], "5.9e-6 at L = 60", dx=-30, dy=-26)
callout(svg, *dp[0][70.0], "no start converges from L = 70", dx=35, dy=-22)

y1 = y0 + 6 + PH + 74
y1 = caption(svg, 16, y1, "Conditioning of M(s) at s = 0.1332 i, versus L (N = 9 L + 1)",
             "sigma_(n-1) / sigma_1 of the matrix Newton solves with (raw) and after row and column equilibration.")
legend(svg, X + PW, y1 - 4, [("raw M", SERIES[0]), ("equilibrated M", SERIES[1])])
xm2, ym2 = axes(svg, X, y1 + 6, PW, PH, (30, 100), (1e-16, 1e-4, "log"), "box size L", "sigma_(n-1) / sigma_1",
                xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.0e}".replace("e-0", "e-"))
better_hint(svg, X, y1 + 6, PW, PH, "right", label="better conditioned")
yt = ym2(1e-12)
svg.add(f'<line x1="{X}" y1="{yt:.1f}" x2="{X + PW}" y2="{yt:.1f}" stroke="{INK}" stroke-width="1" stroke-dasharray="5 4"/>')
svg.text(X + PW - 4, yt - 5, "1e-12 (declared threshold)", size=10, fill=INK, anchor="end")
for k, (shape, idx) in enumerate((("circle", 2), ("square", 3))):
    for c in cond:
        marker(svg, shape, xm2(c[0]), ym2(c[idx]), SERIES[k], f"{'raw' if k == 0 else 'equilibrated'}: L = {c[0]:g}, N = {c[1]}, {c[idx]:.2e}")
r70 = [c for c in cond if c[0] == 70][0]
callout(svg, xm2(70), ym2(r70[2]), "first L with no converged start", dx=-30, dy=34)

mach = host_specs()
height = footnote(svg, ["indep_polar501_count_ell3.py ecde5e5", "indep_polar501.py (#501, unmodified)",
                        "reference: #6 polish_zero_mini_l3_output.txt, main deafeb8"],
                  mach, ["points at L >= 70 are last iterates of Newton runs that did not converge, not zeros"],
                  y1 + 6 + PH + 46, repo_url="https://github.com/nmoinvaz/negative-mass-raw")
open("graph/l3_offset_vs_L.svg", "w").write(svg.finish(height))
print("\nwrote graph/l3_offset_vs_L.svg", file=sys.stderr)
