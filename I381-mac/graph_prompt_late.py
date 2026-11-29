#!/usr/bin/env python3
"""Figure of #381: r_- on the r_+ = 0 curve and the throat radius against x+, both sides and both B of family G, at one h.
usage: graph_prompt_late.py RAWROOT OUT.svg [H=0.005] [BS=0.175,0.2]      (RAWROOT holds runs/G_B<B>_h<H>_<side>/ of settled_mass_prompt_late.py run)
Numbers come from the stored crossings.npz and throat.npz through the driver's own loaders and classifier; the table is printed on stdout.
The graph primitives are the vendored data_graphs.py (the arriba graph-data skill's), unchanged."""
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CODE = os.path.expanduser("~/Source/negative-mass-i381/notes/wormhole_evolution")
sys.path.insert(0, CODE)
import data_graphs as dg                  # noqa: E402
raw, out = sys.argv[1], sys.argv[2]
H = float(sys.argv[3]) if len(sys.argv) > 3 else 0.005
BS = [float(v) for v in sys.argv[4].split(",")] if len(sys.argv) > 4 else [0.175, 0.2]
sys.argv = ["x"]
import settled_mass_prompt_late as L      # noqa: E402

SIDES = (("m", "collapse side, p* - 1e-8", None), ("p", "expansion side, p* + 1e-8", "6 4"))
runs = []                                  # (B, side, color, dash, cr, thr, cl, info); color by B, dash by side
for k, B in enumerate(BS):
    for sd, desc, dash in SIDES:
        d = L.run_dir(raw, B, H, sd)
        if not os.path.exists(os.path.join(d, "run.json")):
            continue
        cr, thr, info = L.load_run(d)
        cl = L.classify(cr, thr, L.make_ctx(info, np.load(os.path.join(d, "dead_first_j.npy"))))
        runs.append((B, sd, dg.SERIES[k % 4], dash, cr, thr, cl, info))
if not runs:
    raise SystemExit("no runs found")

print("B      side  class  stretches (x+)                 X_end    end     r_- min after   r_- at X_end   throat r_min -> r_end (t)        throat x+ end")
for B, sd, col, dash, cr, thr, cl, info in runs:
    st = ", ".join(f"{a:.3f}-{b:.3f}" for a, b in cl["stretches"]) or "none"
    tw = cl["throat"]
    ra = f"{cl['rm_after_min']:+.4f}" if cl["rm_after_min"] is not None else "n/a"
    re_ = f"{cl['rm_end']:+.4f}" if cl["rm_end"] is not None else "n/a"
    ts = f"{tw['r_min']:.4f} -> {tw['r_end']:.4f} ({tw['t_end']:.1f})" if tw else "n/a"
    xe = f"{cl['X_end']:.3f}" if cl["X_end"] is not None else "n/a"
    print(f"{B:<6g} {sd:<5} {cl['cls']:<6} {st:<30} {xe:<8} {cl['end']:<7} {ra:<15} {re_:<14} {ts:<32} {tw['xp_end']:.2f}" if tw else f"{B:<6g} {sd:<5} {cl['cls']}")

XMAX = max(info["x0p"] + info["N"] * info["h"] for *_, info in runs)
rm_all = np.concatenate([cr["rm"][cr["xp"] > 1.0] for B, sd, col, dash, cr, thr, cl, info in runs])
r_all = np.concatenate([thr["r"] for B, sd, col, dash, cr, thr, cl, info in runs])
lo_rm, hi_rm = float(rm_all.min()), float(rm_all.max())
pad = 0.08 * (hi_rm - lo_rm)
yr = (lo_rm - pad, hi_rm + pad)
logy = float(r_all.max() / max(r_all.min(), 1e-12)) > 10.0
rt = (float(r_all.min()) * 0.9, float(r_all.max()) * 1.1) if logy else (0.0, float(r_all.max()) * 1.05)

