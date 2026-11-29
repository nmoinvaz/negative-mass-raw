#!/usr/bin/env python3
"""Figures of #396: the Misner-Sharp mass M = r_AH / 2 of the last trapped stretch of family G against the distance d to the ET edge, B = 0.155, 0.175, 0.2.
usage: graph_gap.py ANALYSIS_JSON OUTDIR
ANALYSIS_JSON is the analysis_real.json that `settled_mass_prompt_gap.py analyze --out=DIR` writes. Writes OUTDIR/M_vs_d.svg (M_max, the verdict quantity, one panel per B,
both h and both X) and OUTDIR/M_start_max_end_vs_d.svg (M at the start, maximum and end of the stretch, h = 0.01, X = 30), and prints the numbers of both as a table.
The right-hand ticks give r_AH = 2 M (D = 4, r_+ = 0). The graph primitives are the vendored data_graphs.py (the arriba graph-data skill's), unchanged."""
import json
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data_graphs as dg                  # noqa: E402

ana, outdir = sys.argv[1], sys.argv[2]
G = json.load(open(ana))["grids"]
CODE = os.path.expanduser("~/Source/negative-mass-i396/notes/wormhole_evolution")
XAX = (1e-14, 1e-2, "log")
DFLOOR = 1e-13
BS = (0.175, 0.2, 0.155)


def name(B, h, X):
    return f"X{X:g}_B{B:g}_h{h:g}"


def rev():
    try:
        return subprocess.check_output(["git", "-C", CODE, "log", "-1", "--format=%h", "--", "settled_mass_prompt_gap.py"], text=True).strip() or "uncommitted"
    except (subprocess.SubprocessError, OSError):
        return "unknown"


def yrange(keys, Bs):
    v = [x for B in Bs for g in G.values() if g["B"] == B for k in keys for x in g.get(k, [])]
    lo, hi = min(v), max(v)
    pad = 0.08 * (hi - lo or 0.1)
    return max(0.0, lo - pad), hi + pad


def decade(v):
    """Label only the even powers of ten."""
    e = round(math.log10(v))
    return f"1e{e}" if abs(math.log10(v) - e) < 1e-9 and e % 2 == 0 else ""


def right_ticks(svg, x, y, w, h, ymap, lo, hi):
    """r_AH = 2 M ticks on the right edge of a panel."""
    step = dg.nice_step(2.0 * (hi - lo), 4)
    v = math.ceil(2.0 * lo / step) * step
    while v <= 2.0 * hi + 1e-12:
        py = ymap(v / 2.0)
        svg.line(x + w, py, x + w + 4, py, dg.INK_SOFT)
        svg.text(x + w + 7, py + 4, f"{v:g}", size=11, anchor="start", tabular=True)
        v += step
    svg.add(f'<text x="{x + w + 44:.1f}" y="{y + h / 2:.1f}" font-size="12" fill="{dg.INK}" text-anchor="middle" transform="rotate(90 {x + w + 44:.1f} {y + h / 2:.1f})">r_AH = 2 M (areal radius)</text>')


def panel(svg, x, y, PW, PH, B, series, ylo, yhi, title):
    """series: list of (label, d list, y list, shape index, color index, hover prefix)."""
    xmap, ymap = dg.axes(svg, x, y, PW, PH, XAX, (ylo, yhi), f"distance d to the ET edge in A, B = {B:g}", "M = r_AH / 2 (Misner-Sharp, D = 4)",
                         xfmt=decade, yfmt=lambda v: f"{v:.2f}")
    svg.text(x + 4, y - 8, title, size=11, fill=dg.INK)
    svg.line(xmap(DFLOOR), y, xmap(DFLOOR), y + PH, dg.INK_SOFT, 1)
    svg.text(xmap(DFLOOR) + 4, y + PH - 6, "d_floor 1e-13", size=10, fill=dg.INK_SOFT)
    pts = {}
    for i, (lab, d, v, sh, ci, pre) in enumerate(series):
        pts[i] = {f"{k}": (xmap(dd), ymap(vv)) for k, (dd, vv) in enumerate(zip(d, v)) if XAX[0] <= dd <= XAX[1]}
    dod = dg.dodge_markers(pts, step=6.0, tol=3.5) if pts else {}
    for i, (lab, d, v, sh, ci, pre) in enumerate(series):
        for k, (dd, vv) in enumerate(zip(d, v)):
            if f"{k}" in dod.get(i, {}):
                px, py = dod[i][f"{k}"]
                dg.marker(svg, dg.SHAPES[sh], px, py, dg.SERIES[ci], f"{pre}: d = {dd:.4g}, M = {vv:.5f}, r_AH = {2 * vv:.5f}")
    right_ticks(svg, x, y, PW, PH, ymap, ylo, yhi)
    return xmap, ymap


