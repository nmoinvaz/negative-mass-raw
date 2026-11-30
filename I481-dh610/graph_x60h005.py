#!/usr/bin/env python3
"""Figures of #481: M_max of the last trapped stretch against the distance d to the ET edge on X = 60, h = 0.01 (#396) and h = 0.005 (#481), B = 0.175, 0.2.
usage: graph_x60h005.py ANALYSIS_JSON OUTDIR [--h=0.005] [--href=0.01] [--bs=0.175,0.2] [--code=PATH]
ANALYSIS_JSON is the analysis_real.json of `settled_mass_prompt_x60h005.py analyze --out=DIR` (the series of both h as #396's `analyze_cmd` assembles them).
Writes OUTDIR/M_vs_d_x60_h.svg (M_max against d, both h, one panel per B) and OUTDIR/dM_vs_d_x60_h.svg (M_max at h minus M_max at href interpolated in ln d at the
h points inside the href series' range), and prints the numbers of both. Primitives: the vendored data_graphs.py (the arriba graph-data skill's), unchanged."""
import json
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data_graphs as dg                  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
o = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
ana, outdir = args[0], args[1]
H, HREF = float(o.get("h", 0.005)), float(o.get("href", 0.01))
BS = tuple(float(v) for v in o.get("bs", "0.175,0.2").split(","))
CODE = os.path.expanduser(o.get("code", "~/Source/negative-mass-i481/notes/wormhole_evolution"))
G = json.load(open(ana))["grids"]
XAX = (1e-14, 1e-2, "log")
DFLOOR = 1e-13


def name(B, h, X=60.0):
    return f"X{X:g}_B{B:g}_h{h:g}"


def rev():
    try:
        return subprocess.check_output(["git", "-C", CODE, "log", "-1", "--format=%h", "--", "settled_mass_prompt_x60h005.py"], text=True).strip() or "uncommitted"
    except (subprocess.SubprocessError, OSError):
        return "unknown"


def decade(v):
    e = round(math.log10(v))
    return f"1e{e}" if abs(math.log10(v) - e) < 1e-9 and e % 2 == 0 else ""


def interp(d, m, q):
    """M at q by linear interpolation in ln d of the series (d ascending); None outside its range."""
    o_ = sorted(range(len(d)), key=lambda i: d[i])
    d, m = [d[i] for i in o_], [m[i] for i in o_]
    if q < d[0] or q > d[-1]:
        return None
    for i in range(len(d) - 1):
        if d[i] <= q <= d[i + 1]:
            t = (math.log(q) - math.log(d[i])) / (math.log(d[i + 1]) - math.log(d[i]))
            return m[i] + t * (m[i + 1] - m[i])
    return m[-1]


def footer(svg, bb, warn):
    src = [f"settled_mass_prompt_x60h005.py {rev()}, dn.evolve nf 4 rcut 0.05", f"RAW I481-dh610 (h = {H:g}), I396-mac (h = {HREF:g})"]
    return dg.footnote(svg, src, dg.host_specs(), warn, bb, repo_url="https://github.com/nmoinvaz/negative-mass")


def panel(svg, x, y, PW, PH, B, series, ylo, yhi, title, ylabel, yfmt, zero=False):
    xmap, ymap = dg.axes(svg, x, y, PW, PH, XAX, (ylo, yhi), f"distance d to the ET edge in A, B = {B:g}", ylabel, xfmt=decade, yfmt=yfmt)
    svg.text(x + 4, y - 8, title, size=11, fill=dg.INK)
    svg.line(xmap(DFLOOR), y, xmap(DFLOOR), y + PH, dg.INK_SOFT, 1)
    svg.text(xmap(DFLOOR) + 4, y + PH - 6, "d_floor 1e-13", size=10, fill=dg.INK_SOFT)
    if zero and ylo < 0 < yhi:
        svg.line(x, ymap(0.0), x + PW, ymap(0.0), dg.INK_SOFT, 1)
    pts = {i: {f"{k}": (xmap(dd), ymap(vv)) for k, (dd, vv) in enumerate(zip(s[1], s[2])) if XAX[0] <= dd <= XAX[1]} for i, s in enumerate(series)}
    dod = dg.dodge_markers(pts, step=6.0, tol=3.5) if pts else {}
    for i, (lab, d, v, sh, ci, pre) in enumerate(series):
        for k, (dd, vv) in enumerate(zip(d, v)):
            if f"{k}" in dod.get(i, {}):
                px, py = dod[i][f"{k}"]
                dg.marker(svg, dg.SHAPES[sh], px, py, dg.SERIES[ci], f"{pre}: d = {dd:.4g}, {ylabel.split(' (')[0]} = {vv:.5f}")
    return xmap, ymap


