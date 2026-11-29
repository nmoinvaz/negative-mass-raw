#!/usr/bin/env python3
"""Figure of #401: the first-law terms of the settled mass of family G (D = 4, B = 0.1) against the departure time t_dep.
usage: plot_settled_mass_first_law.py MEMBERS.json OUT.svg [CODEDIR]
MEMBERS.json is `first_law_members.json`, written by `settled_mass_first_law.py analyze --out=DIR` (the same numbers as the output of record); the table below is printed from it.
Panels: (A) the change of M_start, of the flux accreted after it and of the settled mass M_end (their sum) against the member at t_dep = 38 (first trapped cell split);
(B) the same with the split at F = e^{-f} = 2 (interpolated: no first-cell quantization); (C) the parts of ln (M_end / r_th) (formation, flux) against t_dep; (D) M_start - r_th / 2 and
the closure. The graph primitives are the vendored data_graphs.py (the arriba graph-data skill's), unchanged."""
import json
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data_graphs as dg                  # noqa: E402

rows = json.load(open(sys.argv[1]))
out = sys.argv[2]
CODE = sys.argv[3] if len(sys.argv) > 3 else os.path.expanduser("~/Source/negative-mass-i401/notes/wormhole_evolution")
F2 = "2.0"
HS = sorted({r["h"] for r in rows if r["set"] in ("387", "400")}, reverse=True)
colors = {0.02: dg.SERIES[2], 0.01: dg.SERIES[1], 0.005: dg.SERIES[0]}
DX = {0.02: 0.0, 0.01: -3.0, 0.005: 3.0}
SHAPE = {"267": "square", "387": "diamond", "400": "circle"}


def mem(h):
    return sorted([r for r in rows if r["h"] == h and r["label"] != "link" and (r["set"] != "267" or r["label"] >= 7) and r["r_th"] == r["r_th"]], key=lambda r: (r["t_dep"], r["set"]))


def ref(h):
    """The member at t_dep = 38 of #387 (corner 1) at this h: the zero of the changes."""
    return [r for r in mem(h) if r["set"] == "387" and abs(r["t_dep"] - 38.0) < 0.1][0]


def parts(r, var):
    if var == "cell":
        return r["M_start"], r["I_all"]
    q = r["ref"][F2]
    return q["M_ref"], q["I_late"]


print("h       set  label  t_dep    r_th      M_start   M_ref(F=2)  I_flux     I_late(F>=2)  M_end     M_end/r_th   ln u (cell)  ln(1+phi)   ln u (F=2)  ln(1+phi)(F=2)  closure")
for h in HS:
    for r in mem(h):
        Mf, I = parts(r, "cell")
        Mf2, I2 = parts(r, F2)
        print(f"{h:<7g} {r['set']:4s} {str(r['label']):5s} {r['t_dep']:7.3f}  {r['r_th']:.6f}  {Mf:.6f}  {Mf2:.6f}    {I:+.6f}  {I2:+.6f}      {r['plat1']:.6f}  {r['plat1'] / r['r_th']:.6f}   "
              f"{math.log(Mf / r['r_th']):+.6f}   {math.log((Mf + I) / Mf):+.6f}   {math.log(Mf2 / r['r_th']):+.6f}   {math.log((Mf2 + I2) / Mf2):+.6f}      {r['close']:+.2e}")

svg = dg.Svg(760)
X0, PW, PH = 86, 600, 190
tmax = max(r["t_dep"] for h in HS for r in mem(h)) + 1.0
y = 28
y1 = y


def panel(y, title, sub, series, ylabel, yfmt, pad=0.08, ylim=None, tmin=0.0):
    """series: list of (name, color index, fn(r) -> value, shapes by set); one marker per member and h, lines between consecutive stall members of the same set at the finest h."""
    y = dg.caption(svg, 16, y, title, sub)
    vals = [fn(r, h) for h in HS for (_, _, fn) in series for r in mem(h) if r["t_dep"] >= tmin and fn(r, h) == fn(r, h)]
    lo, hi = (min(vals), max(vals)) if ylim is None else ylim
    sp = (hi - lo) or 1.0
    xm, ym = dg.axes(svg, X0, y, PW, PH, ((8 if tmin == 0.0 else tmin - 1.5), tmax), (lo - pad * sp, hi + pad * sp), "departure time t_dep (a)", ylabel, xfmt=lambda v: f"{v:g}", yfmt=yfmt)
    for h in HS:
        for k, (nm, ci, fn) in enumerate(series):
            for r in mem(h):
                v = fn(r, h)
                if v == v and r["t_dep"] >= tmin:
                    dg.marker(svg, SHAPE[r["set"]], xm(r["t_dep"]) + DX[h] + (k - (len(series) - 1) / 2) * 0.0, ym(v), dg.SERIES[ci] if len(HS) == 1 else (dg.SERIES[ci] if h == HS[-1] else dg.SERIES[ci]),
                              f"{nm}: h = {h:g}, {r['set']} {r['label']}, t_dep {r['t_dep']:.2f}: {v:+.3e}")
    dg.legend(svg, X0 + PW, y - 10, [(nm, dg.SERIES[ci]) for nm, ci, _ in series])
    return y + PH + 100


