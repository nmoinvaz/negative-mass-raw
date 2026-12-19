import json
import math
import sys

import data_graphs as dg

JSONL = sys.argv[1] if len(sys.argv) > 1 else "../runs/table.jsonl"
OUT = sys.argv[2] if len(sys.argv) > 2 else "."
REPO = "https://github.com/nmoinvaz/negative-mass"
W = 760
rows = sorted((json.loads(ln) for ln in open(JSONL)), key=lambda r: r["Delta"])
SRC = "natario_profile.py 7670a0c + summary 128f186 (HiGHS LP, N = 256, ramped C^2 check rho = 1/16)"
WARN = [f"Delta = 1.8: spline doubling {rows[-1]['L'][-1] / rows[-1]['L'][-2] - 1:+.2e}, bar 1e-3 NOT met; "
        "min L is an upper bound on the infimum over C^2"]


def polyline(svg, pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    svg.add('<polyline fill="none" stroke="%s" stroke-width="2"%s points="%s"/>'
            % (color, d, " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)))


def fig_min_l():
    svg = dg.Svg(W)
    x, y, w, h = 90, 74, 560, 340
    top = dg.caption(svg, 16, 22, "Minimal L = lim E-/v against wall width, R = 1",
                     "min over monotone C^2 profiles n (upper bound), against the tanh family at the same width")
    xm, ym = dg.axes(svg, x, y, w, h, (0.04, 2.2, "log"), (0.05, 1000, "log"),
                     "wall width Delta = R2 - R1 (R = 1)", "L = lim E-/v (lower is better)",
                     xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
    ds = [r["Delta"] for r in rows]
    asym = [(xm(d), ym(math.pi / 4 / d ** 2)) for d in (0.04, 0.6)]
    polyline(svg, asym, dg.SERIES[-1], "5 4")
    series = [("min L over the class", dg.SERIES[0], "circle", [r["L"][-1] for r in rows]),
              ("tanh, equal Dw", dg.SERIES[1], "square", [r["L_tanh_w"] for r in rows]),
              ("tanh, equal Ds", dg.SERIES[2], "diamond", [r["L_tanh_s"] for r in rows])]
    for name, col, shape, vals in series:
        polyline(svg, [(xm(d), ym(v)) for d, v in zip(ds, vals)], col)
    pts = dg.dodge_markers({i: {d: (xm(d), ym(v)) for d, v in zip(ds, s[3])} for i, s in enumerate(series)})
    for i, (name, col, shape, vals) in enumerate(series):
        for d, v in zip(ds, vals):
            px, py = pts[i][d]
            dg.marker(svg, shape, px, py, col, f"{name}: Delta {d:g}, L {v:.6g}")
    i = ds.index(0.05)
    dg.callout(svg, xm(0.05), ym(rows[i]["L"][-1]), "ratio 0.532 to tanh (Dw), limit 0.526", dx=60, dy=-40)
    i = ds.index(1.8)
    dg.callout(svg, xm(1.8), ym(rows[i]["L"][-1]), "bar not met at 1.8", dx=-90, dy=-10)
    dg.legend(svg, x + w, y - 10, [("min L", dg.SERIES[0]), ("tanh, equal Dw", dg.SERIES[1]),
                                   ("tanh, equal Ds", dg.SERIES[2]), ("(pi/4)/Delta^2 thin wall", dg.SERIES[-1])])
    dg.better_hint(svg, x, y, w, h, "right", label="lower L", reverse=True)
    height = dg.footnote(svg, [SRC], dg.host_specs(), WARN, y + h + 50, REPO)
    open(f"{OUT}/natario_profile_minL.svg", "w").write(svg.finish(height))


def fig_shape():
    svg = dg.Svg(W)
    x, y, w, h = 90, 74, 560, 320
    dg.caption(svg, 16, 22, "Shape of the minimiser, -n'/max|n'| against t = (r - R1)/Delta",
               "tent (gray) is the thin-wall limit; end-jump share of L is 0.49 at Delta = 0.05")
    xm, ym = dg.axes(svg, x, y, w, h, (0, 1), (0, 1.05), "position in the wall t = (r - R1)/Delta",
                     "-n' / max|n'| (dimensionless)", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
    pick = [1.2, 0.8, 0.4, 0.1, 0.05]
    items = []
    tent = [(xm(t), ym(1 - abs(2 * t - 1))) for t in (0, 0.5, 1)]
    polyline(svg, tent, dg.SERIES[-1], "5 4")
    for slot, d in enumerate(pick):
        r = next(r for r in rows if r["Delta"] == d)
        xs = [p[0] for p in r["g_nodes"]]
        gs = [p[1] for p in r["g_nodes"]]
        pts = [(xm(max(0.0, min(1.0, (a - r["R1"]) / r["Delta"]))), ym(-g / r["gmax"])) for a, g in zip(xs, gs)]
        polyline(svg, pts, dg.SERIES[slot])
        items.append((f"Delta {d:g}", dg.SERIES[slot]))
    items.append(("tent", dg.SERIES[-1]))
    dg.legend(svg, x + w, y - 10, items)
    r = next(r for r in rows if r["Delta"] == 0.05)
    dg.callout(svg, xm(0.5), ym(0.988), "apex 0.988", dx=60, dy=-6)
    height = dg.footnote(svg, [SRC], dg.host_specs(), [], y + h + 50, REPO)
    open(f"{OUT}/natario_profile_shape.svg", "w").write(svg.finish(height))


fig_min_l()
fig_shape()
print("Delta | min L | tanh L at Dw | tanh L at Ds")
for r in rows:
    print(f"{r['Delta']:<5g} | {r['L'][-1]:.7g} | {r['L_tanh_w']:.6g} | {r['L_tanh_s']:.6g}")
