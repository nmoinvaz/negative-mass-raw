#!/usr/bin/env python3
"""I329: the roundoff floor of p*_h against h at D = 5 and 6 (family S): rms of float64 minus binary128 p*, the seed-predicted offset,
and the planted 2^-52 noise offset, at #227's coarsest h and at the finest h.  Reads RAW/fine_summary.json (written by `extended_bisect_fine.py
fanalyze`), writes RAW/floor_vs_h.svg, prints the same numbers as a table.
Usage: plot_floor.py RAW [OUT.svg]"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data_graphs as g

RAW = os.path.abspath(sys.argv[1])
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(RAW, "floor_vs_h.svg")
S = json.load(open(os.path.join(RAW, "fine_summary.json")))
XM = {"6": 1.3e-11}                       # #451/#493: family G, B = 0.04, h = 0.00125, cross-machine offset
SERIES = [("measured (float64 bisections, K = 8)", "rms_meas", g.SERIES[0], "circle"),
          ("seed-predicted (binary128 stall pairs)", "rms_seed", g.SERIES[1], "square"),
          ("planted 2^-52 noise per node", "rms_noise", g.SERIES[2], "diamond")]
W, PH, PW = 940, 330, 360
svg = g.Svg(W)
svg.text(16, 24, "I329: roundoff floor of p*_h against h, family S", size=14, fill=g.INK, weight="bold")
svg.text(16, 42, "rms over K = 8 float64 brackets of p*_float64 - p*_binary128 (units of p); the finest h is the left point of each line", size=11)
print(f"{'D':>2} {'series':<40} {'h':>10} {'rms':>10}   exponent a")
y0 = 96
for col, D in enumerate(("5", "6")):
    s = S[D]
    x0 = 90 + col * (PW + 110)
    vals = [s[f"{k}_{lab}"] for _, k, _, _ in SERIES for lab in ("fine", "coarse") if s.get(f"{k}_{lab}")]
    if D in XM:
        vals.append(XM[D])
    lo, hi = min(vals) / 2.2, max(vals) * 2.2
    hs = (s["h_fine"] / 1.25, s["h_coarse"] * 1.25)
    xm, ym = g.axes(svg, x0, y0, PW, PH, (hs[0], hs[1], "log"), (lo, hi, "log"), "h (grid spacing)", "rms offset in p*", xfmt=lambda v: f"{v:.4g}", yfmt=lambda v: f"{v:.0e}")
    svg.text(x0, y0 - 14, f"D = {D}", size=12, fill=g.INK, weight="bold")
    pts = {}
    for i, (name, k, col_, shape) in enumerate(SERIES):
        f, c = s.get(f"{k}_fine"), s.get(f"{k}_coarse")
        if not f or not c:
            continue
        a = {"rms_meas": s["a_meas"], "rms_seed": s["a_seed"], "rms_noise": s["a_noise"]}[k]
        svg.line(xm(s["h_fine"]), ym(f), xm(s["h_coarse"]), ym(c), col_, 2)
        pts[i] = {0: (xm(s["h_fine"]), ym(f)), 1: (xm(s["h_coarse"]), ym(c))}
        print(f"{D:>2} {name:<40} {s['h_fine']:>10.6g} {f:>10.3e}   a = {a:.3f}")
        print(f"{D:>2} {name:<40} {s['h_coarse']:>10.6g} {c:>10.3e}")
    pts = g.dodge_markers(pts, step=7.0)
    for i, (name, k, col_, shape) in enumerate(SERIES):
        if i not in pts:
            continue
        for slot, lab in ((0, "fine"), (1, "coarse")):
            x, y = pts[i][slot]
            g.marker(svg, shape, x, y, col_, f"D = {D}, h = {s['h_' + lab]:.6g}: {name}, rms {s[k + '_' + lab]:.3e}")
    if D in XM:
        yx = ym(XM[D])
        svg.add(f'<line x1="{x0}" y1="{yx:.1f}" x2="{x0 + PW}" y2="{yx:.1f}" stroke="{g.INK_SOFT}" stroke-width="1.5" stroke-dasharray="5 4"/>')
        svg.text(x0 + PW - 4, yx - 6, "1.3e-11: #451/#493 cross-machine offset (family G)", size=10, anchor="end")
        print(f"{D:>2} {'cross-machine offset (#451/#493, family G)':<40} {s['h_fine']:>10.6g} {XM[D]:>10.3e}")
    g.better_hint(svg, x0, y0, PW, PH, "right", label="smaller floor", reverse=True)
    svg.text(x0 + 8, y0 + PH - 10, f"a = {s['a_meas']:.2f} ± {s['a_meas_sd']:.2f} measured, {s['a_seed']:.2f} seed, {s['a_noise']:.2f} noise", size=11, fill=g.INK)
leg_y = y0 + PH + 62
g.legend(svg, W - 16, leg_y, [(n, c) for n, _, c, _ in SERIES])
cap = ("a = ln(rms_fine / rms_coarse) / ln(h_coarse / h_fine); ± is the bootstrap sd over the K = 8 brackets. Random-walk roundoff has a = 1, coherent roundoff 2.")
svg.text(16, leg_y + 22, cap, size=10)
h = g.footnote(svg, ["extended_bisect_fine.py (wip/i329-floor-fine)", "extended_bisect.py (#227)"], g.host_specs(), [], leg_y + 30,
               "https://github.com/nmoinvaz/negative-mass/issues/329")
open(OUT, "w").write(svg.finish(h))
print("wrote", OUT)
