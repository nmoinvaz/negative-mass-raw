#!/usr/bin/env python3
"""Figure of #395: where the ET edge of family G leaves p*_h. e = edge / p*_h - 1 against the normal amplitude B, h = 0.01 and 0.005.
usage: graph_edge_scan.py RAWROOT OUTDIR
RAWROOT holds edge/B<B>_h<h>.json of settled_mass_prompt_edge.py (this issue's records); #382's two B (0.175, 0.2) are read from RAWROOT/../I382-mac/bisect/. Top panel: e in percent, linear; bottom
panel: |e| on a log axis with D(B) = |e(h = 0.01) - e(h = 0.005)|, the h-difference the detachment rule compares with. The shaded columns are #286's brackets of the stall end (settled_mass_b_end.md,
the stall at the lower B of each pair): (0.160, 0.161) at h = 0.01 and (0.156, 0.157) at h = 0.005. #382's four points carry a ring. A value below the floor 1e-10 of the log panel (here D at B = 0.155) is drawn at the floor.
The graph primitives are the vendored data_graphs.py (the arriba graph-data skill's), unchanged. Prints the same numbers as a table."""
import json
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data_graphs as dg                  # noqa: E402

raw, outdir = sys.argv[1], sys.argv[2]
HS = (0.01, 0.005)
BS = (0.155, 0.16, 0.165, 0.17)
BS382 = (0.175, 0.2)
STALL_END = {0.01: (0.160, 0.161), 0.005: (0.156, 0.157)}     # #286, settled_mass_b_end.md: the last stall B and the first prompt B at each h
CODE = os.path.expanduser("~/Source/negative-mass-i395/notes/wormhole_evolution")
I382 = os.path.join(os.path.dirname(os.path.abspath(raw)), "I382-mac")
FLOOR = 1e-10


def load_all():
    """{(B, h): dict(e, w, ps)} from this folder's edge files (status ok), and {(B, h, "382"): ...} from #382's bracket files."""
    out = {}
    ed = os.path.join(raw, "edge")
    for f in sorted(os.listdir(ed)) if os.path.isdir(ed) else []:
        if f.startswith("B") and f.endswith(".json"):
            j = json.load(open(os.path.join(ed, f)))
            if j.get("status") == "ok" and j.get("mutation") is None and j["h"] in HS:
                out[(j["B"], j["h"])] = dict(e=j["e"], w=j["w_rel"], ps=j["ps"])
    for B in BS382:
        for h in HS:
            p = os.path.join(I382, "bisect", f"B{B:g}_h{h:g}_dn_et.json")
            if os.path.exists(p):
                j = json.load(open(p))
                out[(B, h, "382")] = dict(e=0.5 * (j["lo"] + j["hi"]) / j["ps"] - 1.0, w=abs(j["hi"] - j["lo"]) / j["ps"], ps=j["ps"])
    return out


data = load_all()
if not data:
    raise SystemExit("no edge records found")
Bs = sorted({k[0] for k in data})
print(f"{'B':<7} {'src':<4} " + " ".join(f"e(h={h:g})".rjust(14) + f"w(h={h:g})".rjust(12) for h in HS) + "           D(B)")
rows = {}
for B in Bs:
    for src in ("395", "382"):
        cells = [data.get((B, h) if src == "395" else (B, h, "382")) for h in HS]
        if not any(cells):
            continue
        rows[(B, src)] = cells
        D = abs(cells[0]["e"] - cells[1]["e"]) if all(cells) else None
        print(f"{B:<7g} {src:<4} " + " ".join(("n/a".rjust(14) + "".rjust(12)) if c is None else f"{c['e']:+14.6e}{c['w']:12.2e}" for c in cells) + (f" {D:14.3e}" if D is not None else "            n/a"))


def rev():
    try:
        return subprocess.check_output(["git", "-C", CODE, "log", "-1", "--format=%h", "--", "settled_mass_prompt_edge.py"], text=True).strip() or "uncommitted"
    except (subprocess.SubprocessError, OSError):
        return "unknown"


svg = dg.Svg(1000)
PW, PH, PH2, XL = 800, 215, 270, 110
y = 18 + dg.caption(svg, 16, 28, "Family G (D = 4): the ET edge against p*_h, e = edge / p*_h - 1, against the normal amplitude B",
               "edge: highest A below p*_h + 1e-8 where the label leaves ET, bisected to 1e-10 (X = 30); #286's stall end shaded; rings: #382's B = 0.175 and 0.2")