def footer(svg, bb, warn):
    src = [f"settled_mass_prompt_gap.py {rev()}, dn.evolve nf 4 rcut 0.05", "RAW I396-mac; edges I394, I382, I395"]
    return dg.footnote(svg, src, dg.host_specs(), warn, bb, repo_url="https://github.com/nmoinvaz/negative-mass")


# ---- figure 1: M_max against d, one panel per B -------------------------------------------------------------------------------------
SPEC = [("h = 0.01, X = 30", 0.01, 30.0, 0, 0), ("h = 0.01, X = 60", 0.01, 60.0, 2, 2), ("h = 0.005, X = 30", 0.005, 30.0, 1, 1)]
print("series                        n   d_lo      M_max at d_lo  M_max at d_hi  outcome")
svg = dg.Svg(1000)
y = dg.caption(svg, 16, 28, "Family G: the mass M = r_AH / 2 of the last trapped stretch against the distance d to the ET edge",
               "M_max over the last trapped stretch (the verdict quantity); line: d_floor, 1e-13")
dg.legend(svg, 984, y - 12, [("h = 0.01, X = 30 (circle)", dg.SERIES[0]), ("h = 0.01, X = 60 (diamond)", dg.SERIES[2]), ("h = 0.005, X = 30 (square)", dg.SERIES[1])])
PW, PH = 330, 230
XL = [(86, 0), (556, 0), (86, 1)]
py0 = y + 14
ylo, yhi = yrange(("M_max",), BS)
for k, B in enumerate(BS):
    ser = []
    for lab, h, X, sh, ci in SPEC:
        g = G.get(name(B, h, X))
        if g and g.get("d"):
            ser.append((lab, g["d"], g["M_max"], sh, ci, f"B {B:g} {lab}"))
            t = g["tests"]["M_max"]
            print(f"B {B:<5g} {lab:<18s} {len(g['d']):3d}  {g['d'][0]:.2e}  {g['M_max'][0]:.4f}        {g['M_max'][-1]:.4f}        {t['outcome']}")
    if ser:
        xm, ym = panel(svg, XL[k][0], py0 + XL[k][1] * (PH + 78), PW, PH, B, ser, ylo, yhi, f"B = {B:g}")
        g = G.get(name(B, 0.01, 60.0)) or G.get(name(B, 0.01, 30.0))
        i = min(range(len(g["d"])), key=lambda q: g["d"][q])
        tv = G.get(name(B, 0.01, 30.0), g)["tests"]["M_max"]["outcome"]
        lab = f"d = {g['d'][i]:.0e}: M = {g['M_max'][i]:.3f}" if B != 0.155 else "S1 0.029: LIMIT (declared)"
        dg.callout(svg, xm(g["d"][i]), ym(g["M_max"][i]), lab, dx=64 if B != 0.155 else 30, dy=-2 if B != 0.155 else -60)
bb = py0 + 2 * PH + 78 + 56
WARN = ["h = 0.005 starts at d = 1.2e-10 (B 0.175), 6.9e-10 (B 0.2); M_max steps up by 1.5e-2 at the RC | LTd flip, d = 4.5e-6 (B 0.175), 1.7e-5 (B 0.2), at both h"]
open(os.path.join(outdir, "M_vs_d.svg"), "w").write(svg.finish(footer(svg, bb, WARN)))

# ---- figure 2: M at the start, the maximum and the end of the stretch --------------------------------------------------------------
svg2 = dg.Svg(1000)
y = dg.caption(svg2, 16, 28, "Family G: M at the start, the maximum and the end of the last trapped stretch against d", "h = 0.01, X = 30; start: where the stretch begins on r_+ = 0; end: where it reaches dead cells")
dg.legend(svg2, 984, y - 12, [("M at the start (circle)", dg.SERIES[0]), ("M maximum (square)", dg.SERIES[1]), ("M at the end (diamond)", dg.SERIES[2])])
ylo2, yhi2 = yrange(("M_start", "M_max", "M_end"), (0.175, 0.2))
py0 = y + 14
for k, B in enumerate((0.175, 0.2)):
    g = G.get(name(B, 0.01, 30.0))
    if not g or not g.get("d"):
        continue
    ser = [("start", g["d"], g["M_start"], 0, 0, f"B {B:g} start"), ("max", g["d"], g["M_max"], 1, 1, f"B {B:g} max"), ("end", g["d"], g["M_end"], 2, 2, f"B {B:g} end")]
    ser = [s for s in ser if len(s[2]) == len(s[1])]
    panel(svg2, [86, 556][k], py0, 330, 250, B, ser, ylo2, yhi2, f"B = {B:g}")
bb = py0 + 250 + 56
open(os.path.join(outdir, "M_start_max_end_vs_d.svg"), "w").write(svg2.finish(footer(svg2, bb, [])))
print("wrote", os.path.join(outdir, "M_vs_d.svg"), os.path.join(outdir, "M_start_max_end_vs_d.svg"))