# ---- figure 1: M_max against d ---------------------------------------------------------------------------------------------------
svg = dg.Svg(1000)
y = dg.caption(svg, 16, 28, "Family G on X = 60: the mass M = r_AH / 2 of the last trapped stretch against the distance d to the ET edge, two grid spacings",
               "M_max over the last trapped stretch (the verdict quantity); line: d_floor, 1e-13")
dg.legend(svg, 984, y - 12, [(f"h = {HREF:g} (#396, circle)", dg.SERIES[0]), (f"h = {H:g} (#481, square)", dg.SERIES[1])])
PW, PH = 330, 250
py0 = y + 14
allv = [v for B in BS for h in (H, HREF) for v in G.get(name(B, h), {}).get("M_max", [])]
lo, hi = min(allv), max(allv)
pad = 0.08 * (hi - lo or 0.1)
ylo, yhi = max(0.0, lo - pad), hi + pad
print("series                          n   d_lo      M_max at d_lo  M_max at d_hi  outcome")
for k, B in enumerate(BS):
    ser = []
    for lab, h, sh, ci in ((f"h = {HREF:g}", HREF, 0, 0), (f"h = {H:g}", H, 1, 1)):
        g = G.get(name(B, h))
        if g and g.get("d"):
            ser.append((lab, g["d"], g["M_max"], sh, ci, f"B {B:g} X = 60 {lab}"))
            t = g["tests"]["M_max"]
            print(f"B {B:<5g} X = 60 {lab:<12s} {len(g['d']):3d}  {g['d'][0]:.2e}  {g['M_max'][0]:.4f}        {g['M_max'][-1]:.4f}        {t['outcome']}")
    if ser:
        xm, ym = panel(svg, [86, 556][k], py0, PW, PH, B, ser, ylo, yhi, f"B = {B:g}", "M = r_AH / 2 (Misner-Sharp, D = 4)", lambda v: f"{v:.2f}")
        for s, dx, dy in zip(ser, (60, 60), (-6, 30)):
            i = min(range(len(s[1])), key=lambda q: s[1][q])
            dg.callout(svg, xm(s[1][i]), ym(s[2][i]), f"{s[0]}: d = {s[1][i]:.1e}, M = {s[2][i]:.3f}", dx=dx, dy=dy)
open(os.path.join(outdir, "M_vs_d_x60_h.svg"), "w").write(svg.finish(footer(svg, py0 + PH + 56, [])))

# ---- figure 2: the difference ---------------------------------------------------------------------------------------------------
svg2 = dg.Svg(1000)
y = dg.caption(svg2, 16, 28, f"Family G on X = 60: M_max at h = {H:g} minus M_max at h = {HREF:g} (interpolated in ln d)",
               f"at the h = {H:g} points inside the h = {HREF:g} series' range; a spread over two grids, not a statistical error; the circled point lies across the RC | LTd flip (#396 caveat 1), an interpolation artifact")
dg.legend(svg2, 984, y - 12, [(f"h = {H:g} minus h = {HREF:g}", dg.SERIES[1])])
rows = {}
for B in BS:
    a, b = G.get(name(B, HREF)), G.get(name(B, H))
    if not a or not b:
        continue
    dd, dm = [], []
    for d, m in zip(b["d"], b["M_max"]):
        q = interp(a["d"], a["M_max"], d)
        if q is not None:
            dd.append(d)
            dm.append(m - q)
    rows[B] = (dd, dm)
    if dm:
        im = max(range(len(dm)), key=lambda q: abs(dm[q]))
        print(f"B {B:g}: {len(dm)} points, M_max({H:g}) - M_max({HREF:g}): mean {sum(dm) / len(dm):+.5f}, max |.| {max(abs(v) for v in dm):.5f} at d {dd[im]:.3e}, d {min(dd):.2e} to {max(dd):.2e}")
allv = [v for _, dm in rows.values() for v in dm]
if allv:
    m_ = max(abs(v) for v in allv) * 1.15 or 0.01
    py0 = y + 14
    for k, B in enumerate(BS):
        if B in rows and rows[B][0]:
            xm_, ym_ = panel(svg2, [86, 556][k], py0, PW, PH, B, [(f"h = {H:g} minus h = {HREF:g}", rows[B][0], rows[B][1], 1, 1, f"B {B:g}")], -m_, m_, f"B = {B:g}",
                             f"M_max(h = {H:g}) - M_max(h = {HREF:g})", lambda v: f"{v:+.3f}", zero=True)
            i = max(range(len(rows[B][1])), key=lambda q: abs(rows[B][1][q]))
            dg.callout(svg2, xm_(rows[B][0][i]), ym_(rows[B][1][i]), f"RC | LTd flip, d = {rows[B][0][i]:.2e}", dx=-30, dy=-50)
open(os.path.join(outdir, "dM_vs_d_x60_h.svg"), "w").write(svg2.finish(footer(svg2, py0 + PH + 56, [])))
print("wrote", os.path.join(outdir, "M_vs_d_x60_h.svg"), os.path.join(outdir, "dM_vs_d_x60_h.svg"))
