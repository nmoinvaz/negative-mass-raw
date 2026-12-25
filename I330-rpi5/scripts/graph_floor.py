#!/usr/bin/env python3
"""Per-bracket offsets of p*_h from the binary128 p*_F: the float64 run (m), the data's rounding (d), the evolution's (e) and d + e.
Last panel: the float64 evolution's shift on one-ulp variants of the D = 4 data (diagnostics U and V), mean over k = 0..7 with its standard error.

  python scripts/graph_floor.py > floor_split_offsets.txt      # from I330-rpi5/; writes floor_split_offsets.svg there
"""
import json, math, os, sys
from decimal import Decimal, getcontext

from data_graphs import INK, INK_SOFT, SERIES, SHAPES, Svg, axes, callout, caption, footnote, legend, marker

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


def pstars(folder, count):
    paths = [os.path.join(HERE, "runs", folder, f"bisect_k{k}.json") for k in range(count)]
    return [Decimal(load(p)["pstar"]) for p in paths] if all(os.path.exists(p) for p in paths) else None


def shifts():
    """(label, series, mean, standard error) of the float64 evolution's shift p*_64 - p*_128 per data set, or None."""
    dd = [stored_mid(load(os.path.join(R227, "f64", f"f64_bisect_k{k}.json"))) for k in range(8)]
    sets = [("rounded\nunmoved", 0, pstars("qd_D4", 8), pstars("rq_D4", 1))]
    sets += [(f"rounded\nseed {s}", 0, pstars(f"u64_s{s}", 8), pstars(f"u128_s{s}", 1)) for s in (1, 2, 3, 4)]
    sets += [("float64\nunmoved", 1, dd, pstars("dq_D4", 1))]
    sets += [(f"float64\nseed {s}", 1, pstars(f"v64_s{s}", 8), pstars(f"v128_s{s}", 1)) for s in (1, 2, 3, 4)]
    out = []
    for label, series, v, ref in sets:
        if v is None or ref is None:
            continue
        x = [float(a - ref[0]) for a in v]
        mean = sum(x) / len(x)
        se = math.sqrt(sum((a - mean) ** 2 for a in x) / (len(x) - 1) / len(x))
        out.append((label, series, mean, se))
    return out if any(label.startswith("rounded\nseed") for label, _, _, _ in out) else None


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
        above = sum(r[0] > r[3] for r in rows)
        j = K[D] // 2 - 2
        callout(svg, xmap(j) - 10.5, ymap(vals[j][0]), f"m above d + e in {above} of {K[D]} brackets", dx=20, dy=-34)
        y += ph + gap + 30
    sets = shifts()
    if sets is not None:
        unit = 1e-14
        lo = min(min(m - se for _, _, m, se in sets), 0.0) / unit
        hi = max(max(m + se for _, _, m, se in sets), 0.0) / unit
        pad = 0.15 * (hi - lo)
        caption(svg, left, y + 4, "D = 4: what the float64 evolution adds depends on the data's last bits",
                "per data set: p* (float64 evolution) − p* (binary128), mean over k = 0..7 ± se; rounded binary128 data (green), float64 data (blue)")
        xmap, ymap = axes(svg, left, y + 30, pw, ph, (-0.6, len(sets) - 0.4), (lo - pad, hi + pad), "data set: base data, then one-ulp moves of it",
                          "shift of p* (×1e-14)", xfmt=lambda v: "", yfmt=lambda v: f"{v:g}")
        svg.line(left, ymap(0.0), left + pw, ymap(0.0), INK_SOFT)
        print("\nD = 4: shift of the float64 evolution per data set (mean over k = 0..7, standard error)")
        for i, (label, series, mean, se) in enumerate(sets):
            color, shape = (SERIES[2], SHAPES[2]) if series == 0 else (SERIES[0], SHAPES[0])
            svg.line(xmap(i), ymap((mean - se) / unit), xmap(i), ymap((mean + se) / unit), color)
            marker(svg, shape, xmap(i), ymap(mean / unit), color, f"{label.replace(chr(10), ', ')}: {mean:+.4e} (se {se:.1e})")
            base, move = label.split("\n")
            svg.text(xmap(i), y + 30 + ph + 16, base if move == "unmoved" else move, size=10, fill=INK_SOFT, anchor="middle")
            print(f"  {label.replace(chr(10), ' '):16s} {mean:+.4e}  {se:.2e}")
        y += ph + gap + 60
    height = footnote(svg, ["m: raw I227-rpi5 runs/f64*", "p*_F: raw I227-rpi5 runs/F, D5F, D6F", "d, e, one-ulp sets: floor_split.py (commits in commit.txt), raw I330-rpi5 runs/",
                            "NumPy 2.5.4, Numba 0.68.1"], "rpi5-ubuntu (aarch64), 4 cores", [], y - 20, "https://github.com/nmoinvaz/negative-mass")
    with open(os.path.join(HERE, "floor_split_offsets.svg"), "w") as f:
        f.write(svg.finish(height))


if __name__ == "__main__":
    main()
