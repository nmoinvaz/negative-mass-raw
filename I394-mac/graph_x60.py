#!/usr/bin/env python3
"""Figures of #394: family G (D = 4) on X = 30 and X = 60, h = 0.01.
usage: graph_x60.py RAWROOT OUTDIR      RAWROOT = the I394-mac folder; #382's rows are read from RAWROOT/../I382-mac.

labels_x30_x60.svg  columns B = 0.175, 0.2.
  top    the label of every stored A against A / p*_h (A / p*_h > 1.1 not drawn: all ET).
  bottom the label against the distance below the X = 60 ET edge, log10(edge - A), where the RC window lives.
  Colour and row: the label. Shape: X (circle 30, square 60). Lines: the ET edge on X = 30 (grey) and X = 60 (black),
  each the midpoint of its finest bracket (the declared bracket where no fine one exists).
start_vs_dist.svg   the second stretch's start x+ of the RC records against the distance below the edge (top), and its
  residual from the frozen #382 law start = c + s ln(dist) (bottom). X = 30 stored rows use #382's origin (the one the
  law was fit with), the new X = 60 rows use the X = 60 fine edge (K10's origin). The bar of K10 is 3 x #382's fit rms.

Graph primitives: the vendored data_graphs.py (the arriba graph-data skill's), unchanged. Prints the same numbers."""
import json
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data_graphs as dg                  # noqa: E402

raw, outdir = os.path.abspath(sys.argv[1]), sys.argv[2]
I382 = os.path.join(os.path.dirname(raw), "I382-mac")
BS, H = (0.175, 0.2), 0.01
LABELS = ["ET", "RC", "LTd", "LT", "U"]
CODE = os.path.expanduser("~/Source/negative-mass-i394/notes/wormhole_evolution")
LAW = json.load(open(os.path.join(raw, "law_frozen.json")))
REPO = "https://github.com/nmoinvaz/negative-mass"


def rows_of(path, X=None):
    if not os.path.exists(path):
        return []
    out = {}
    for ln in open(path):
        if ln.strip():
            r = json.loads(ln)
            if r.get("label") in LABELS and (X is None or r.get("X") == X):
                out[r["A"]] = r
    return list(out.values())


def mid(path):
    if not os.path.exists(path):
        return None
    j = json.load(open(path))
    return dict(lo=j["lo"], hi=j["hi"], mid=0.5 * (j["lo"] + j["hi"]), w=abs(j["lo"] - j["hi"]))


def second_start(r):
    st = r.get("stretches") or []
    return st[-1][0] if r["label"] == "RC" and len(st) >= 2 else None


def rev():
    try:
        return subprocess.check_output(["git", "-C", CODE, "log", "-1", "--format=%h", "--", "settled_mass_prompt_x60.py"],
                                       text=True).strip() or "uncommitted"
    except (subprocess.SubprocessError, OSError):
        return "unknown"


data = {}
for B in BS:
    s30 = rows_of(os.path.join(I382, "points", f"B{B:g}_h{H:g}.jsonl"))
    f30 = rows_of(os.path.join(raw, "points", f"X30_B{B:g}_h{H:g}.jsonl"), 30.0)
    have = {r["A"] for r in s30}
    r30 = s30 + [r for r in f30 if r["A"] not in have]
    r60 = rows_of(os.path.join(raw, "points", f"X60_B{B:g}_h{H:g}.jsonl"), 60.0)
    ps = (s30 or r60)[0]["ps"]
    ed = dict(d30=mid(os.path.join(I382, "bisect", f"B{B:g}_h{H:g}_dn_et.json")),
              f30=mid(os.path.join(raw, "bisect", f"X30_B{B:g}_h{H:g}_fine.json")),
              d60=mid(os.path.join(raw, "bisect", f"X60_B{B:g}_h{H:g}_decl.json")),
              f60=mid(os.path.join(raw, "bisect", f"X60_B{B:g}_h{H:g}_fine.json")))
    e30 = (ed["f30"] or ed["d30"])["mid"]
    e60 = (ed["f60"] or ed["d60"])["mid"]
    data[B] = dict(s30=s30, r30=r30, r60=r60, ps=ps, ed=ed, e30=e30, e60=e60, stored=have)