dg.legend(svg, 984, y - 12, [("h = 0.01 (circle)", dg.SERIES[0]), ("h = 0.005 (square)", dg.SERIES[1]), ("D(B), the h-difference (diamond)", dg.SERIES[2])])
xaxis = (0.150, 0.205)


def pts(h_idx, f):
    """(B, value) of the series at one h from f(cell) -> value or None."""
    out = []
    for (B, src), cells in sorted(rows.items()):
        c = cells[h_idx]
        if c is not None:
            v = f(c)
            if v is not None:
                out.append((B, v, src))
    return out


def draw(yaxis, ylab, yfmt, f, ytag, with_D, ytop, PH):
    xmap, ymap = dg.axes(svg, XL, ytop, PW, PH, xaxis, yaxis, "normal amplitude B (ticks at " + ", ".join(f"{B:g}" for B in Bs) + ")", ylab, xfmt=lambda v: f"{v:g}", yfmt=yfmt)
    for h, i in zip(HS, range(2)):                       # #286's stall-end columns
        b0, b1 = STALL_END[h]
        dg.segment(svg, xmap(b0), xmap(b1) + 2, ytop, PH, dg.SERIES[i], f"#286: the stall ends between B = {b0:g} (stall) and {b1:g} (prompt) at h = {h:g}", opacity=0.18)
        svg.text(xmap(b0) - 3 if i == 1 else xmap(b1) + 5, ytop - 5, f"#286 h = {h:g}", size=10, fill=dg.INK, anchor="end" if i == 1 else "start")
    for B in Bs:                                          # a short tick at every B of the data
        svg.line(xmap(B), ytop + PH, xmap(B), ytop + PH + 4, dg.INK_SOFT)
    series, meta = {}, {}
    for i in range(2):
        for B, v, src in pts(i, f):
            px, py = xmap(B), ymap(max(v, yaxis[0]) if len(yaxis) == 2 else v)
            series.setdefault(i, {})[(B, src)] = (px, py)
            meta[(i, B, src)] = v
    if with_D:
        for (B, src), cells in sorted(rows.items()):
            if all(cells):
                D = abs(cells[0]["e"] - cells[1]["e"])
                series.setdefault(2, {})[(B, src)] = (xmap(B), ymap(max(D, FLOOR)))
                meta[(2, B, src)] = D
    dod = dg.dodge_markers(series, step=7.0, tol=4.0) if series else {}
    for i in sorted(series):
        for key in series[i]:
            px, py = dod[i][key]
            B, src = key
            h = HS[i] if i < 2 else None
            dg.marker(svg, dg.SHAPES[i], px, py, dg.SERIES[i], f"B {B:g}" + (f" h {h:g}" if h else " D(B)") + f": {ytag} {meta[(i, B, src)]:.4g}" + (" (#382)" if src == "382" else ""))
            if src == "382" and i == 1:
                dg.callout(svg, px, py, f"#382 B = {B:g}", dx=-34, dy=-28 if (ytag != "e %" or py > ytop + PH - 45) else 28)
    return xmap, ymap


draw((-1.1, 0.1), "e = edge / p*_h - 1 (percent)", lambda v: f"{v:+.1f}", lambda c: 100.0 * c["e"], "e %", False, y, PH)
y2 = y + PH + 76
draw((FLOOR, 0.1, "log"), "|e|, and D(B) (log; below 1e-10 drawn at the floor)", lambda v: f"1e{round(math.log10(v)):d}" if abs(math.log10(v) - round(math.log10(v))) < 1e-9 else "", lambda c: abs(c["e"]) if c["e"] < 0 else FLOOR, "|e|", True, y2, PH2)
bb = y2 + PH2 + 44
warn = ["two h give a spread, not a convergence order; the edge is the midpoint of a bracket of width w (table)"]
src = [f"settled_mass_prompt_edge.py {rev()} on settled_mass_prompt_fate.py (dn.evolve, nf = 4, rcut = 0.05)", "RAW I395-mac and I382-mac, p*_h from #266, X = 30"]
h = dg.footnote(svg, src, dg.host_specs(), warn, bb, repo_url="https://github.com/nmoinvaz/negative-mass")
os.makedirs(outdir, exist_ok=True)
open(os.path.join(outdir, "edge_vs_B.svg"), "w").write(svg.finish(h))
print("wrote", os.path.join(outdir, "edge_vs_B.svg"))
