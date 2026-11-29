#!/usr/bin/env python3
"""Coefficient ratios and radius estimates of the conical series (#375), as one SVG.

Reads the series dumped by conical_series_radius.py (--dump, series.json: exact rationals) and the radius table of
the same run (its log), and writes conical_series_radius.svg beside this script. Standard library only; the drawing
primitives are the vendored data_graphs.py. The numbers plotted are printed as a table on stdout.

Usage: graph_ratios.py SERIES_JSON RUN_LOG [OUT_SVG]
"""
import json
import math
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data_graphs as dg  # noqa: E402

REPO = "https://github.com/nmoinvaz/negative-mass"
NUM = r"([0-9.e+-]+)"


def parse_log(path):
    """member -> dict(l1=(R, lo, hi, settled) | None, l2=(R, lo, hi), verdict, reta=(R, lo, hi))"""
    out = {}
    for line in open(path):
        m = re.match(r"^    (\S+) \(series in (z = eta\^2|eta)\): (.*)$", line.rstrip())
        if not m:
            continue
        name, body = m.group(1), m.group(3)
        l1 = re.search(rf"L1 R = {NUM} \[{NUM}, {NUM}\] half-range {NUM} \(settled: (True|False)\)", body)
        l2 = re.search(rf"L2 R = {NUM} \[{NUM}, {NUM}\] half-range {NUM} from (\d+) of \d+ n", body)
        v = re.search(r"verdict (\w+)", body)
        ang = re.search(rf"angle of the pole {NUM}", body)
        re_ = re.search(rf"R_eta = {NUM} \[{NUM}, {NUM}\]", body)
        out[name] = {
            "l1": tuple(float(l1.group(i)) for i in (1, 2, 3)) + (l1.group(5) == "True",) if l1 else None,
            "l2": tuple(float(l2.group(i)) for i in (1, 2, 3)),
            "verdict": v.group(1),
            "angle": float(ang.group(1)),
            "reta": tuple(float(re_.group(i)) for i in (1, 2, 3)),
        }
    return out


def ratios(coef):
    return [(k, coef[k] / coef[k - 1]) for k in range(2, len(coef)) if coef[k - 1] != 0]


def panel(svg, x, y, w, h, title, sub, rows, ylim, xlabel, ylabel, yfmt=lambda v: f"{v:g}"):
    base = dg.caption(svg, x, y, title, sub)
    px, py = x + 56, base
    xm, ym = dg.axes(svg, px, py, w - 72, h, (0, 0.1), ylim, xlabel, ylabel, xfmt=lambda v: f"{v:g}", yfmt=yfmt)
    legend = []
    for slot, (label, pts) in enumerate(rows):
        col = dg.SERIES[slot]
        path = " ".join(f"{xm(1 / k):.1f},{ym(min(max(v, ylim[0]), ylim[1])):.1f}" for k, v in pts if k >= 10)
        svg.add(f'<polyline points="{path}" fill="none" stroke="{col}" stroke-width="1.5"/>')
        for k in (20, 40, 60):
            v = dict(pts).get(k)
            if v is not None and ylim[0] <= v <= ylim[1]:
                dg.marker(svg, dg.SHAPES[slot % len(dg.SHAPES)], xm(1 / k), ym(v), col, f"{label}, k = {k}: {v:.4f}")
        legend.append((label, col))
    dg.legend(svg, x + w - 8, base - 14, legend)
    return base + h