# ---- tables -------------------------------------------------------------------------------------------------------
print(f"{'B':<6} {'X':<3} {'n':>4} " + " ".join(f"{l:>4}" for l in LABELS))
for B, d in data.items():
    for X, rr in ((30, d["r30"]), (60, d["r60"])):
        print(f"{B:<6g} {X:<3} {len(rr):>4} " + " ".join(f"{sum(1 for r in rr if r['label'] == l):>4}" for l in LABELS))
print("\nlabels at the same A on X = 30 and X = 60 (stored rows, then fine30 rows); differing pairs listed")
print(f"{'B':<6} {'compared':>8} {'differ':>6}   A  (A - X=60 edge)  X=30 -> X=60")
for B, d in data.items():
    by30 = {r["A"]: r for r in d["r30"]}
    cmp_ = [(by30[r["A"]], r) for r in d["r60"] if r["A"] in by30]
    diff = [(a, b) for a, b in cmp_ if a["label"] != b["label"]]
    d["diff"], d["ncmp"] = diff, len(cmp_)
    print(f"{B:<6g} {len(cmp_):>8} {len(diff):>6}")
    for a, b in diff:
        print(f"        {a['A']!r}  {a['A'] - d['e60']:+.3e}  {a['label']} -> {b['label']}  "
              f"(x+ start {second_start(b)}, end60 {b['end']} {b['X_end']:.2f})")
print()
print(f"{'B':<6} {'p*_h':<22} {'edge':<9} {'lo (ET end)':<22} {'hi (not-ET end)':<22} {'midpoint':<22} {'width':<10} A/p*_h - 1")
for B, d in data.items():
    for k, nm in (("d30", "X30 decl"), ("f30", "X30 fine"), ("d60", "X60 decl"), ("f60", "X60 fine")):
        e = d["ed"][k]
        if e:
            print(f"{B:<6g} {d['ps']!r:<22} {nm:<9} {e['lo']!r:<22} {e['hi']!r:<22} {e['mid']!r:<22} {e['w']:<10.2e} "
                  f"{e['mid'] / d['ps'] - 1:+.12f}")
    print(f"{B:<6g} shift X30 -> X60 fine midpoints: {d['e60'] - d['e30']:+.3e} (widths "
          f"{(d['ed']['f30'] or d['ed']['d30'])['w']:.2e}, {(d['ed']['f60'] or d['ed']['d60'])['w']:.2e})")

# new X = 60 RC records below the edge: start against the frozen law
for B, d in data.items():
    lw = LAW[f"{B:g}"]
    d["new"] = []
    for r in d["r60"]:
        s = second_start(r)
        dist = d["e60"] - r["A"]
        if s is not None and r["A"] not in d["stored"] and dist > 0 and r.get("kind") in ("bise", "ladder"):
            d["new"].append((dist, s, s - (lw["c"] + lw["s"] * math.log(dist)), r))
    d["new"].sort(key=lambda t: -t[0])
print("\nnew X = 60 RC records vs the frozen law, by decade of dist below the X = 60 fine edge (bar = 3 x #382 rms)")
print(f"{'B':<6} {'bar':>7} {'decade':>8} {'n':>3} {'mean res':>9} {'min res':>9} {'max res':>9}   starts")
for B, d in data.items():
    bar = LAW[f"{B:g}"]["bar"]
    for dec in range(-12, -17, -1):
        sel = [t for t in d["new"] if 10 ** dec <= t[0] < 10 ** (dec + 1)]
        if sel:
            rs = [t[2] for t in sel]
            print(f"{B:<6g} {bar:>7.4f} {'1e%d' % dec:>8} {len(sel):>3} {sum(rs) / len(rs):>+9.3f} {min(rs):>+9.3f} {max(rs):>+9.3f}   "
                  f"{min(t[1] for t in sel):.2f}..{max(t[1] for t in sel):.2f}")
    sel = [t for t in d["new"] if t[0] < 1e-16]
    if sel:
        rs = [t[2] for t in sel]
        print(f"{B:<6g} {bar:>7.4f} {'<1e-16':>8} {len(sel):>3} {sum(rs) / len(rs):>+9.3f} {min(rs):>+9.3f} {max(rs):>+9.3f}   "
              f"{min(t[1] for t in sel):.2f}..{max(t[1] for t in sel):.2f}")

