#!/usr/bin/env python3
"""Figure of #478: #401's formation split scanned toward the onset (F_ref = 1.01 .. 10) and the onset shift between h = 0.01 and 0.005.
usage: plot_settled_mass_first_law_split.py SPLIT_SCAN.json OUT.svg [CODEDIR]
SPLIT_SCAN.json is `split_scan.json`, written by `settled_mass_first_law_split.py analyze --out=DIR` (the same numbers as the output of record; the tables below are printed from it).
Panels: (A) the h agreement of M_ref and I_late by label, with the first trapped cell for comparison; (B) the shares of the fall of ln (M_end / r_th) carried by formation and flux, by label;
(C) the same for the fall of dM_end / dr_th; (D) the onset shift between the two h, measured against the level model. Graph primitives: the vendored data_graphs.py (the arriba graph-data skill's), unchanged."""
import json
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data_graphs as dg                  # noqa: E402

D = json.load(open(sys.argv[1]))
out = sys.argv[2]
CODE = sys.argv[3] if len(sys.argv) > 3 else os.path.expanduser("~/Source/negative-mass-i478/notes/wormhole_evolution")
FR = D["F_refs"]
HS = sorted({float(k.split("_")[0]) for k in D["shares"]}, reverse=True)           # 0.01, 0.005
SHAPE = {HS[0]: "circle", HS[-1]: "diamond"}
DX = {HS[0]: 0.94, HS[-1]: 1.06}
CX = {HS[0]: 0.80, HS[-1]: 0.88}                                                  # x positions of the first-trapped-cell markers (left of F_ref = 1)
X0, PW, PH = 86, 600, 190
svg = dg.Svg(760)
y = 28
LOGX = (0.7, 13.0, "log")
xfmt = lambda v: f"{v:g}"                                                          # noqa: E731


def whisker(xp, y0, y1, color):
    svg.line(xp, y0, xp, y1, color, 1.5)
    for yy in (y0, y1):
        svg.line(xp - 3, yy, xp + 3, yy, color, 1.5)


print("F_ref   max|dM_ref|  max|dI_late|  max|dx_ref|   n_def (h0/h1)")
for Fr in FR:
    t = D["hxf"][str(Fr)]
    print(f"{Fr:<6g}  {t.get('dM', float('nan')):.2e}    {t.get('dI', float('nan')):.2e}    {t.get('dx', float('nan')):.2e}    {t['n_def']}")
print(f"cell    {D['cell']['dM']:.2e}    {D['cell']['dI']:.2e}")

# panel A ---------------------------------------------------------------------------------------------------------------------------------------
y = dg.caption(svg, 16, y, "The two h agree on M_ref and I_late away from the onset", "Largest difference between h = 0.01 and 0.005 over the members, per label F_ref = F on the horizon; the bar of the issue is 3e-4. Squares: the first trapped cell (M_start, I_flux).")
vals = [D["hxf"][str(Fr)][k] for Fr in FR for k in ("dM", "dI") if k in D["hxf"][str(Fr)]] + [D["cell"]["dM"], D["cell"]["dI"], 3e-4]
lo, hi = 10 ** math.floor(math.log10(min(v for v in vals if v > 0))), 10 ** math.ceil(math.log10(max(vals)))
xm, ym = dg.axes(svg, X0, y, PW, PH, LOGX, (lo, hi, "log"), "label F_ref = e^{-f} on the horizon", "difference between the h (mass units)", xfmt=xfmt, yfmt=lambda v: f"{v:.0e}")
svg.line(X0, ym(3e-4), X0 + PW, ym(3e-4), dg.INK, 1)
svg.text(X0 + PW - 4, ym(3e-4) - 4, "bar 3e-4", size=10, anchor="end")
for key, nm, ci, dxs in (("dM", "M_ref", 0, 0.94), ("dI", "I_late", 1, 1.06)):
    for Fr in FR:
        v = D["hxf"][str(Fr)].get(key)
        if v:
            dg.marker(svg, "circle", xm(Fr * dxs), ym(v), dg.SERIES[ci], f"{nm}: F_ref {Fr:g}: max difference {v:.2e}")
    dg.marker(svg, "square", xm(0.84 * dxs), ym(D["cell"][key]), dg.SERIES[ci], f"{'M_start' if key == 'dM' else 'I_flux'} (first trapped cell): max difference {D['cell'][key]:.2e}")
svg.text(xm(0.84), y + PH - 6, "cell", size=10, anchor="middle")
dg.legend(svg, X0 + PW, y - 10, [("M_ref", dg.SERIES[0]), ("I_late", dg.SERIES[1])])
y += PH + 70


