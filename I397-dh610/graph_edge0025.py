#!/usr/bin/env python3
"""Figures of #411 and #397: where G's ET edge leaves p*_h at h = 0.0025 (B = 0.155 to 0.158), and its h dependence at B = 0.175 and 0.2.
usage: graph_edge0025.py RAW OUTDIR [--h=0.0025] [--bs=0.155,0.156,0.157,0.158] [--hs=0.01,0.005,0.0025] [--b2=0.175,0.2] [--hs3=0.0025,0.005,0.01] [--code=PATH]
RAW is the raw folder with this task's records (I397-dh610); e at the other h is read from I410-win, I395-mac (figure 1) and I382-mac (figure 2) as `e_any` of the driver does.
Writes OUTDIR/edge_vs_B_h.svg (|e| against B, one series per h, with 2 w and #286's stall end) and OUTDIR/e_vs_h.svg (e against h at B = 0.175 and 0.2, with the observed order),
and prints the numbers of both. Primitives: the vendored data_graphs.py (the arriba graph-data skill's), unchanged."""
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data_graphs as dg                  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
o = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
raw, outdir = os.path.abspath(args[0]), args[1]
H3 = float(o.get("h", 0.0025))
BS = tuple(float(v) for v in o.get("bs", "0.155,0.156,0.157,0.158").split(","))
HS = tuple(float(v) for v in o.get("hs", "0.01,0.005,0.0025").split(","))
B2 = tuple(float(v) for v in o.get("b2", "0.175,0.2").split(","))
HS3 = tuple(float(v) for v in o.get("hs3", "0.0025,0.005,0.01").split(","))
CODE = os.path.expanduser(o.get("code", "~/Source/negative-mass-i397/notes/wormhole_evolution"))
STALL_END = float(o.get("stall_end", 0.156))
sys.path.insert(0, CODE)
sys.argv = [sys.argv[0]]
import settled_mass_prompt_edge0025 as X  # noqa: E402

X.RAW = raw
os.makedirs(outdir, exist_ok=True)


def rev():
    try:
        return subprocess.check_output(["git", "-C", CODE, "log", "-1", "--format=%h", "--", "settled_mass_prompt_edge0025.py"], text=True).strip() or "uncommitted"
    except (subprocess.SubprocessError, OSError):
        return "unknown"


def footer(svg, bb, warn):
    src = [f"settled_mass_prompt_edge0025.py {rev()} (imports #395's and #410's scripts), dn.evolve nf 4 rcut 0.05, X = 30",
           f"RAW I397-dh610 (h = {H3:g}), I410-win and I395-mac (h = 0.005, 0.01), I382-mac (B = 0.175, 0.2)"]
    return dg.footnote(svg, src, dg.host_specs(), warn, bb, repo_url="https://github.com/nmoinvaz/negative-mass")


def dec(v):
    e = round(math.log10(v))
    return f"1e{e}" if abs(math.log10(v) - e) < 1e-9 else ""


warn = []
# ---- figure 1: |e| against B, one series per h ----------------------------------------------------------------------------------
svg = dg.Svg(1000)
y = dg.caption(svg, 16, 28, "Family G: the ET edge's distance below p*_h against B, three grid spacings",
               "|e| with e = edge / p*_h - 1; dashed line: 2 w of the finest h (an edge below it is not told from p*_h); dotted: #286's stall end at the finest h")
shape_of = {h: (dg.SHAPES[i], dg.SERIES[i]) for i, h in enumerate(HS)}
dg.legend(svg, 984, y - 12, [(f"h = {h:g}", shape_of[h][1]) for h in HS])
PW, PH = 780, 300
px0, py0 = 100, y + 14
pad = 0.0004
xaxis = (min(BS) - pad, max(BS) + pad)
xm, ym = dg.axes(svg, px0, py0, PW, PH, xaxis, (1e-10, 1e-2, "log"), "normal-pulse amplitude B", "|e| = |edge / p*_h - 1|", xfmt=lambda v: f"{v:.4f}".rstrip("0") if abs(v * 1000 - round(v * 1000)) < 1e-6 else "", yfmt=dec)
print("     B       h        e              w          |e| > 2w   source      gains at p*_h (m, p) class")
w_fine = []
pts = {}
rows = {}
for i, h in enumerate(HS):
    cell = {}
    for B in BS:
        r = X.e_any(raw, B, h)
        if r is None:
            continue
        e, w, src = r
        cell[B] = (e, w, src)
        pts.setdefault(i, {})[B] = (xm(B), ym(max(abs(e), 1.5e-10)))
        if h == H3:
            w_fine.append(w)
        if w > X.RUNS_W * 1.0000001 and src == "this":
            warn.append(f"bracket width {w:.2e} of p*_h above 2e-9 at B = {B:g}, h = {h:g}")
    rows[h] = cell