print("\npost hoc, descriptive (no gate): least-squares start = c + s ln(dist) over the new X = 60 RC records with 1e-14 <= dist <= 1e-11")
print(f"{'B':<6} {'n':>3} {'s':>9} {'c':>9} {'rms':>7}   frozen s, c (from #382's stored rows, dist 1.5e-10 and up)")
for B, d in data.items():
    sel = [(math.log(t[0]), t[1]) for t in d["new"] if 1e-14 <= t[0] <= 1e-11]
    n = len(sel)
    mx, my = sum(a for a, _ in sel) / n, sum(b for _, b in sel) / n
    s_ = sum((a - mx) * (b - my) for a, b in sel) / sum((a - mx) ** 2 for a, _ in sel)
    c_ = my - s_ * mx
    rms = math.sqrt(sum((b - c_ - s_ * a) ** 2 for a, b in sel) / n)
    lw = LAW[f"{B:g}"]
    print(f"{B:<6g} {n:>3} {s_:>+9.4f} {c_:>+9.4f} {rms:>7.4f}   {lw['s']:+.4f}, {lw['c']:+.4f}")
print("\nrecords on X = 60 (all kinds): count, evolve + read seconds, peak resident MB (the `secs` and `maxrss_MB` fields)")
for B, d in data.items():
    rr = d["r60"]
    print(f"{B:<6g} n {len(rr):>4}  secs total {sum(r.get('secs') or 0 for r in rr):>8.0f}  max secs {max(r.get('secs') or 0 for r in rr):>5.1f}  "
          f"max RSS {max(r.get('maxrss_MB') or 0 for r in rr):>7.0f} MB")

# ---- figure 1 -----------------------------------------------------------------------------------------------------
PW, PH, XL, STRIDE = 360, 200, 90, 500
YROW = {l: len(LABELS) - i for i, l in enumerate(LABELS)}          # ET on top
YNAME = {v: k for k, v in YROW.items()}
ylab = lambda v: YNAME.get(round(v), "") if abs(v - round(v)) < 1e-9 else ""
COLOR = {l: dg.SERIES[i] for i, l in enumerate(LABELS)}
SHAPE = {30: "circle", 60: "square"}


