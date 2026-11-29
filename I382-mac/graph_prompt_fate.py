#!/usr/bin/env python3
"""Figures of #382: family G's fate against the ghost amplitude A, and r_- on the r_+ = 0 curve against A, B = 0.175 and 0.2, both h.
usage: graph_prompt_fate.py RAWROOT OUTDIR [BS=0.175,0.2]
RAWROOT holds points/B<B>_h<h>.jsonl, bisect/*.json and runs/B<B>_h<h>/<tag>/crossings.npz of settled_mass_prompt_fate.py. Writes
OUTDIR/fate_vs_A.svg and OUTDIR/rm_min_vs_A.svg and prints the numbers of both as a table. The x axis is A / p*_h, in three views per B: the whole
scan on a log axis (A = 0 sits at the left edge, labeled), a linear zoom on 0.985 to 1.005 where the threshold lies, and a window on the two boundaries
(the declared RC | LTd one and the post hoc ET edge). p*_h is #266's threshold at that B and h. The graph primitives are the vendored data_graphs.py (the arriba graph-data skill's), unchanged."""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data_graphs as dg                  # noqa: E402

raw, outdir = sys.argv[1], sys.argv[2]
BS = [float(v) for v in sys.argv[3].split(",")] if len(sys.argv) > 3 else [0.175, 0.2]
HS = (0.01, 0.005)
CODE = os.path.expanduser("~/Source/negative-mass-i382/notes/wormhole_evolution")
ROWS = ["LT", "LTd", "RC", "U", "ET"]                         # top to bottom; the class on the grid, LTd = trapped region to the singularity
YSTEP = 2                                                     # rows sit on the axis's tick grid (0, 2, 4, ...) so every row is labeled
VIEWS = [("full", (0.06, 12.0, "log"), "A / p*_h"), ("zoom", (0.985, 1.005), "A / p*_h, zoom on the threshold"), ("edge", None, "A / p*_h, the two boundaries")]
X0F = 0.07                                                    # where A = 0 is drawn on the log axis


def load(B, h):
    p = os.path.join(raw, "points", f"B{B:g}_h{h:g}.jsonl")
    if not os.path.exists(p):
        return []
    rows = [json.loads(ln) for ln in open(p) if ln.strip()]
    keep = [r for r in rows if r["kind"] in ("ref", "step1", "scan_dn", "scan_up", "bis", "bise") and r.get("mutation") is None]
    return sorted(keep, key=lambda r: r["A"])


def run_tag(B, h, r):
    """Directory of a record's tables: a bisection record keeps tables only at the two ends of its final bracket."""
    if r["kind"] not in ("bis", "bise"):
        return r["tag"]
    dirn = r["tag"].split("_")[1]
    sfx = "_et" if r["kind"] == "bise" else ""
    bp = os.path.join(raw, "bisect", f"B{B:g}_h{h:g}_{dirn}{sfx}.json")
    if os.path.exists(bp):
        for side in ("in", "out"):
            if json.load(open(bp))["ends"][side]["tag"] == r["tag"]:
                return f"bisend_{dirn}{sfx}_{side}"
    return None


def rm_min(B, h, r):
    t = run_tag(B, h, r)
    if t is None:
        return None
    d = os.path.join(raw, "runs", f"B{B:g}_h{h:g}", t, "crossings.npz")
    if not os.path.exists(d):
        return None
    z = np.load(d)
    m = z["xp"] > 2.0
    return float(z["rm"][m].min()) if m.any() else None


def xr(r):
    return r["A"] / r["ps"] if r["A"] > 0 else X0F


data = {(B, h): load(B, h) for B in BS for h in HS}
if not any(data.values()):
    raise SystemExit("no points found")