def main():
    sj, log = sys.argv[1], sys.argv[2]
    out = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                             "conical_series_radius.svg")
    series = {n: [Fraction(s) for s in d["coef"]] for n, d in json.load(open(sj)).items()}
    rad = parse_log(log)
    svg = dg.Svg(960)
    # signed ratio normalized so that a singularity at x = -R gives 1 as k -> infinity
    def norm(name):
        R = rad[name]["reta"][0]
        return R ** 2 if name == "even" else R

    def rows_for(names):
        res = []
        for n in names:
            R = norm(n)
            pts = [(k, float(-r) * R) for k, r in ratios(series[n])]
            res.append((("even (z)" if n == "even" else f"g = {n}"), pts))
        return res

    top = 24
    b1 = panel(svg, 16, top, 460, 250, "Ratios, singularity on the negative axis",
               "-(c_k / c_(k-1)) R against 1/k; R = the verdict radius; a pole at -R tends to 1",
               rows_for(["4", "2", "1"]), (0.4, 1.6), "1 / k", "-(c_k / c_(k-1)) R")
    panel(svg, 492, top, 452, 250, "Ratios, complex pair (or none settled)",
          "the same quantity, clipped to the frame; a pair makes it change sign",
          rows_for(["1/10", "1/4", "1/2", "3/4", "even"]), (-3, 3), "1 / k", "-(c_k / c_(k-1)) R")

    # radius against g
    gs = [n for n in ["1/10", "1/4", "1/2", "3/4", "1", "2", "4"] if n in rad]
    gv = {n: float(Fraction(n)) for n in gs}
    y0 = b1 + 70
    base = dg.caption(svg, 16, y0, "Radius against F'(0) = g",
                      "bars: L1 spread over 15 fits and L2 spread over n, not enclosures; L1 only where settled")
    px, py = 72, base
    xm, ym = dg.axes(svg, px, py, 440, 250, (0.08, 5, "log"), (0.1, 1.5, "log"), "g = F'(0)", "radius R (eta)",
                     xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
    for slot, which in enumerate(("l2", "l1")):
        col = dg.SERIES[slot]
        for n in gs:
            r = rad[n]["l2"] if which == "l2" else (rad[n]["l1"] if rad[n]["l1"] and rad[n]["l1"][3] else None)
            if r is None:
                continue
            dx = -4 if which == "l2" else 4
            xx = xm(gv[n]) + dx
            svg.line(xx, ym(r[1]), xx, ym(r[2]), col, 2)
            dg.marker(svg, dg.SHAPES[slot], xx, ym(r[0]), col, f"g = {n}, {which.upper()}: R = {r[0]:.5g} [{r[1]:.5g}, {r[2]:.5g}]")
    dg.legend(svg, 512, base - 14, [("L2 Padé", dg.SERIES[0]), ("L1 Domb–Sykes", dg.SERIES[1])])
    ev = rad["even"]["reta"]
    svg.text(540, base + 40, "even solution (F(0) = 1, F'(0) = 0), L2:", size=12, fill=dg.INK)
    svg.text(540, base + 60, f"R = {ev[0]:.4f} [{ev[1]:.4f}, {ev[2]:.4f}]", size=12, fill=dg.INK, tabular=True)
    # pole angles of the nearest stable pole: in eta for the family, in z = eta^2 for the even series (halved)
    def ang(n):
        a = abs(rad[n]["angle"]) / (2 if n == "even" else 1)
        return a

    svg.text(540, base + 90, "angle of the nearest stable Padé pole (rad, in eta):", size=11)
    row = 106
    for i in range(0, len(gs), 4):
        svg.text(540, base + row, "  ".join(f"g={n}: {ang(n):.2f}" for n in gs[i:i + 4]), size=11, tabular=True)
        row += 16
    svg.text(540, base + row, f"even: {ang('even'):.2f}", size=11, tabular=True)
    row += 32
    l1ok = [n for n in gs if rad[n]["l1"] and rad[n]["l1"][3]]
    l2only = [n for n in ["even"] + gs if rad[n]["verdict"] == "L2"]
    svg.text(540, base + row, f"Domb-Sykes settles for g = {', '.join(l1ok)}.", size=11)
    svg.text(540, base + row + 16, f"Padé settles the other {len(l2only)} members.", size=11)
    bottom = base + 250 + 44
    height = dg.footnote(svg, ["conical_series_radius.py (3539309)", "series to eta^60, exact rationals"],
                         dg.host_specs(), [], bottom, REPO)
    open(out, "w").write(svg.finish(height))
    print(f"wrote {out}")
    print("member | verdict | R_eta (verdict level) | L1 R [lo, hi] settled | L2 R [lo, hi]")
    for n in ["even"] + gs:
        r = rad[n]
        l1 = f"{r['l1'][0]:.5g} [{r['l1'][1]:.5g}, {r['l1'][2]:.5g}] {r['l1'][3]}" if r["l1"] else "no estimate"
        l2 = r["l2"]
        print(f"{n} | {r['verdict']} | {r['reta'][0]:.5g} [{r['reta'][1]:.5g}, {r['reta'][2]:.5g}] | {l1} | "
              f"{l2[0]:.5g} [{l2[1]:.5g}, {l2[2]:.5g}]")


if __name__ == "__main__":
    main()
