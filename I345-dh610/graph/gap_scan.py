#!/usr/bin/env python3
"""#345: relative gap g between the followed root of the cubic in F'' and its nearest neighbor, along the Taylor walk W
below the crossing of F^2 = eta^2 + 1, at the three points of #185 section 5.

Run from this folder: python3 gap_scan.py   (reads ../real/real*_W.json, writes gap_scan.svg, prints the table)
Point 3 is point 2 with F -> -F; its curve lies on point 2's.
"""
import json, math, os, re
from data_graphs import (Svg, SERIES, INK, INK_SOFT, axes, marker, callout, legend, caption, footnote, host_specs)

HERE = os.path.dirname(os.path.abspath(__file__))
REAL = os.path.join(os.path.dirname(HERE), "real")
POINTS = [("real1", "(1.5, 3000)"), ("real2", "(2, 3000)"), ("real3", "(-2, -3000)")]

rows = {}
for key, name in POINTS:
    path = os.path.join(REAL, f"{key}_W.json")
    if os.path.exists(path):
        j = json.load(open(path))
        if "trace" in j:
            head = next(open(os.path.join(REAL, f"{key}_WLARS.txt")))
            j["d_t"] = re.search(r"kappa_z/eta ([0-9.e+-]+)", head).group(1)
            rows[key] = (name, j)

print("point         d_t         g_min       d at g_min  kappa at g_min  T~ at g_min  g at 1e-3")
for key, (name, j) in rows.items():
    g, last = j["gmin"], j["last"]
    print(f"{name:13s} {float(j['d_t']):.5e}  {float(g['g']):.4e}  {float(g['d']):.5e}  {float(g['kap']):.5e}  {float(g['Tt']):.3e}  {float(last['g']):.4f}")

W, X, Y, PW, PH = 760, 96, 74, 600, 330
svg = Svg(W)
y0 = caption(svg, 16, 22, "Gap between the followed root of F'' and its nearest neighbor, below the crossing",
             "relative gap g = |w1 - w2| / (|w1| + |w2|) along the Taylor walk W, d = eta_kappa - eta; dashed lines mark kappa_z / eta")
xm, ym = axes(svg, X, Y, PW, PH, (1e-9, 1e-3, "log"), (1e-4, 2.0, "log"), "distance below the crossing d = eta_kappa - eta",
              "relative root gap g", xfmt=lambda v: f"{v:.0e}" if round(math.log10(v), 6) % 1 == 0 else "",
              yfmt=lambda v: f"{v:.0e}" if round(math.log10(v), 6) % 1 == 0 else "")
shown = [k for k in ("real1", "real2") if k in rows]
legend_items = []
for i, key in enumerate(shown):
    name, j = rows[key]
    tr = [t for t in j["trace"] if float(t["d"]) > 0]
    pts = [(xm(float(t["d"])), ym(max(float(t["g"]), 1.01e-4))) for t in tr]
    svg.add(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{SERIES[i]}" stroke-width="1.5" opacity="0.7"/>')
    for t, (a, b) in list(zip(tr, pts))[::8]:
        marker(svg, ("circle", "square")[i], a, b, SERIES[i], f"{name}: d = {float(t['d']):.3e}, g = {float(t['g']):.3e}, y = {float(t['y']):.4e}")
    dt = float(j["d_t"])
    svg.add(f'<line x1="{xm(dt):.1f}" y1="{Y}" x2="{xm(dt):.1f}" y2="{Y + PH}" stroke="{SERIES[i]}" stroke-width="1" stroke-dasharray="4 4"/>')
    gm = j["gmin"]
    callout(svg, xm(float(gm["d"])), ym(float(gm["g"])), f"{name}: g_min {float(gm['g']):.2e}", dx=(60, 150)[i], dy=(-120, 22)[i])
    legend_items.append((name + (" and (-2, -3000)" if key == "real2" and "real3" in rows else ""), SERIES[i]))
legend(svg, X + PW, Y - 8, legend_items)
h = footnote(svg, ["conical_below.py (wip/i345-conical-below): W order 70, 60 digits, |N|/scale <= 1e-44 per step"],
             host_specs(), ["shared host, load 17 to 25"], Y + PH + 40,
             repo_url="https://github.com/nmoinvaz/negative-mass-raw/tree/main/I345-dh610")
open(os.path.join(HERE, "gap_scan.svg"), "w").write(svg.finish(h))