print("B      h      p*_h                 tag            A/p*_h     label  class  end      X_end    r_- min (x+ > 2)")
for (B, h), rows in data.items():
    for r in rows:
        m = rm_min(B, h, r)
        xe = "n/a" if r["X_end"] is None else f"{r['X_end']:.2f}"
        print(f"{B:<6g} {h:<6g} {r['ps']:<20.15g} {r['tag']:<14} {r['ratio']:<10.6f} {r['label']:<6} {r['cls'] or '-':<6} {r['end'] or '-':<8} {xe:<8} " + ("n/a" if m is None else f"{m:+.4f}"))


def rev():
    try:
        return subprocess.check_output(["git", "-C", CODE, "log", "-1", "--format=%h", "--", "settled_mass_prompt_fate.py"], text=True).strip() or "uncommitted"
    except (subprocess.SubprocessError, OSError):
        return "unknown"


def ends_out(B, h, sfx=""):
    """The outer end of the final bracket of the downward bisection (LTd for the declared one, not ET for the ET edge), or None."""
    bp = os.path.join(raw, "bisect", f"B{B:g}_h{h:g}_dn{sfx}.json")
    if not os.path.exists(bp):
        return None
    tag = json.load(open(bp))["ends"]["out"]["tag"]
    return next((r for r in data[(B, h)] if r["tag"] == tag), None)


def edge_window(B):
    """The x window of the third view: both brackets of both h, padded."""
    rs = [r["ratio"] for h in HS for r in (ends_out(B, h), ends_out(B, h, "_et")) if r is not None]
    if not rs:
        return (0.985, 1.005)
    lo, hi = min(rs), max(rs)
    pad = 0.35 * (hi - lo or 1e-3)
    return (lo - pad, min(hi + pad, 1.0005))


def figure(title, sub, ylab, yaxis, yfmt, ypos, zero=False, call=(30, 62)):
    """Two panel rows (full, zoom) with one column per B; ypos(B, h, row) -> y value or None."""
    svg = dg.Svg(1000)
    PW, PH, XL = 380, 205, [86, 556]
    y = 28
    y = dg.caption(svg, 16, y, title, sub)
    dg.legend(svg, 984, y - 12, [("h = 0.01 (circle)", dg.SERIES[0]), ("h = 0.005 (square)", dg.SERIES[1])])
    for vname, xaxis0, xlab in VIEWS:
        for k, B in enumerate(BS[:2]):
            if not any(data[(B, h)] for h in HS):
                continue
            xaxis = xaxis0 if xaxis0 is not None else edge_window(B)
            xmap, ymap = dg.axes(svg, XL[k], y, PW, PH, xaxis, yaxis, f"{xlab} at B = {B:g}" + (" (A = 0 at the left edge)" if vname == "full" else ""), ylab,
                                 xfmt=lambda v: f"{v:g}", yfmt=yfmt)
            svg.line(xmap(1.0), y, xmap(1.0), y + PH, dg.INK, 1)
            svg.text(xmap(1.0) + 4, y + 11, "p*_h", size=10, fill=dg.INK)
            if vname == "full":
                svg.text(xmap(X0F), y + PH + 27, "0", size=11, anchor="middle", tabular=True)
            if zero:
                svg.line(XL[k], ymap(0.0), XL[k] + PW, ymap(0.0), dg.INK_SOFT, 1)
            series = {}
            for i, h in enumerate(HS):
                for r in data[(B, h)]:
                    v = ypos(B, h, r)
                    if v is not None and xaxis[0] <= xr(r) <= xaxis[1]:
                        series.setdefault(i, {})[r["tag"]] = (xmap(xr(r)), ymap(v))
            dod = dg.dodge_markers(series, step=7.0, tol=4.0) if series else {}
            for i, h in enumerate(HS):
                for r in data[(B, h)]:
                    if r["tag"] in dod.get(i, {}):
                        px, py = dod[i][r["tag"]]
                        dg.marker(svg, dg.SHAPES[i], px, py, dg.SERIES[i], f"B {B:g} h {h:g} {r['tag']}: A = {r['A']:.10g} (A/p*_h {r['ratio']:.6f}), {r['label']}, end {r['end']}")
            for sfx, lab, (cdx, cdy) in (("_et", "ET edge", call), ("", "RC | LTd", (call[0], -call[1] if vname == "edge" else call[1]))):
                e = ends_out(B, 0.005, sfx)
                if vname in ("zoom", "edge") and e is not None and ypos(B, 0.005, e) is not None and (vname == "edge" or sfx == "_et"):
                    py = ymap(ypos(B, 0.005, e))
                    below = py < y + PH - 1.2 * abs(cdy)                 # label goes below the ring unless the ring is near the bottom of the panel
                    dg.callout(svg, xmap(e["ratio"]), py, lab, dx=-cdx if sfx == "" and vname == "edge" else cdx, dy=abs(cdy) if below else -abs(cdy))
        y += PH + 66
    return svg, y - 14