def label_panel(svg, x0, y0, B, bottom):
    d = data[B]
    ps = d["ps"]
    if bottom:
        xr = (-17.5, -4.5)
        xmap, ymap = dg.axes(svg, x0, y0, PW, PH, xr, (0.5, len(LABELS) + 0.5),
                             f"log10 (X = 60 edge - A) (B = {B:g}; below the edge)", "label", xfmt=lambda v: f"1e{v:g}", yfmt=ylab)
        pos = lambda A: math.log10(d["e60"] - A) if d["e60"] - A > 0 else None
    else:
        xr = (-0.02, 1.1)
        xmap, ymap = dg.axes(svg, x0, y0, PW, PH, xr, (0.5, len(LABELS) + 0.5),
                             f"A / p*_h (B = {B:g})", "label", xfmt=lambda v: f"{v:g}", yfmt=ylab)
        pos = lambda A: A / ps
    series, meta, undrawn = {0: {}, 1: {}}, {}, {}
    for i, rr in ((0, d["r30"]), (1, d["r60"])):
        for r in rr:
            v = pos(r["A"])
            if v is None or not xr[0] <= v <= xr[1]:
                undrawn[r["label"]] = undrawn.get(r["label"], 0) + 1
                continue
            series[i][r["A"]] = (xmap(v), ymap(YROW[r["label"]]))
            meta[(i, r["A"])] = r
    dod = dg.dodge_markers(series, step=7.0, tol=4.0)
    for i in (0, 1):
        for A, (px, py) in dod[i].items():
            r = meta[(i, A)]
            dg.marker(svg, SHAPE[(30, 60)[i]], px, py, COLOR[r["label"]],
                      f"X = {(30, 60)[i]}, B {B:g}: A {A!r} (A/p*_h {A / ps:.12f}, A - edge60 {A - d['e60']:+.3e}) reads "
                      f"{r['label']}, end {r.get('end')} at {r.get('X_end')}")
    if not bottom:
        for e, col in ((d["e30"], dg.INK_SOFT), (d["e60"], dg.INK)):
            svg.line(xmap(e / ps), y0, xmap(e / ps), y0 + PH, col, 1.5)
        dg.callout(svg, xmap(d["e60"] / ps), ymap(YROW["RC"]), f"edge, A/p*_h = {d['e60'] / ps:.5f}", dx=-70, dy=-34)
    else:
        e = d["e30"]
        if d["e60"] - e > 0:
            svg.line(xmap(math.log10(d["e60"] - e)), y0, xmap(math.log10(d["e60"] - e)), y0 + PH, dg.INK_SOFT, 1.5)
            svg.text(xmap(math.log10(d["e60"] - e)) + 4, y0 + 12, "X = 30 edge", size=10, fill=dg.INK_SOFT)
        elif d["e60"] - e < 0:
            svg.text(x0 + 6, y0 + 12, f"X = 30 edge is above the X = 60 edge by {e - d['e60']:.2e}", size=10, fill=dg.INK_SOFT)
        else:
            svg.text(x0 + 6, y0 + 12, "X = 30 edge = X = 60 edge", size=10, fill=dg.INK_SOFT)
    return undrawn


svg = dg.Svg(1000)
y = 12 + dg.caption(svg, 16, 28, "Family G (D = 4): the label of every A on X = 30 and X = 60, h = 0.01",
                    "colour and row: label; circle: X = 30, square: X = 60; line: the ET edge on X = 30 (grey) and on X = 60 (black)")
dg.legend(svg, 984, 28, [(f"{l}", COLOR[l]) for l in LABELS])
undrawn_top = {}
for c, B in enumerate(BS):
    x0 = XL + c * STRIDE
    undrawn_top[B] = label_panel(svg, x0, y, B, False)
    label_panel(svg, x0, y + PH + 80, B, True)
body = y + 2 * PH + 80 + 50
warn = []
for B in BS:
    d = data[B]
    warn.append(f"B {B:g}: {len(d['diff'])} of {d['ncmp']} A read on both X change label; fine edges differ by {d['e60'] - d['e30']:+.1e}")
warn.append("ET and RC labels interleave within 1e-14 of the edge: the edge is a roundoff-scale set")
warn.append("top row: " + ", ".join(f"B {B:g} {sum(u.values())} ({', '.join(f'{k} {v}' for k, v in sorted(u.items()))})"
                                    for B, u in undrawn_top.items()) + " rows (both X) with A / p*_h > 1.1 not drawn")
src = [f"settled_mass_prompt_x60.py {rev()} on settled_mass_prompt_fate.py (dn.evolve, rcut 0.05)",
       "RAW I394-mac, I382-mac (X = 30 rows); p*_h from #266; edge = midpoint of a bracket"]
h = dg.footnote(svg, src, dg.host_specs(), warn, body, repo_url=REPO)
os.makedirs(outdir, exist_ok=True)
out1 = os.path.join(outdir, "labels_x30_x60.svg")
open(out1, "w").write(svg.finish(h))
print("\nwrote", out1, "; points outside the drawn range in the top row:", undrawn_top)

# ---- figure 2 -----------------------------------------------------------------------------------------------------
svg = dg.Svg(1000)
y = 12 + dg.caption(svg, 16, 28, "Second-stretch start x+ of the RC records against the frozen #382 log law",
                    "law: start = c + s ln(dist); circle: X = 30 stored rows with dist >= 1e-10 (#382's origin), square: new X = 60 "
                    "rows (X = 60 fine edge); bar = 3 x #382's rms")
