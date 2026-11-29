#!/usr/bin/env python3
"""Figure of #400 and #402: the settled mass of family G (D = 4, B = 0.1) against the throat radius at departure for #387's members (corner 1, t_dep = 22 .. 38) and the corner-2 members (t_dep = 36 .. 56),
with #267's three-parameter relation frozen and committed before the chains (the prediction and its 6e-5 bar), the residual against the prediction, M / r_th and dM/dr_th between consecutive members.
usage: plot_settled_mass_restart_chain2.py RAWDIR OUT.svg [H1,H2] [I387ROOT]     (numbers from the same functions as settled_mass_restart_chain2.py analyze; RAWDIR holds runs/ and blind/prediction.json)
The graph primitives are the vendored data_graphs.py (the arriba graph-data skill's), unchanged."""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CODE = os.path.expanduser("~/Source/negative-mass-i400/notes/wormhole_evolution")
sys.path.insert(0, CODE)
import data_graphs as dg                  # noqa: E402
raw, out = sys.argv[1], sys.argv[2]
hs = tuple(float(x) for x in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.01, 0.005)
i387 = sys.argv[4] if len(sys.argv) > 4 else os.path.expanduser("~/Source/negative-mass-raw/I387-mac")
sys.argv = ["x"]
import settled_mass_restart_chain2 as c2   # noqa: E402

P = c2.CRIT
M = c2.load_members(raw, hs)
pred = json.load(open(os.path.join(raw, "blind", "prediction.json")))
colors = {0.01: dg.SERIES[1], 0.005: dg.SERIES[0], 0.02: dg.SERIES[2]}
DX = {0.01: -3.0, 0.005: 3.0, 0.02: 0.0}
T1 = (22.0, 24.0, 26.0, 28.0, 30.0, 32.0, 34.0, 36.0, 38.0)
GATE = set(P["t_gate"] + P["t_opt"])


def rows_of(h):
    """(corner, t_dep target, t_dep, r_th, M, g1, speed) of #387's grid members and the corner-2 members at this h, in t_dep order."""
    r = []
    for t in T1:
        m = c2.ref387(i387, h, t)
        if m is not None and m.get("plat1") is not None:
            r.append((1, t, m["t_dep"], m["r_th"], m["plat1"], m["g1"], m["speed"]))
    for t in sorted(P["t_gate"] + P["t_opt"] + P["t_sup"]):
        e = M.get((h, t))
        if e and e["m"] and e["m"].get("plat1") is not None:
            r.append((2, t, e["m"]["t_dep"], e["m"]["r_th"], e["m"]["plat1"], e["dep"]["g1"], e["dep"]["speed"]))
    return r


R = {h: rows_of(h) for h in hs}
print("h       corner  t_dep    r_th       M          M_pred (committed)  M - M_pred   M/r_th     dM/dr_th (from previous)")
for h in hs:
    prev = None
    for cn, t, td, rth, Mv, g1, sp in R[h]:
        key = f"h{h:g}/t{t:g}"
        mp = pred["members"][key]["M_pred"] if cn == 2 and key in pred["members"] else None
        rel = mp if mp is not None else (c2.relation(h, rth, g1, sp) if g1 == g1 else None)
        sl = (Mv - prev[4]) / (rth - prev[3]) if prev else float("nan")
        print(f"{h:<7g} {cn}       {td:6.3f}  {rth:.6f}  {Mv:.6f}  {('%.6f' % rel) if rel is not None else '   nan  ':<18}  {('%+.2e' % (Mv - rel)) if rel is not None else '   nan  '}  {Mv / rth:.6f}  {sl:8.4f}")
        prev = (cn, t, td, rth, Mv)

svg = dg.Svg(760)
X0, PW, PH = 86, 600, 190
y = 28
y = dg.caption(svg, 16, y, "Settled mass of G against the throat radius at departure, from a second corner (t = 34)",
               "Diamonds: #387 (corner t = 18), t_dep 22-38. Circles: corner-2 gating members; crosses: supplementary. Grey: the frozen relation, committed first (bar 6e-5).")
r_all = [x[3] for h in hs for x in R[h]]
M_all = [x[4] for h in hs for x in R[h]]
rlo, rhi = min(r_all) - 0.002, max(r_all) + 0.002
Mlo, Mhi = min(M_all) - 0.0007, max(M_all) + 0.0015
xm, ym = dg.axes(svg, X0, y, PW, PH, (rlo, rhi), (Mlo, Mhi), "throat radius at departure r_th(t_dep) (a)", "settled mass M (a)", xfmt=lambda v: f"{v:.3f}", yfmt=lambda v: f"{v:.4f}")
hf = hs[-1]
pts = sorted((v["r_th"], v["M_pred"]) for k, v in pred["members"].items() if v["h"] == hf and v["M_pred"] is not None and (v["h"], v["target"]) in M)
if pts:
    up = " ".join(f"{xm(a):.1f},{ym(b_ + P['bar_blind']):.1f}" for a, b_ in pts)
    dn_ = " ".join(f"{xm(a):.1f},{ym(b_ - P['bar_blind']):.1f}" for a, b_ in pts[::-1])
    svg.add('<polygon fill="' + dg.SERIES[-1] + '" fill-opacity="0.25" stroke="none" points="' + up + " " + dn_ + '"/>')
    svg.add('<polyline fill="none" stroke="' + dg.SERIES[-1] + '" stroke-width="1.5" points="' + " ".join(f"{xm(a):.1f},{ym(b_):.1f}" for a, b_ in pts) + '"/>')
