#!/usr/bin/env python3
"""Residual graph of #306: |M - predicted| by member for P4, the selected fourth column and the best column.

    python3 graph_residuals.py results.json out.svg [code_commit]

results.json is the `--json` output of settled_mass_fourth.py (record). Panel A: in-sample residuals of each
column's refit over the 30 members (REF, e12 in). Panel B: the fifteen's refit predicting the fifteen held-out
members (N, X, Y, Z, T). Standard library only; drawing primitives from the vendored data_graphs.py.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data_graphs as dg   # noqa: E402

BAR = 6e-5
FLOOR = 1e-7
COLS = ("g3", "v2", "gv", "rm1", "m0f", "td")
SEL = [None]
NAMES = {"P4": "P4 (a, b, c)", "g3": "+ gamma_1^3", "v2": "+ rdot^2", "gv": "+ gamma_1 rdot", "rm1": "+ (r_th - 1)", "m0f": "+ free M_0", "td": "+ t_dep"}


def groups(routes, members):
    out = []
    for r, names in routes.items():
        names = [n for n in names if n in members]
        if names:
            out.append((r, names))
    return out


def color_of(label):
    """P4 is the reference and takes the neutral last slot; the selected column and the best column take the first two."""
    return dg.SERIES[-1] if label == NAMES["P4"] else dg.SERIES[0 if label == NAMES[SEL[0]] else 1]


def panel(svg, y0, title, sub, grp, series, xlabel, calls=()):
    """One dot plot: members grouped by route on x, |M - predicted| on a log y axis."""
    x, w, h = 84, 780, 230
    top = dg.caption(svg, 16, y0, title, sub)
    pos, labels, i = {}, [], 0
    for r, names in grp:
        first = i
        for n in names:
            pos[n] = i
            i += 1
        labels.append((r, (first + i - 1) / 2))
        i += 0.8
    nx = i - 0.8
    xmap, ymap = dg.axes(svg, x, top, w, h, (-0.7, nx + 0.7), (FLOOR, 1e-3, "log"), xlabel, "|M - predicted|",
                         xfmt=lambda v: "", yfmt=lambda v: f"{v:.0e}")
    for r, c in labels:
        svg.text(xmap(c), top + h + 15, r, size=11, fill=dg.INK, anchor="middle")
    yb = ymap(BAR)
    svg.add(f'<line x1="{x}" y1="{yb:.1f}" x2="{x + w}" y2="{yb:.1f}" stroke="{dg.INK}" stroke-width="1.2" stroke-dasharray="5 4"/>')
    svg.text(x + 6, yb - 5, "bar 6e-5", size=10, fill=dg.INK, anchor="start")
    pts = {k: {n: (xmap(pos[n]), ymap(max(abs(v), FLOOR))) for n, v in vals} for k, (_, vals) in enumerate(series)}
    pts = dg.dodge_markers(pts)
    for k, (label, vals) in enumerate(series):
        for n, v in vals:
            px, py = pts[k][n]
            dg.marker(svg, dg.SHAPES[k], px, py, color_of(label), f"{label} {n}: M - predicted {v:+.3e}")
    for k, n, text, dx, dy in calls:
        px, py = pts[k][n]
        dg.callout(svg, px, py, text, dx, dy)
    dg.better_hint(svg, x, top, w, h, "right", label="smaller", reverse=True)
    dg.legend(svg, x + w, top - 6, [(lab, color_of(lab)) for lab, _ in series])
    return top + h + 46


def main():
    res = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    commit = sys.argv[3] if len(sys.argv) > 3 else "uncommitted"
    fits, routes, sel = res["fits"], res["routes"], res["selected"]
    SEL[0] = sel
    members = set(res["members"])
    s30 = {m: max(abs(v) for v in fits[f"REF|{m}|S30|ALL.with"]["ins"]) for m in ("P4",) + COLS}
    best = min(COLS, key=lambda m: s30[m])
    shown = ["P4", sel] + ([best] if best != sel else [])
    held = [n for r in ("N", "X", "Y", "Z", "T") for n in routes[r] if n in members]
    fifteen = [n for r in ("B", "delta", "W", "C") for n in routes[r]]
    svg = dg.Svg(900)
    serA = [(NAMES[m], list(zip(fits[f"REF|{m}|S30|ALL.with"]["fit"], fits[f"REF|{m}|S30|ALL.with"]["ins"]))) for m in shown]
    serB = [(NAMES[m], list(zip(fits[f"REF|{m}|S15|HO.with"]["pred"], fits[f"REF|{m}|S15|HO.with"]["res"]))) for m in shown]
    y = 28
    y = panel(svg, y, "In-sample residual of the refit over the 30 members (REF, e12 in)",
              f"largest: " + ", ".join(f"{NAMES[m]} {s30[m]:.2e}" for m in shown) + "; lower is better", groups(routes, set(fifteen) | set(held)), serA,
              "route (members in order)", calls=[(1, "e12", "e12: 1.1e-4 in P4 and rm1", -30, -42)])
    y = panel(svg, y + 8, "The fifteen's refit predicting the held-out members (REF, e12 in the fit)",
              "no member of these routes is in the fit; lower is better", groups({r: routes[r] for r in ("N", "X", "Y", "Z", "T")}, members), serB,
              "held-out route", calls=[(1, "X2", "X2: rm1 misses by 2.2e-4", 34, -34), (1, "T3", "T3: 3.1e-4", -30, -20)])
    warn = ["e12 roundoff scatter 9.6e-5 at h = 0.005 (#285)", "loaded host (load average above 50 on 10 cores)"]
    height = dg.footnote(svg, [f"settled_mass_fourth.py {commit}", "stored runs of #343, #342, #320 at eps = 1e-3"], dg.host_specs(), warn, y,
                         repo_url="https://github.com/nmoinvaz/negative-mass-raw")
    open(out, "w").write(svg.finish(height))
    print("column   S30 in-sample max (REF, e12 in)")
    for m in ("P4",) + COLS:
        print(f"  {m:4s}   {s30[m]:.3e}" + ("   <- selected" if m == sel else "") + ("   <- best" if m == best else ""))
    print("held-out, M - predicted by member")
    print("  member " + " ".join(f"{m:>11s}" for m in shown))
    for j, n in enumerate(held):
        row = []
        for m in shown:
            f = fits[f"REF|{m}|S15|HO.with"]
            row.append(f"{f['res'][f['pred'].index(n)]:+11.3e}")
        print(f"  {n:6s} " + " ".join(row))
    print("wrote", out)


if __name__ == "__main__":
    main()