dg.legend(svg, 984, 28, [("X = 30 stored", dg.SERIES[0]), ("X = 60 new", dg.SERIES[1]), ("law", dg.INK)])
for c, B in enumerate(BS):
    d, lw = data[B], LAW[f"{B:g}"]
    x0 = XL + c * STRIDE
    xr = (-17.5, -4.5)
    pts30 = []
    for r in d["s30"]:
        s = second_start(r)
        dist = lw["ae"] - r["A"]
        if s is not None and dist >= 1e-10 and xr[0] <= math.log10(dist) <= xr[1]:    # the law's fit data lie at >= 1.5e-10
            pts30.append((math.log10(dist), s, s - (lw["c"] + lw["s"] * math.log(dist)), r))
    pts60 = [(math.log10(t[0]), t[1], t[2], t[3]) for t in d["new"] if xr[0] <= math.log10(t[0]) <= xr[1]]
    for top in (True, False):
        y0 = y if top else y + PH + 80
        if top:
            xmap, ymap = dg.axes(svg, x0, y0, PW, PH, xr, (0, 45), f"log10 (distance below the edge) (B = {B:g})",
                                 "second-stretch start x+", xfmt=lambda v: f"1e{v:g}")
            svg.line(x0, ymap(30), x0 + PW, ymap(30), dg.INK_SOFT, 1)
            svg.text(x0 + PW - 4, ymap(30) - 4, "X = 30 grid end", size=10, fill=dg.INK_SOFT, anchor="end")
            la, lb = xr
            svg.line(xmap(la), ymap(lw["c"] + lw["s"] * math.log(10 ** la)), xmap(lb),
                     ymap(lw["c"] + lw["s"] * math.log(10 ** lb)), dg.INK, 1.5)
            col, lo_, hi_ = (lambda t: t[1]), 0, 45
        else:
            lim = 5.0
            xmap, ymap = dg.axes(svg, x0, y0, PW, PH, xr, (-lim, lim), f"log10 (distance below the edge) (B = {B:g})",
                                 "residual from the law", xfmt=lambda v: f"1e{v:g}", yfmt=lambda v: f"{v:+g}")
            for sgn in (1, -1):
                svg.line(x0, ymap(sgn * lw["bar"]), x0 + PW, ymap(sgn * lw["bar"]), dg.INK, 1)
            svg.line(x0, ymap(0), x0 + PW, ymap(0), dg.INK_SOFT, 1)
            svg.text(x0 + 4, ymap(lw["bar"]) - 4, f"bar +/-{lw['bar']:.3f}", size=10, fill=dg.INK)
            col, lo_, hi_ = (lambda t: t[2]), -lim, lim
        series = {0: {}, 1: {}}
        for i, pp in ((0, pts30), (1, pts60)):
            for k, t in enumerate(pp):
                if lo_ <= col(t) <= hi_:
                    series[i][k] = (xmap(t[0]), ymap(col(t)))
        for i, pp in ((0, pts30), (1, pts60)):
            for k, (px, py) in series[i].items():
                t = pp[k]
                dg.marker(svg, SHAPE[(30, 60)[i]], px, py, dg.SERIES[i],
                          f"X = {(30, 60)[i]}, B {B:g}: A {t[3]['A']!r}, dist 10^{t[0]:.3f}, start {t[1]}, residual {t[2]:+.4f}")
        if not top:
            n_out = sum(1 for t in pts30 + pts60 if abs(t[2]) > lim)
            if n_out:
                svg.text(x0 + PW - 4, y0 + PH - 6, f"{n_out} outside +/-{lim:g}", size=10, anchor="end")
body = y + 2 * PH + 80 + 50
warn = [f"B {B:g}: of {len(data[B]['new'])} new X = 60 RC records, "
        f"{sum(1 for t in data[B]['new'] if abs(t[2]) <= LAW[f'{B:g}']['bar'])} lie within the bar" for B in BS]
h = dg.footnote(svg, src, dg.host_specs(), warn, body, repo_url=REPO)
out2 = os.path.join(outdir, "start_vs_dist.svg")
open(out2, "w").write(svg.finish(h))
print("wrote", out2)
