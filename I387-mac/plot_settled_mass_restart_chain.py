#!/usr/bin/env python3
"""Figure of #387: the settled mass of family G (D = 4, B = 0.1) against the throat radius at departure, for #267's members (delta = 1e-7 .. 1e-12) and the restart members
(t_dep = 22 .. 38), with the issue's prediction M(1e-12) + 0.277 (r_th - r_th(1e-12)) and its bar, the residual against t_dep, and M / r_th.
usage: plot_settled_mass_restart_chain.py RAWDIR OUT.svg [H1,H2] [I284ROOT]     (numbers from the same functions as settled_mass_restart_chain.py analyze)
The graph primitives are the vendored data_graphs.py (the arriba graph-data skill's), unchanged."""
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
NOTES = os.path.expanduser("~/Source/negative-mass-i387/notes/wormhole_evolution")
sys.path.insert(0, NOTES)
import data_graphs as dg                  # noqa: E402
raw, out = sys.argv[1], sys.argv[2]
hs = tuple(float(x) for x in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.01, 0.005)
sys.argv = ["x"]
import settled_mass_restart_chain as ch   # noqa: E402

b, g = ch.b, ch.g
P = ch.CRIT
M = ch.load_members(raw, hs)
refs = {h: ch.ref267(h) for h in hs}


def member267(h, e):
    base = f"{ch.I267}/runs/G_B0.1/h{h:g}/e{e}"
    import json
    ee = dict(h=h, loc=dict(np.load(base + "/member/locus.npz")), m=json.load(open(base + "/member/member.json")))
    s = dict(np.load(base + "/chain/series.npz"))
    m = b.member_at(ee, P["eps_dep"], "m")
    return m["t_dep"], m["r_th"], g.summary_g(s, h)["plat1"]


hf = hs[-1]
m267 = {h: [member267(h, e) for e in range(7, 13)] for h in hs}
colors = {0.01: dg.SERIES[1], 0.005: dg.SERIES[0]}
DX = {0.01: -4.0, 0.005: 4.0}                  # markers of the two h and the two arms would sit on top of each other: offset in x by a few px
DA = {"grid": -2.0, "resolve": 2.0}
print("h       series        t_dep    r_th       M          M_pred     M - M_pred")
rows_out = []
for h in hs:
    rf = refs[h]
    for t_, r_, M_ in m267[h]:
        print(f"{h:<7g} #267 member  {t_:7.3f}  {r_:.6f}  {M_:.6f}  {rf['M'] + P['slope'] * (r_ - rf['r_th']):.6f}  {M_ - rf['M'] - P['slope'] * (r_ - rf['r_th']):+.2e}")
    for (hh, arm, t), m in sorted(M.items(), key=lambda kv: (kv[0][0], kv[0][1], 1e9 if kv[0][2] == "link" else kv[0][2])):
        if hh != h or t == "link" or m.get("plat1") is None:
            continue
        mp = rf["M"] + P["slope"] * (m["r_th"] - rf["r_th"])
        print(f"{h:<7g} restart {arm:<7} {m['t_dep']:7.3f}  {m['r_th']:.6f}  {m['plat1']:.6f}  {mp:.6f}  {m['plat1'] - mp:+.2e}")

svg = dg.Svg(760)
X0, PW, PH = 86, 600, 190
y = 28
y = dg.caption(svg, 16, y, "Settled mass of G against the throat radius at departure, beyond #267's floor",
               "Circles: #267's members 1e-7 .. 1e-12; diamonds (grid), triangles (resolve): restart members t_dep = 22 .. 38. M: plateau at e^-f = 1.57e6.")
r_all = [r_ for h in hs for _, r_, _ in m267[h]] + [m["r_th"] for m in M.values() if m.get("plat1") is not None]
M_all = [M_ for h in hs for _, _, M_ in m267[h]] + [m["plat1"] for m in M.values() if m.get("plat1") is not None]
rlo, rhi = min(r_all) - 0.001, max(r_all) + 0.001
Mlo, Mhi = min(M_all) - 0.0005, max(M_all) + 0.0015
xm, ym = dg.axes(svg, X0, y, PW, PH, (rlo, rhi), (Mlo, Mhi), "throat radius at departure r_th(t_dep) (a)", "settled mass M (a)", xfmt=lambda v: f"{v:.3f}", yfmt=lambda v: f"{v:.4f}")
rf = refs[hf]
rr = np.array([rlo, rhi])
line_ = rf["M"] + P["slope"] * (rr - rf["r_th"])
svg.add('<polygon fill="' + dg.SERIES[-1] + '" fill-opacity="0.25" stroke="none" points="' + " ".join(f"{xm(a):.1f},{ym(b_ + P['bar_pred']):.1f}" for a, b_ in zip(rr, line_)) + " " + " ".join(f"{xm(a):.1f},{ym(b_ - P['bar_pred']):.1f}" for a, b_ in zip(rr[::-1], line_[::-1])) + '"/>')
svg.add('<polyline fill="none" stroke="' + dg.SERIES[-1] + '" stroke-width="1.5" points="' + " ".join(f"{xm(a):.1f},{ym(b_):.1f}" for a, b_ in zip(rr, line_)) + '"/>')
for h in hs:
    for t_, r_, M_ in m267[h]:
        dg.marker(svg, "circle", xm(r_) + DX[h], ym(M_), colors[h], f"#267 h = {h:g}, t_dep {t_:.2f}: r_th {r_:.5f}, M {M_:.5f}")
    for (hh, arm, t), m in M.items():
        if hh != h or t == "link" or m.get("plat1") is None:
            continue
        dg.marker(svg, "diamond" if arm == "grid" else "triangle", xm(m["r_th"]) + DX[h] + DA[arm], ym(m["plat1"]), colors[h], f"h = {h:g}, {arm}, t_dep {m['t_dep']:.2f}: r_th {m['r_th']:.5f}, M {m['plat1']:.5f}")