svg = dg.Svg(760)
X0, PW, PH = 86, 600, 190
y = 28
y = dg.caption(svg, 16, y, "r_- on the r_+ = 0 curve of family G against x+", f"h = {H:g}; r_- < 0 is trapped. Solid: collapse side, dashed: expansion side, which coincides with it.")
dg.legend(svg, X0 + PW, y - 12, [(f"B = {B:g}", col) for B, sd, col, dash, *_ in runs if sd == "m"])
xm, ym = dg.axes(svg, X0, y, PW, PH, (0, XMAX), yr, "x+ (a)", "r_- on r_+ = 0", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:+.2f}")
svg.line(X0, ym(0.0), X0 + PW, ym(0.0), dg.INK_SOFT, 1)
for B, sd, col, dash, cr, thr, cl, info in runs:
    o = np.argsort(cr["xp"], kind="stable")
    xs, ys = cr["xp"][o], cr["rm"][o]
    step = max(1, len(xs) // 1500)
    pts = " ".join(f"{xm(a):.1f},{ym(b_):.1f}" for a, b_ in zip(xs[::step], ys[::step]))
    svg.add('<polyline fill="none" stroke="' + col + '" stroke-width="1.5"' + (f' stroke-dasharray="{dash}"' if dash else "") + ' points="' + pts + '"><title>' +
            f"B = {B:g}, side {sd}: {cl['cls']}</title></polyline>")
mk = [r for r in runs if r[1] == "m" and r[6]["stretches"]]
if mk:
    ends_tr = sorted((r[6]["stretches"][0][1], r[0]) for r in mk)
    dg.callout(svg, xm(sum(e for e, _ in ends_tr) / len(ends_tr)), ym(0.0), "trapped until x+ = " + ", ".join(f"{e:.2f} (B = {B:g})" for e, B in ends_tr), dx=70, dy=-70)
xe_last = max((r for r in runs if r[6]["X_end"] is not None and r[6]["end"] != "reaches"), key=lambda r: r[6]["X_end"], default=None)
if xe_last:
    cr = xe_last[4]
    o = np.argsort(cr["xp"], kind="stable")
    dg.callout(svg, xm(cr["xp"][o][-1]), ym(cr["rm"][o][-1]), f"r_- = {cr['rm'][o][-1]:+.3f} where the curve leaves the grid", dx=60, dy=30)
y1 = y + PH + 84
y = dg.caption(svg, 16, y1, "Throat radius against x+", "the minimum of r on each slice t = const, at its x+ (the throat locus); no slice with a dead node")
xm2, ym2 = dg.axes(svg, X0, y, PW, PH, (0, XMAX), rt + (("log",) if logy else ()), "x+ of the throat (a)", "throat radius r_min (a)", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
for B, sd, col, dash, cr, thr, cl, info in runs:
    step = max(1, len(thr["xp"]) // 1500)
    pts = " ".join(f"{xm2(a):.1f},{ym2(b_):.1f}" for a, b_ in zip(thr["xp"][::step], thr["r"][::step]) if a >= 0 and b_ > 0)
    svg.add('<polyline fill="none" stroke="' + col + '" stroke-width="1.5"' + (f' stroke-dasharray="{dash}"' if dash else "") + ' points="' + pts + '"><title>' +
            f"B = {B:g}, side {sd}</title></polyline>")
ends_th = sorted((r[5]["r"][-1], r[0]) for r in runs if r[1] == "m")
if ends_th:
    dg.callout(svg, xm2(XMAX), ym2(ends_th[-1][0]), "r_min at x+ = 30: " + ", ".join(f"{v:.1f} (B = {B:g})" for v, B in reversed(ends_th)), dx=-30, dy=90)
body_bottom = y + PH + 44
ends = "; ".join(f"B {B:g} {sd}: x+ {cl['X_end']:.2f} ({cl['end']})" for B, sd, col, dash, cr, thr, cl, info in runs if cl["X_end"] is not None and cl["end"] != "reaches")
warn = [f"the r_+ = 0 curve ends before x+ = {XMAX:g}: {ends}"] if ends else []


def rev(path):
    try:
        return subprocess.check_output(["git", "-C", CODE, "log", "-1", "--format=%h", "--", "settled_mass_prompt_late.py"], text=True).strip()
    except (subprocess.SubprocessError, OSError):
        return "unknown"


h_ = dg.footnote(svg, [f"settled_mass_prompt_late.py {rev(CODE)} (dn.evolve, nf = 4, rcut = 0.05)",
                       f"RAW I381-mac, p*_h from #266, A = p*_h -/+ 1e-8, X = {XMAX:g}"], dg.host_specs(), warn, body_bottom,
                 repo_url="https://github.com/nmoinvaz/negative-mass")
open(out, "w").write(svg.finish(h_))
print("wrote", out)
