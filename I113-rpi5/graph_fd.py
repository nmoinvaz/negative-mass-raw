"""Plain FD root against shooting, old grid and wall grid: python graph_fd.py [FOLDER] (default: this folder).

Reads FOLDER/fd_wall.jsonl (the cache of phantom_fd.py: grid "wall", no mutation), ../I10-rpi5/modes.jsonl (shooting roots)
and ../I10-rpi5/fd.json (#10's old-grid values); writes FOLDER/fd_convergence.svg and prints the numbers as a table.
"""
import json
import math
import os
import sys

from data_graphs import (INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, caption, dodge_markers, footnote, host_specs,
                         legend, marker)

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = sys.argv[1] if len(sys.argv) > 1 else HERE
I10 = os.path.join(HERE, "..", "I10-rpi5")
STARS = (1.5, 2.0, 3.0)
REPO = "https://github.com/nmoinvaz/negative-mass"

shoot = {round(r["alpha_c"], 4): r["roots"][0] for r in map(json.loads, open(os.path.join(I10, "modes.jsonl"))) if r["roots"]}
wall = {a: {} for a in STARS}
for ln in open(os.path.join(FOLDER, "fd_wall.jsonl")):
    r = json.loads(ln)
    if r["grid"] == "wall" and r["mutate"] is None and r["lowest"] is not None:
        wall[r["alpha_c"]][r["n"]] = r["lowest"]
old = {r["alpha_c"]: {int(n): v for n, v in r["fd"].items()} for r in json.load(open(os.path.join(I10, "fd.json")))["stars"]}


def err(a, v):
    return abs(v - shoot[round(a, 4)]) / shoot[round(a, 4)]


series = []
for k, a in enumerate(STARS):
    if wall[a]:
        series.append((f"α₀ = {a}, wall grid", k, "circle", {n: err(a, v) for n, v in sorted(wall[a].items())}))
for a in STARS:
    if a in old:
        series.append((f"α₀ = {a}, old grid (#10)", STARS.index(a), "square", {n: err(a, v) for n, v in sorted(old[a].items())}))

print("| series | n | |plain FD root - shooting| / shooting |\n|---|---|---|")
for name, _, _, d in series:
    for n, e in d.items():
        print(f"| {name} | {n} | {e:.3e} |")

W, X, Y, PW, PH = 760, 90, 78, 560, 330
svg = Svg(W)
caption(svg, 16, 24, "FD lowest real σ² against the shooting root: wall-mapped grid and the old grid",
        "relative error of the plain root, no extrapolation; dashed: order 2 and the F3 limit 1%")
allv = [e for _, _, _, d in series for e in d.values()]
lo, hi = 10 ** math.floor(math.log10(min(allv) / 1.5)), 10 ** math.ceil(math.log10(max(allv) * 1.5))
xmap, ymap = axes(svg, X, Y, PW, PH, (200, 1000, "log"), (lo * 100, hi * 100, "log"), "grid points n (pencil size 4n)",
                  "relative error of the plain root vs shooting (%)", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
better_hint(svg, X, Y, PW, PH, "right", label="lower error", reverse=True)
svg.add(f'<line x1="{X}" y1="{ymap(1.0):.1f}" x2="{X + PW}" y2="{ymap(1.0):.1f}" stroke="{INK}" stroke-width="1" '
        f'stroke-dasharray="6 4"/>')
svg.text(X + PW - 4, ymap(1.0) - 5, "F3: 1%", size=11, fill=INK, anchor="end")
n0, e0 = 400, 0.6
svg.add(f'<line x1="{xmap(n0):.1f}" y1="{ymap(e0 * 100):.1f}" x2="{xmap(800):.1f}" y2="{ymap(e0 * 100 * (n0 / 800) ** 2):.1f}" '
        f'stroke="{INK_SOFT}" stroke-width="1" stroke-dasharray="3 3"/>')
svg.text(xmap(n0) + 4, ymap(e0 * 100) - 6, "slope −2", size=11, fill=INK_SOFT)
pts = {}
for i, (name, k, shape, d) in enumerate(series):
    pts[i] = {n: (xmap(n), ymap(e * 100)) for n, e in d.items()}
dod = dodge_markers(pts)
for i, (name, k, shape, d) in enumerate(series):
    seq = sorted(d)
    svg.add('<polyline fill="none" stroke="{}" stroke-width="1.5" points="{}"/>'.format(
        SERIES[k], " ".join(f"{xmap(n):.1f},{ymap(d[n] * 100):.1f}" for n in seq)))
    for n in seq:
        x, y = dod[i][n]
        marker(svg, shape, x, y, SERIES[k], f"{name}, n = {n}: {d[n] * 100:.4g}%")
w3 = [s for s in series if s[0].startswith("α₀ = 3.0, wall")]
if w3 and max(w3[0][3]) >= 800:
    n = max(w3[0][3]); callout(svg, xmap(n), ymap(w3[0][3][n] * 100), f"α₀ = 3.0, n = {n}: {w3[0][3][n] * 100:.2g}%", dx=-40, dy=40)
legend(svg, X + PW, Y - 8, [(f"α₀ = {a}", SERIES[k]) for k, a in enumerate(STARS)] + [("circles: wall grid, squares: old grid", INK_SOFT)])
foot = footnote(svg, ["phantom_fd.py 8757a4b", "shooting roots, old grid: I10-rpi5"],
                host_specs() or "rpi5: Raspberry Pi 5, 8 GB, 1 thread",
                [], Y + PH + 50, REPO)
open(os.path.join(FOLDER, "fd_convergence.svg"), "w").write(svg.finish(foot))
print(f"wrote {os.path.join(FOLDER, 'fd_convergence.svg')}")