dod = dg.dodge_markers(pts, step=6.0, tol=3.5)
for i, h in enumerate(HS):
    for B, (e, w, src) in rows[h].items():
        if B in dod.get(i, {}):
            px, py = dod[i][B]
            g = X.gains_of(raw, B, h) if src == "this" else None
            cls = g[0]["cls"] if g else "-"
            dg.marker(svg, shape_of[h][0], px, py, shape_of[h][1], f"B = {B:g}, h = {h:g}: e = {e:+.4e}, w = {w:.2e} ({src})")
        g = X.gains_of(raw, B, h) if src == "this" else None
        gt = f"{g[0]['gain_m']:.4f}, {g[0]['gain_p']:.4f} {g[0]['cls']}" if g and g[0]["gain_m"] is not None else "-"
        print(f"  {B:<7g} {h:<8g} {e:+.6e}  {w:.2e}   {'yes' if abs(e) > 2 * w else 'no':<8s}  {src:<10s}  {gt}")
if w_fine:
    y2w = 2.0 * max(w_fine)
    svg.add(f'<line x1="{px0}" y1="{ym(y2w):.1f}" x2="{px0 + PW}" y2="{ym(y2w):.1f}" stroke="{dg.INK_SOFT}" stroke-width="1" stroke-dasharray="6 4"/>')
    svg.text(px0 + PW - 4, ym(y2w) - 5, f"2 w = {y2w:.1e}", size=10, fill=dg.INK_SOFT, anchor="end")
xs = xm(STALL_END + 0.0005)
svg.add(f'<line x1="{xs:.1f}" y1="{py0}" x2="{xs:.1f}" y2="{py0 + PH}" stroke="{dg.INK_SOFT}" stroke-width="1" stroke-dasharray="2 4"/>')
svg.text(xs + 4, py0 + 14, f"#286's stall end at h = {H3:g}: {STALL_END:g} | {STALL_END + 0.001:g}", size=10, fill=dg.INK_SOFT)
open(os.path.join(outdir, "edge_vs_B_h.svg"), "w").write(svg.finish(footer(svg, py0 + PH + 56, warn)))

# ---- figure 2: e against h at B = 0.175 and 0.2 ----------------------------------------------------------------------------------
svg2 = dg.Svg(1000)
y = dg.caption(svg2, 16, 28, "Family G: the ET edge's e = edge / p*_h - 1 against h at B = 0.175 and 0.2",
               "the finest h is this task's; the two coarser are #382's bisections; the observed order is log2 of the ratio of the two h differences")
dg.legend(svg2, 984, y - 12, [(f"h = {HS3[0]:g} (this task, square)", dg.SERIES[1]), ("coarser h (#382, circle)", dg.SERIES[0])])
PW, PH = 330, 270
py0 = y + 14
print("\n  B      e(h_fine)        e(h_mid)         e(h_coarse)      |d fine|    |d coarse|  observed order")
hlo, hhi = min(HS3) * 0.8, max(HS3) * 1.25
for k, B in enumerate(B2):
    ee = {h: X.e_any(raw, B, h, X.E3_SRCS) for h in HS3}
    if any(v is None for v in ee.values()):
        continue
    ok, d3, d2, order = X.e3_verdict(ee[HS3[0]][0], ee[HS3[1]][0], ee[HS3[2]][0])
    print(f"  {B:<6g} {ee[HS3[0]][0]:+.8e}  {ee[HS3[1]][0]:+.8e}  {ee[HS3[2]][0]:+.8e}  {d3:.3e}  {d2:.3e}  {order if order is None else round(order, 3)}")
    vals = [ee[h][0] for h in HS3]
    lo, hi = min(vals), max(vals)
    p_ = 0.15 * (hi - lo or 1e-4)
    xmap, ymap = dg.axes(svg2, [108, 578][k], py0, PW, PH, (hlo, hhi, "log"), (lo - p_, hi + p_), f"grid spacing h, B = {B:g}", "e = edge / p*_h - 1", xfmt=lambda v: dec(v) if False else (f"{v:g}" if round(v / 10 ** math.floor(math.log10(v)), 3) in (1.0, 2.0, 5.0) else ""),
                           yfmt=lambda v: f"{v:+.2e}")
    svg2.line(xmap(HS3[0]), ymap(ee[HS3[0]][0]), xmap(HS3[1]), ymap(ee[HS3[1]][0]), dg.INK_SOFT, 1)
    svg2.line(xmap(HS3[1]), ymap(ee[HS3[1]][0]), xmap(HS3[2]), ymap(ee[HS3[2]][0]), dg.INK_SOFT, 1)
    for h in HS3:
        fine = h == HS3[0]
        dg.marker(svg2, "square" if fine else "circle", xmap(h), ymap(ee[h][0]), dg.SERIES[1] if fine else dg.SERIES[0], f"B = {B:g}, h = {h:g}: e = {ee[h][0]:+.6e} ({ee[h][2]})")
    dg.callout(svg2, xmap(HS3[0]), ymap(ee[HS3[0]][0]), f"observed order {order:.2f}" if order is not None else "order undefined", dx=40, dy=-34)
    svg2.text([108, 578][k] + 4, py0 - 8, f"B = {B:g}: |d fine| {d3:.2e} {'<' if ok else '>='} |d coarse| {d2:.2e}", size=11, fill=dg.INK)
open(os.path.join(outdir, "e_vs_h.svg"), "w").write(svg2.finish(footer(svg2, py0 + PH + 56, warn)))
print("wrote", os.path.join(outdir, "edge_vs_B_h.svg"), os.path.join(outdir, "e_vs_h.svg"))
