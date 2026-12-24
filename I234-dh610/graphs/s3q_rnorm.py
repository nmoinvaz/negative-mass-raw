#!/usr/bin/env python3
"""S3q: qd shooting against the qd BVP star as the shooting's normalization radius r_norm moves (eps = +1, omega = 0.75).

Run from this folder: python3 s3q_rnorm.py   (writes s3q_rnorm.svg, prints the table)
The r_norm = 60 point is the declared S3Q run of record (../s3q.jsonl) when it exists, else the run_02 draft.
"""
import json, math, os, sys
from data_graphs import (Svg, SERIES, INK, INK_SOFT, axes, marker, dodge_markers, callout, legend,
                         caption, better_hint, footnote, host_specs)

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.dirname(HERE)
K = 0.6614378277661476    # decay constant of the star at eps = +1, omega = 0.75
BAR = 1e-45


def load(path, eps):
    out = []
    for line in open(path):
        if line.strip():
            r = json.loads(line)
            s = r.get("s3q")
            if s and r.get("eps", eps) == eps:
                out.append(s)
    return out


rows = {}
for rn in (40, 50, 80, 100):
    rows[rn] = load(os.path.join(RAW, f"run_04_rnorm{rn}.jsonl"), 1)[0]
decl = os.path.join(RAW, "s3q.jsonl")
src60 = "s3q.jsonl (declared, 197d08e)"
if not os.path.exists(decl):
    decl, src60 = os.path.join(RAW, "run_02_s3q.jsonl"), "run_02_s3q.jsonl (draft, 33ff4b6)"
rows[60] = load(decl, 1)[0]
rns = sorted(rows)
m60 = rows[60]["rel_m"]
pred = {rn: m60 * math.exp(-2 * K * (rn - 60)) for rn in rns}

print("r_norm  rel_Pc      rel_Zc      rel_M       model_M     M/model")
for rn in rns:
    r = rows[rn]
    print(f"{rn:6d}  {r['rel_pc']:.3e}  {r['rel_zc']:.3e}  {r['rel_m']:.3e}  {pred[rn]:.3e}  {r['rel_m'] / pred[rn]:.2f}")

W, X, Y, PW, PH = 760, 96, 74, 600, 330
LO, HI = -64, -22
svg = Svg(W)
y0 = caption(svg, 16, 22, "S3q: shooting minus BVP star against the shooting's normalization radius",
             "eps = +1, omega = 0.75, order 30, relative difference of P_c, Z_c, M; the model line is M(60) exp(-2 k (r_norm - 60))")
xm, ym = axes(svg, X, Y, PW, PH, (35, 105), (LO, HI), "normalization radius r_norm", "relative difference (10^y)",
              xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"1e{int(v)}")
better_hint(svg, X, Y, PW, PH, "right", label="smaller", reverse=True)

yb = ym(math.log10(BAR))
svg.add(f'<line x1="{X}" y1="{yb:.1f}" x2="{X + PW}" y2="{yb:.1f}" stroke="{INK_SOFT}" stroke-width="1.5" stroke-dasharray="6 4"/>')
svg.text(X + PW - 6, yb - 6, "bar 1e-45", size=11, fill=INK, anchor="end")

lx = [xm(r) for r in (35, 105)]
ly = [ym(math.log10(m60 * math.exp(-2 * K * (r - 60)))) for r in (35, 105)]
svg.add(f'<polyline points="{lx[0]:.1f},{ly[0]:.1f} {lx[1]:.1f},{ly[1]:.1f}" fill="none" stroke="{SERIES[-1]}" '
        f'stroke-width="2" stroke-dasharray="2 4"/>')

names = [("M", "rel_m", "circle"), ("P_c", "rel_pc", "square"), ("Z_c", "rel_zc", "diamond")]
pts = {i: {rn: (xm(rn), ym(math.log10(rows[rn][key]))) for rn in rns} for i, (_, key, _) in enumerate(names)}
dod = dodge_markers(pts)
for i, (nm, key, shape) in enumerate(names):
    path = " ".join(f"{pts[i][rn][0]:.1f},{pts[i][rn][1]:.1f}" for rn in rns)
    svg.add(f'<polyline points="{path}" fill="none" stroke="{SERIES[i]}" stroke-width="1.5" opacity="0.6"/>')
    for rn in rns:
        x, y = dod[i][rn]
        marker(svg, shape, x, y, SERIES[i], f"{nm} at r_norm {rn}: {rows[rn][key]:.2e}")

callout(svg, *dod[0][60], f"declared r_norm 60: M {rows[60]['rel_m']:.1e}, not met", dx=44, dy=-34)
callout(svg, *dod[2][100], f"Z_c {rows[100]['rel_zc']:.1e}: BVP floor", dx=-30, dy=-45)

legend(svg, X + PW, Y - 8, [("M", SERIES[0]), ("P_c", SERIES[1]), ("Z_c", SERIES[2]), ("model", SERIES[-1])])
h = footnote(svg, [f"taylor_radial 197d08e: qdstar order 30, rs 1e-8, r_class = r_norm + 30, stol 1e-62; r_norm 60 from {src60}"],
             host_specs(), ["shared host, load 27 to 32; model anchored at the measured M(60); Z_c(100) inside the BVP star's own spread (A22)"],
             Y + PH + 40, repo_url="https://github.com/nmoinvaz/negative-mass-raw/tree/main/I234-dh610")
open(os.path.join(HERE, "s3q_rnorm.svg"), "w").write(svg.finish(h))