dg.legend(svg, X0 + PW, y - 10, [(f"h = {h:g}", colors[h]) for h in hs] + [("prediction, bar 6e-5", dg.SERIES[-1])])

y1 = y + PH + 100
y = dg.caption(svg, 16, y1, "Residual against the prediction", "M - [M(1e-12) + 0.277 (r_th - r_th(1e-12))], #267's e12 at the same h as reference; band: the bar 6e-5. Markers offset in x by a few px (h, arm).")
res_all = []
for (h, arm, t), m in M.items():
    if t != "link" and m.get("plat1") is not None:
        res_all.append(m["plat1"] - refs[h]["M"] - P["slope"] * (m["r_th"] - refs[h]["r_th"]))
ylim = max(1.2e-4, 1.1 * max(abs(x) for x in res_all)) if res_all else 1.2e-4
xm2, ym2 = dg.axes(svg, X0, y, PW, PH, (20, 40), (-ylim, 0.25 * ylim), "departure time t_dep (a)", "M - prediction", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:+.1e}")
svg.add(f'<rect x="{X0}" y="{ym2(P["bar_pred"]):.1f}" width="{PW}" height="{ym2(-P["bar_pred"]) - ym2(P["bar_pred"]):.1f}" fill="{dg.SERIES[-1]}" fill-opacity="0.25"/>')
svg.line(X0, ym2(0), X0 + PW, ym2(0), dg.SERIES[-1], 1)
for (h, arm, t), m in M.items():
    if t == "link" or m.get("plat1") is None:
        continue
    res = m["plat1"] - refs[h]["M"] - P["slope"] * (m["r_th"] - refs[h]["r_th"])
    dg.marker(svg, "diamond" if arm == "grid" else "triangle", xm2(m["t_dep"]) + DX[h] + DA[arm], ym2(res), colors[h], f"h = {h:g}, {arm}, t_dep {m['t_dep']:.2f}: {res:+.2e}")

k38 = M.get((hf, "grid", 38.0))
if k38 is not None and k38.get("plat1") is not None:
    r38 = k38["plat1"] - refs[hf]["M"] - P["slope"] * (k38["r_th"] - refs[hf]["r_th"])
    dg.callout(svg, xm2(k38["t_dep"]) + DX[hf] + DA["grid"], ym2(r38), f"t_dep = 38: {r38:+.2e}", dx=-130, dy=-30)
y2 = y1 + PH + 100
y = dg.caption(svg, 16, y2, "M / r_th along the stall", "post hoc: the ratio varies by 1e-4 (0.23560 .. 0.23570, peak near t_dep = 30) over t_dep = 22 .. 38 while r_th rises by 2.2 %")
vals = [m["plat1"] / m["r_th"] for m in M.values() if m.get("plat1") is not None]
lo_, hi_ = min(vals) - 4e-5, max(vals) + 4e-5
xm3, ym3 = dg.axes(svg, X0, y, PW, PH, (20, 40), (lo_, hi_), "departure time t_dep (a)", "M / r_th", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.5f}")
for (h, arm, t), m in M.items():
    if t == "link" or m.get("plat1") is None:
        continue
    dg.marker(svg, "diamond" if arm == "grid" else "triangle", xm3(m["t_dep"]) + DX[h] + DA[arm], ym3(m["plat1"] / m["r_th"]), colors[h], f"h = {h:g}, {arm}, t_dep {m['t_dep']:.2f}: {m['plat1'] / m['r_th']:.6f}")
try:
    commit = subprocess.check_output(["git", "-C", os.path.expanduser("~/Source/negative-mass-i387"), "log", "-1", "--format=%h", "--", "notes/wormhole_evolution/settled_mass_restart_chain.py"], text=True).strip()
except (subprocess.SubprocessError, OSError):
    commit = "?"
height = dg.footnote(svg, [f"settled_mass_restart_chain.py {commit}; inputs I284-mac, I267-mac"], dg.host_specs(),
                     ["resolve arm at t_dep = 38 is read at its floor (t_dep 38.5 at h = 0.005): post hoc, gates nothing"],
                     y2 + PH + 100, repo_url="https://github.com/nmoinvaz/negative-mass")
open(out, "w").write(svg.finish(height))
print("wrote", out)
