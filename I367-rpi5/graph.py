"""Graph the ratio at the wall dip against alpha_0, from axial_compact_output.txt beside this file."""
import os

import data_graphs as dg

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "https://github.com/nmoinvaz/negative-mass"

text = open(os.path.join(HERE, "axial_compact_output.txt")).read()
table = text.split("Away from the centre")[1].split("Failed:")[0].splitlines()[2:]
rows = [(float(f[0]), float(f[2])) for f in (line.split() for line in table) if f]
assert len(rows) == 35
series = [(f"l = {l}", [(a, 1 + B / (l * (l + 1))) for a, B in rows]) for l in (2, 3)]

print("alpha_0   dip B    l=2      l=3")
for (a, B), (_, r2), (_, r3) in zip(rows, series[0][1], series[1][1]):
    print(f"{a:.6f}  {B:.4f}  {r2:.5f}  {r3:.5f}")

svg = dg.Svg(720)
top = dg.caption(svg, 16, 24, "Axial potential over the centrifugal term at its dip in the wall, 35 compact phantom stars",
                 "1.0 is the limit at r = 0 and at infinity. The issue's bar is 1 - 1e-6 (dashed); stability needs > 0.")
xm, ym = dg.axes(svg, 72, top, 620, 300, (1.0, 4.1), (0.95, 1.5), "central lapse alpha_0",
                 "r^2 V_ax / (alpha^2 l(l+1))", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.2f}")
svg.add(f'<line x1="{xm(1.0):.1f}" y1="{ym(1 - 1e-6):.1f}" x2="{xm(4.1):.1f}" y2="{ym(1 - 1e-6):.1f}" '
        f'stroke="{dg.INK_SOFT}" stroke-width="1.5" stroke-dasharray="5 4"/>')
for slot, (label, pts) in enumerate(series):
    color = dg.SERIES[slot]
    path = " ".join(f"{xm(a):.1f},{ym(v):.1f}" for a, v in pts)
    svg.add(f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="1.5"/>')
    for a, v in pts:
        dg.marker(svg, dg.SHAPES[slot], xm(a), ym(v), color, f"{label}, alpha_0 = {a:.6f}: {v:.5f}")
dg.legend(svg, 692, 62, [(label, dg.SERIES[k]) for k, (label, _) in enumerate(series)])
a0, v0 = series[0][1][0]
dg.callout(svg, xm(a0), ym(v0), f"closest at l = 2: {v0:.4f}, alpha_0 = {a0:.2f}", dx=40, dy=-90)
height = dg.footnote(svg, ["axial_compact.py (07877d0)", "numerical evidence, grid minima"], dg.host_specs() or "Raspberry Pi 5, 8 GB, Ubuntu", [],
                     top + 344, REPO)
open(os.path.join(HERE, "axial_dip.svg"), "w").write(svg.finish(height))