h0 = HS[-1]                      # the finest h is the record's primary; the coarser one is drawn lighter by its marker offset only
refs = {h: ref(h) for h in HS}


def dA(var, key):
    def fn(r, h):
        a, b = parts(r, var), parts(refs[h], var)
        if key == "form":
            return a[0] - b[0]
        if key == "flux":
            return a[1] - b[1]
        return r["plat1"] - refs[h]["plat1"]
    return fn


y = panel(y, "Change of the first-law terms against the member at t_dep = 38 (formation at the first trapped cell)",
          "Squares #267 (e = 7..12), diamonds #387 (corner 1), circles #400 (corner 2); both h. M_end = M_start + I_flux up to the closure (D).",
          [("M_start", 0, dA("cell", "form")), ("I_flux (after it)", 1, dA("cell", "flux")), ("M_end", 3, dA("cell", "end"))], "change against t_dep = 38", lambda v: f"{v:+.4f}")
y = panel(y, "The same with the split at F = e^{-f} = 2 (interpolated, no first-cell quantization)",
          "M_ref = M at F = 2, I_late = the flux integral from there. The jitter of M_start and I_flux in the panel above cancels in their sum.",
          [("M_ref (F = 2)", 0, dA(F2, "form")), ("I_late", 1, dA(F2, "flux")), ("M_end", 3, dA(F2, "end"))], "change against t_dep = 38", lambda v: f"{v:+.4f}")


def lnparts(var, key):
    def fn(r, h):
        Mf, I = parts(r, var)
        b = parts(refs[h], var)
        if key == "form":
            return (math.log(Mf / r["r_th"]) - math.log(b[0] / refs[h]["r_th"])) * 1e4
        if key == "flux":
            return (math.log((Mf + I) / Mf) - math.log((b[0] + b[1]) / b[0])) * 1e4
        return (math.log(r["plat1"] / r["r_th"]) - math.log(refs[h]["plat1"] / refs[h]["r_th"])) * 1e4
    return fn


y = panel(y, "Parts of ln (M_end / r_th) against t_dep, F = 2 split, stall members (units of 1e-4, against t_dep = 38)",
          "ln u = ln (M_ref / r_th) (formation), ln (1 + phi) = ln ((M_ref + I_late) / M_ref) (flux). Their sum is ln (M_end / r_th). #387 and #400 only (t_dep >= 21).",
          [("ln u (formation)", 0, lnparts(F2, "form")), ("ln (1 + phi) (flux)", 1, lnparts(F2, "flux")), ("ln (M_end / r_th)", 3, lnparts(F2, "end"))], "1e-4 against t_dep = 38", lambda v: f"{v:+.1f}", tmin=21.0)
y = panel(y, "The member's mass at departure and the closure",
          "M_start - r_th / 2 (r_th / 2 = the static member's mass function at its throat), and plateau - M_start - I_flux.",
          [("M_start - r_th/2", 0, lambda r, h: r["M_start"] - 0.5 * r["r_th"]), ("closure x 20", 1, lambda r, h: 20.0 * r["close"])], "mass (a)", lambda v: f"{v:+.4f}")
hx_max = 0.0
_by = {}
for r in rows:
    if r["set"] in ("387", "400") and r["label"] != "link":
        _by.setdefault((r["set"], r["label"]), {})[r["h"]] = r
for _d in _by.values():
    if len(_d) == 2:
        _a, _b = _d.values()
        hx_max = max(hx_max, abs(_a["M_start"] - _b["M_start"]), abs(_a["I_all"] - _b["I_all"]))
try:
    commit = subprocess.check_output(["git", "-C", CODE, "log", "-1", "--format=%h", "--", "settled_mass_first_law.py"], text=True).strip()
except (subprocess.SubprocessError, OSError):
    commit = "?"
height = dg.footnote(svg, [f"settled_mass_first_law.py {commit}; inputs I267-mac, I387-mac, I400-mac, I266-mac"], dg.host_specs(),
                     [f"panel A: the first trapped column depends on h by up to 9 columns: M_start and I_flux differ oppositely, by up to {hx_max:.1e} between h = 0.01 and 0.005 (HX fails, bar 3e-4)", "closure drawn x 20"], y, repo_url="https://github.com/nmoinvaz/negative-mass")
open(out, "w").write(svg.finish(height))
print("wrote", out)