warn_top = []
for (B, h), rows in data.items():
    n_top = sum(1 for r in rows if r["end"] == "top")
    if n_top:
        warn_top.append(f"B {B:g} h {h:g}: {n_top} of {len(rows)} read to the top of the grid (r_+ = 0 leaves it)")
tops = [(sum(1 for r in rows if r["end"] == "top"), len(rows)) for rows in data.values() if rows]
warn = [f"r_+ = 0 leaves the X = 30 grid at x+ ~ 10: {min(t for t, _ in tops)}-{max(t for t, _ in tops)} of {min(n for _, n in tops)}-{max(n for _, n in tops)} reads per (B, h) end at the top of the grid (end column of the table)"] if warn_top else []
src = [f"settled_mass_prompt_fate.py {rev()} on settled_mass_prompt_late.py (dn.evolve, nf = 4, rcut = 0.05)", f"RAW I382-mac, p*_h from #266 (#287, #286), X = 30"]


def yfate(B, h, r):
    return YSTEP * (len(ROWS) - 1 - ROWS.index(r["label"])) if r["label"] in ROWS else None


def yfmt_fate(v):
    q = v / YSTEP
    return ROWS[len(ROWS) - 1 - int(round(q))] if abs(q - round(q)) < 1e-9 and 0 <= round(q) < len(ROWS) else ""


svg1, bb = figure("Family G: lasting fate against the ghost amplitude A",
                  "#381's reader on x+ = x- = 30; LT: one stretch to the last crossing; LTd: trapped to the singularity; RC: two or more stretches; ET: untrapped; rings: ends of the h = 0.005 brackets",
                  "lasting fate (class)", (-1.0, YSTEP * (len(ROWS) - 1) + 1.0), yfmt_fate, yfate)
h1 = dg.footnote(svg1, src, dg.host_specs(), warn, bb, repo_url="https://github.com/nmoinvaz/negative-mass")
os.makedirs(outdir, exist_ok=True)
open(os.path.join(outdir, "fate_vs_A.svg"), "w").write(svg1.finish(h1))

allm = [rm_min(B, h, r) for (B, h), rows in data.items() for r in rows]
allm = [v for v in allm if v is not None]
lo, hi = (min(allm), max(allm)) if allm else (-1.0, 1.0)
pad = 0.08 * (hi - lo or 1.0)
svg2, bb = figure("r_- on the r_+ = 0 curve against the ghost amplitude A: its minimum after x+ = 2",
                  "negative: trapped (r_- < 0, the cut is -1e-3); same runs as the fate graph; rings: ends of the h = 0.005 brackets (RC | LTd declared, ET edge post hoc)", "min r_- on r_+ = 0, x+ > 2",
                  (lo - pad, hi + pad), lambda v: f"{v:+.2f}", lambda B, h, r: rm_min(B, h, r), zero=True, call=(30, 40))
h2 = dg.footnote(svg2, src, dg.host_specs(), warn, bb, repo_url="https://github.com/nmoinvaz/negative-mass")
open(os.path.join(outdir, "rm_min_vs_A.svg"), "w").write(svg2.finish(h2))
print("wrote", os.path.join(outdir, "fate_vs_A.svg"), os.path.join(outdir, "rm_min_vs_A.svg"))
