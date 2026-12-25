#!/usr/bin/env python3
"""Per-bracket offsets of p*_h from the binary128 p*_F: the float64 run (m), the data's rounding (d), the evolution's (e) and d + e.

  python scripts/graph_floor.py > floor_split_offsets.txt      # from I330-rpi5/; writes floor_split_offsets.svg there
"""
import json, os, sys
from decimal import Decimal, getcontext

from data_graphs import INK, INK_SOFT, SERIES, SHAPES, Svg, axes, caption, footnote, legend, marker

getcontext().prec = 45
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R227 = os.path.join(HERE, "..", "I227-rpi5", "runs")
K = {4: 16, 5: 8, 6: 8}
H = {4: "0.02", 5: "0.02/2^1.5", 6: "0.005"}
F_TAG = {4: "F", 5: "D5F", 6: "D6F"}
DD_TAG = {4: "f64", 5: "f64_D5", 6: "f64_D6"}
SERIES_OF = [("m: float64 run", SERIES[0], SHAPES[0]), ("d: data's rounding", SERIES[1], SHAPES[1]),
             ("e: evolution's rounding", SERIES[2], SHAPES[2]), ("d + e", SERIES[-1], SHAPES[4])]


def load(path):
    with open(path) as f:
        return json.load(f)


def mid(rec):
    return (Decimal(str(rec["lo"])) + Decimal(str(rec["hi"]))) / 2


def stored_mid(rec):
    """The float64 record holds JSON numbers: take their exact binary values."""
    return (Decimal(float(rec["lo"])) + Decimal(float(rec["hi"]))) / 2


def offsets(D):
    ref = mid(load(os.path.join(R227, F_TAG[D], "bisect.json")))
    rows = []
    for k in range(K[D]):
        paths = [os.path.join(HERE, "runs", f"{m}_D{D}", f"bisect_k{k}.json") for m in ("dq", "qd")]
        if not all(os.path.exists(p) for p in paths):
            return None
        m = stored_mid(load(os.path.join(R227, DD_TAG[D], f"f64_bisect_k{k}.json"))) - ref
        d, e = (Decimal(load(p)["pstar"]) - ref for p in paths)
        rows.append((m, d, e, d + e))
    return rows


def main():
    panels = [(D, rows) for D in (4, 5, 6) if (rows := offsets(D)) is not None]
    if not panels:
        sys.exit("no D has both its dq and qd runs")
    width, left, top, pw, ph, gap = 760, 90, 64, 640, 190, 88
    svg = Svg(width)
    svg.text(16, 22, "Where the float64 offset of the Ellis threshold comes from", size=14, fill=INK, weight="bold")
    legend(svg, width - 16, 44, [(n, c) for n, c, _ in SERIES_OF])
    y = top
    for D, rows in panels:
        big = max(abs(v) for r in rows for v in r)
        exp = big.adjusted()
        scale = Decimal(1).scaleb(exp)
        vals = [[float(v / scale) for v in r] for r in rows]
        lo, hi = min(min(r) for r in vals), max(max(r) for r in vals)
        lo, hi = min(lo, 0.0), max(hi, 0.0)
        pad = 0.1 * (hi - lo)
        caption(svg, left, y + 4, f"D = {D}, h = {H[D]}, {K[D]} brackets", "offset of each bracket's p* from the binary128 p*; marker shape repeats the color")
        xmap, ymap = axes(svg, left, y + 30, pw, ph, (-0.6, K[D] - 0.4), (lo - pad, hi + pad), "bracket k",
                          f"p* − p*_F (×1e{exp})", xfmt=lambda v: f"{v:.0f}" if v == int(v) else "", yfmt=lambda v: f"{v:g}")
        svg.line(left, ymap(0.0), left + pw, ymap(0.0), INK_SOFT)
        print(f"\nD = {D}: offsets p* - p*_F")
        print("   k            m            d            e        d + e")
        for k, r in enumerate(rows):
            print(f"  {k:2d}  " + "  ".join(f"{float(v):+.4e}" for v in r))
            for j, (name, color, shape) in enumerate(SERIES_OF):
                marker(svg, shape, xmap(k) + (j - 1.5) * 7.0, ymap(vals[k][j]), color, f"k = {k}, {name}: {float(r[j]):+.4e}")
        y += ph + gap + 30
    height = footnote(svg, ["m: raw I227-rpi5 runs/f64*", "p*_F: raw I227-rpi5 runs/F, D5F, D6F", "d, e: floor_split.py, raw I330-rpi5 runs/dq_D*, qd_D*",
                            "NumPy 2.5.4, Numba 0.68.1"], "rpi5-ubuntu (aarch64), 4 cores", [], y - 20, "https://github.com/nmoinvaz/negative-mass")
    with open(os.path.join(HERE, "floor_split_offsets.svg"), "w") as f:
        f.write(svg.finish(height))


if __name__ == "__main__":
    main()
