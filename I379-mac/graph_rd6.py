"""RD6 of #379 (the quadrature of G_9's Laurent integrand against sum B[F] + the quadrature of I_final) by the cutoff V of the grid.
python3 graph_rd6.py LOG [LOG ...] OUT.svg
The LOGs are the diag_*.log of omega7_g9_diag.py; only the lines of grid (N 40, w 1/2) at 140 digits, Omega_7 = 0, grid constants, are used."""
import re
import sys

from data_graphs import SERIES, Svg, axes, better_hint, callout, footnote, host_specs, marker

pat = re.compile(r"RD6 on \(N 40, w 1/2, V (\d+), 140 digits\) at Omega_7 = 0: grid constants: (-?[\d.]+) digits")
pts = {}
for p in sys.argv[1:-1]:
    for line in open(p):
        m = pat.search(line)
        if m:
            pts[int(m.group(1))] = max(float(m.group(2)), 0.0)
Vs = sorted(pts)
W, H, X0, Y0, PW, PH = 760, 330, 76, 56, 600, 220
svg = Svg(W)
svg.text(16, 22, "RD6 of #379 by the cutoff V of the quadrature grid", size=14, fill="#0b0b0b", weight="bold")
svg.text(16, 40, "G_9 at Omega_7 = 0: quadrature of the integrand against sum B[F] + quadrature of I_final (N 40, w 1/2, 140 digits)", size=11)
xmap, ymap = axes(svg, X0, Y0, PW, PH, (6.0, 26.0), (0.0, 50.0), "cutoff V of the grid (u = tan(theta) reaches e^(V^2/2))",
                  "digits of agreement", xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}")
for v in Vs:
    marker(svg, "circle", xmap(v), ymap(pts[v]), SERIES[0], f"V = {v}: {pts[v]:.1f} digits")
nom = 18
ymax = max(pts.values())
callout(svg, xmap(nom), ymap(pts[nom]), f"nominal V = 18: {pts[nom]:.1f} (bar 30)", dx=60, dy=-28)
callout(svg, xmap(16), ymap(pts[16]), f"best V = 16: {pts[16]:.1f}", dx=-100, dy=-12)
better_hint(svg, X0, Y0, PW, PH, "right", label="more digits")
h = footnote(svg, ["omega7_g9_diag.py (#379), diag_01 .. diag_04"], host_specs(),
             ["RD6 rises to V = 16 and falls from V = 18; the cause of the fall is not established"], Y0 + PH + 56,
             repo_url="https://github.com/nmoinvaz/negative-mass-raw")
open(sys.argv[-1], "w").write(svg.finish(h))
print("V   digits")
for v in Vs:
    print(f"{v:2d}  {pts[v]:6.1f}")