for h in hs:
    for cn, t, td, rth, Mv, g1, sp in R[h]:
        shape = "diamond" if cn == 1 else ("circle" if t in GATE else "cross")
        dg.marker(svg, shape, xm(rth) + DX[h], ym(Mv), colors[h], f"h = {h:g}, corner {cn}, t_dep {td:.2f}: r_th {rth:.5f}, M {Mv:.5f}")
dg.legend(svg, X0 + PW, y - 10, [(f"h = {h:g}", colors[h]) for h in hs] + [(f"relation at h = {hf:g}, bar 6e-5", dg.SERIES[-1])])

y1 = y + PH + 100
y = dg.caption(svg, 16, y1, "Residual against #267's relation", "M - r_th (M_0 + 0.2300 g1 + 0.272 g1^2 + 0.78 rdot). Corner 2: committed prediction. #387: same formula, post hoc. Band: bar 6e-5.")
res = []
for h in hs:
    for cn, t, td, rth, Mv, g1, sp in R[h]:
        key = f"h{h:g}/t{t:g}"
        mp = pred["members"][key]["M_pred"] if cn == 2 and key in pred["members"] else (c2.relation(h, rth, g1, sp) if g1 == g1 else None)
        if mp is not None:
            res.append((h, cn, t, td, Mv - mp))
ylim = max(1.2e-4, 1.1 * max(abs(x[4]) for x in res)) if res else 1.2e-4
tmax = max(x[3] for x in res) + 1.0 if res else 60.0
xm2, ym2 = dg.axes(svg, X0, y, PW, PH, (20, tmax), (-ylim, ylim), "departure time t_dep (a)", "M - prediction", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:+.1e}")
svg.add(f'<rect x="{X0}" y="{ym2(P["bar_blind"]):.1f}" width="{PW}" height="{ym2(-P["bar_blind"]) - ym2(P["bar_blind"]):.1f}" fill="{dg.SERIES[-1]}" fill-opacity="0.25"/>')
svg.line(X0, ym2(0), X0 + PW, ym2(0), dg.SERIES[-1], 1)
for h, cn, t, td, r_ in res:
    shape = "diamond" if cn == 1 else ("circle" if t in GATE else "cross")
    dg.marker(svg, shape, xm2(td) + DX[h], ym2(r_), colors[h], f"h = {h:g}, corner {cn}, t_dep {td:.2f}: {r_:+.2e}")

y2 = y1 + PH + 100
y = dg.caption(svg, 16, y2, "M / r_th along the stall", "reported, gates nothing: #387's ratio varies by 1e-4 over t_dep = 22 .. 38")
vals = [x[4] / x[3] for h in hs for x in R[h]]
lo_, hi_ = min(vals) - 4e-5, max(vals) + 4e-5
xm3, ym3 = dg.axes(svg, X0, y, PW, PH, (20, tmax), (lo_, hi_), "departure time t_dep (a)", "M / r_th", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.5f}")
for h in hs:
    for cn, t, td, rth, Mv, g1, sp in R[h]:
        shape = "diamond" if cn == 1 else ("circle" if t in GATE else "cross")
        dg.marker(svg, shape, xm3(td) + DX[h], ym3(Mv / rth), colors[h], f"h = {h:g}, corner {cn}, t_dep {td:.2f}: {Mv / rth:.6f}")

y3 = y2 + PH + 100
y = dg.caption(svg, 16, y3, "Local slope dM/dr_th between consecutive members", "reported, gates nothing: #387's slope falls from 0.257 (24) to 0.2275 (38); markers at the later member's t_dep")
sl_all = []
for h in hs:
    prev = None
    for cn, t, td, rth, Mv, g1, sp in R[h]:
        if prev is not None and cn == prev[0]:
            sl_all.append((h, cn, t, td, (Mv - prev[4]) / (rth - prev[3])))
        prev = (cn, t, td, rth, Mv)
if sl_all:
    slo, shi = min(x[4] for x in sl_all) - 0.01, max(x[4] for x in sl_all) + 0.01
    xm4, ym4 = dg.axes(svg, X0, y, PW, PH, (20, tmax), (slo, shi), "departure time t_dep (a)", "dM/dr_th", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:.3f}")
    for h, cn, t, td, s_ in sl_all:
        shape = "diamond" if cn == 1 else ("circle" if t in GATE else "cross")
        dg.marker(svg, shape, xm4(td) + DX[h], ym4(s_), colors[h], f"h = {h:g}, corner {cn}, t_dep {td:.2f}: {s_:.4f}")
try:
    commit = subprocess.check_output(["git", "-C", os.path.expanduser("~/Source/negative-mass-i400"), "log", "-1", "--format=%h", "--", "notes/wormhole_evolution/settled_mass_restart_chain2.py"], text=True).strip()
except (subprocess.SubprocessError, OSError):
    commit = "?"
height = dg.footnote(svg, [f"settled_mass_restart_chain2.py {commit}; inputs I388-mac, I284-mac, I387-mac"], dg.host_specs(),
                     ["corner 2 at t_dep = 36, 38: gamma_1 from 3, 4 radii (partial profile; not new t_dep)", "t_dep = 56 is within 100x of the data floor: speed off by 1.5e-5"],
                     y3 + PH + 100, repo_url="https://github.com/nmoinvaz/negative-mass")
open(out, "w").write(svg.finish(height))
print("wrote", out)