# panels B, C -----------------------------------------------------------------------------------------------------------------------------------
def share_panel(y, title, sub, which, ylim):
    y = dg.caption(svg, 16, y, title, sub)
    xm, ym = dg.axes(svg, X0, y, PW, PH, LOGX, ylim, "label F_ref = e^{-f} on the horizon", "share of the fall", xfmt=xfmt, yfmt=lambda v: f"{v:+.1f}")
    svg.line(X0, ym(0), X0 + PW, ym(0), dg.INK_SOFT, 1)
    svg.line(X0, ym(1), X0 + PW, ym(1), dg.INK_SOFT, 1)
    for key, nm, ci in (("form", "formation (M_ref)", 0), ("flux", "flux (I_late)", 1)):
        for h in HS:
            for Fr in FR:
                r = D["shares"].get(f"{h:g}_{Fr:g}", {}).get(which)
                if not r:
                    continue
                lo_, mid, hi_ = r["ci"][key][0], r["shares"][key], r["ci"][key][2]
                lo_, hi_ = max(lo_, ylim[0]), min(hi_, ylim[1])
                xp = xm(Fr * DX[h])
                whisker(xp, ym(lo_), ym(hi_), dg.SERIES[ci])
                dg.marker(svg, SHAPE[h], xp, ym(max(min(mid, ylim[1]), ylim[0])), dg.SERIES[ci], f"{nm}: h = {h:g}, F_ref {Fr:g}: {mid:+.2f} [{r['ci'][key][0]:+.2f}, {r['ci'][key][2]:+.2f}], verdict {r['verdict']}")
        cs = D.get("cell_shares", {})
    for h in HS:
        r = D.get("cell_shares", {}).get(f"{h:g}", {}).get(which)
        if r:
            for key, ci in (("form", 0), ("flux", 1)):
                lo_, hi_ = max(r["ci"][key][0], ylim[0]), min(r["ci"][key][2], ylim[1])
                xp = xm(CX[h])
                whisker(xp, ym(lo_), ym(hi_), dg.SERIES[ci])
                dg.marker(svg, "square", xp, ym(max(min(r["shares"][key], ylim[1]), ylim[0])), dg.SERIES[ci], f"first trapped cell, h = {h:g}: {key} {r['shares'][key]:+.2f} [{r['ci'][key][0]:+.2f}, {r['ci'][key][2]:+.2f}], verdict {r['verdict']}")
    svg.text(xm(0.84), y + PH - 6, "cell", size=10, anchor="middle")
    dg.legend(svg, X0 + PW, y - 10, [("formation", dg.SERIES[0]), ("flux", dg.SERIES[1]), (f"circle h = {HS[0]:g}, diamond h = {HS[-1]:g}, square cell", dg.SERIES[-1])])
    return y + PH + 70


def lims(which):
    v = [r[which]["ci"][k][j] for r in D["shares"].values() if r.get(which) for k in ("form", "flux") for j in (0, 2)] + [0.0, 1.0]
    return (max(min(v) - 0.1, -3.0), min(max(v) + 0.1, 4.0))


y = share_panel(y, "Shares of the fall of ln (M_end / r_th) in t_dep (t_dep = 30 .. 54)", "Slope of ln (formation part / r_th) and of ln (1 + flux part / formation part) over the slope of ln (M_end / r_th); bars: bootstrap 5 - 95 %.", "rat", lims("rat"))
y = share_panel(y, "Shares of the fall of dM_end / dr_th (window 30 .. 38 against 46 .. 54)", "Fall of the slope of M_ref and of I_late against r_th over the fall of the slope of M_end; bars: bootstrap 5 - 95 %, clipped at the axis.", "dm", lims("dm"))

# panel D ---------------------------------------------------------------------------------------------------------------------------------------
rows = D["onset"]
y = dg.caption(svg, 16, y, "Onset shift between the two h: measured and predicted by the level model", "S = x+_0(0.01) - x+_0(0.005), the first stored column; S_LV = Delta / s from r_- on the horizon. Lines: S_LV = S, +-20 %.")
sv = [r["S"] for r in rows] + [r["S_LV"] for r in rows]
lo, hi = min(sv + [0.0]), max(sv + [0.0])
pad = 0.08 * (hi - lo)
xm, ym = dg.axes(svg, X0, y, 380, PH, (lo - pad, hi + pad), (lo - pad, hi + pad), "measured shift S (x+)", "predicted shift S_LV (x+)", xfmt=lambda v: f"{v:+.2f}", yfmt=lambda v: f"{v:+.2f}")
a, b = lo - pad, hi + pad
for k, dash in ((1.0, dg.INK), (1.2, dg.INK_SOFT), (0.8, dg.INK_SOFT)):
    svg.line(xm(a), ym(k * a), xm(b), ym(k * b), dash, 1)
for r in rows:
    key = tuple(r["key"])
    named = key in (("400", 46), ("400", 50), ("387", 32)) or [key[0], key[1]] in ([ "400", 46], ["400", 50], ["387", 32])
    dg.marker(svg, "circle" if abs(r["S"]) >= 0.05 else "diamond", xm(r["S"]), ym(r["S_LV"]), dg.SERIES[0] if abs(r["S"]) >= 0.05 else dg.SERIES[-1],
              f"{key[0]} {key[1]}: S {r['S']:+.4f}, S_LV {r['S_LV']:+.4f}, Delta {r['D']:+.2e}, s {r['s']:+.4f}")
    if named:
        off = {("400", 46): (-34, 34), ("387", 32): (34, 30), ("400", 50): (40, 26)}[(key[0], key[1])]
        dg.callout(svg, xm(r["S"]), ym(r["S_LV"]), f"{key[0]} t_dep {key[1]}", dx=off[0], dy=off[1])
dg.legend(svg, X0 + 380, y - 10, [("|S| >= 0.05 (gated)", dg.SERIES[0]), ("smaller", dg.SERIES[-1])])
y += PH + 70
try:
    commit = subprocess.check_output(["git", "-C", CODE, "log", "-1", "--format=%h", "--", "settled_mass_first_law_split.py"], text=True).strip()
except (subprocess.SubprocessError, OSError):
    commit = "?"
height = dg.footnote(svg, [f"settled_mass_first_law_split.py {commit} on settled_mass_first_law.py (#401); stored runs of I267-mac, I387-mac, I400-mac; raw I478-mac (this folder)"], dg.host_specs(),
                     ["bars are bootstrap 5 - 95 % over members; shares beyond the axis are clipped"], y, repo_url="https://github.com/nmoinvaz/negative-mass")
open(out, "w").write(svg.finish(height))
print("wrote", out)
