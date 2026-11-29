"""Digits of agreement of every derived master of weight <= 8 with the quadrature, by weight.
python3 graph_digits.py STATS.json OUT.svg
STATS.json is the --stats file of order9_reduce.py num: per master its weight, the digits of agreement of its closed form
(Euler-sum closure) with the quadrature on record grid 1 ("sol") and the digits the two record grids agree to ("grid")."""
import json
import sys

from data_graphs import SERIES, Svg, axes, better_hint, callout, footnote, host_specs, legend, marker

FREE = ["lt^2*th*C*P12", "lt^3*C*K2", "lt^3*th^3*C", "lt^4*th*K2", "lt^5*D3", "lt^5*th*C"]
stats = json.load(open(sys.argv[1]))
rows = sorted((v["w"], k, v["sol"], v.get("grid")) for k, v in stats.items() if "w" in v)
W, H, X0, Y0, PW, PH = 760, 330, 76, 56, 640, 220
svg = Svg(W)
svg.text(16, 22, "Closed forms of the 270 masters of weight <= 8 against the quadrature", size=14, fill="#0b0b0b", weight="bold")
svg.text(16, 40, "one marker per master; the two record grids differ in node count, panel width and tail cutoff", size=11)
ymin, ymax = 112.0, 124.0
xmap, ymap = axes(svg, X0, Y0, PW, PH, (-0.5, 8.5), (ymin, ymax), "weight of the master (integrand)", "digits of agreement",
                  xfmt=lambda v: str(int(v)) if v == int(v) and 0 <= v <= 8 else "", yfmt=lambda v: f"{v:.0f}")
sol_pts, grid_pts, names = {}, {}, {}
per_w = {}
for w, name, sol, grid in rows:
    per_w.setdefault(w, []).append((name, sol, grid))
for w, items in per_w.items():
    for q, (name, sol, grid) in enumerate(items):
        dx = (q - (len(items) - 1) / 2) * min(3.2, 56.0 / max(len(items), 1))
        sol_pts[(w, q)] = (xmap(w) - 8 + dx, ymap(max(min(sol, ymax - 0.1), ymin + 0.1)))
        if grid is not None:
            grid_pts[(w, q)] = (xmap(w) + 8 + dx, ymap(max(min(grid, ymax - 0.1), ymin + 0.1)))
        names[(w, q)] = (name, sol, grid)
for key, (x, y) in sol_pts.items():
    name, sol, grid = names[key]
    marker(svg, "circle", x, y, SERIES[0], f"{name}: {sol:.1f} digits against grid 1")
for key, (x, y) in grid_pts.items():
    name, sol, grid = names[key]
    marker(svg, "diamond", x, y, SERIES[1], f"{name}: {grid:.1f} digits between the two grids")
better_hint(svg, X0, Y0, PW, PH, "right", label="more digits")
worst = min(rows, key=lambda r: r[2])
callout(svg, *sol_pts[(worst[0], [n for n, _, _ in per_w[worst[0]]].index(worst[1]))], f"fewest: {worst[2]:.1f} ({worst[1]}, w={worst[0]})", dx=-110, dy=46)
legend(svg, X0 + PW - 8, ymap(112.7), [("circle: closed form against grid 1", SERIES[0]), ("diamond: grid 1 against grid 2", SERIES[1])])
free = [f"{n} {stats[n]['sol']:.1f}" for n in FREE if n in stats]
svg.text(16, Y0 + PH + 56, "free weight-8 masters (left free by the system without Euler sums), digits against grid 1:", size=10)
svg.text(16, Y0 + PH + 70, ", ".join(free[:3]) + ",", size=10)
svg.text(16, Y0 + PH + 84, ", ".join(free[3:]), size=10)
warn = ["quadrature tail cutoff limits both grids to about 118 digits; the markers at weight 8 are the lowest"]
h = footnote(svg, ["order9_reduce.py num (#378)", "grids (80, 1/4, 34, 145) and (96, 1/3, 36, 150)"], host_specs(), warn, Y0 + PH + 100,
             repo_url="https://github.com/nmoinvaz/negative-mass-raw")
open(sys.argv[2], "w").write(svg.finish(h))
print("weight  masters  worst digits vs quadrature  worst digits between grids")
for w in sorted(per_w):
    its = per_w[w]
    print(f"{w:6d}  {len(its):7d}  {min(s for _, s, _ in its):27.1f}  {min(g for _, _, g in its if g is not None):26.1f}")
