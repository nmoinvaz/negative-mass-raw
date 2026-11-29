#!/usr/bin/env python3
"""Graph of the I486-mac data (issue #486): `python3 ghost_dd_pairs_graph.py` writes wide_strip_zeros.svg beside this file, from the files beside it.

    wide_strip_zeros.svg   the zeros of the wide upper strip U0 (Im lambda from omega/2 to 3 omega/2) at D = 5, 6, 10: the zeros on the line Im = omega
                           (counts/pairs.jsonl, plain M 32 runs), the located image pairs (counts/refine.jsonl, the M 64 polish; the M 32 value if no M 64 record),
                           the candidate horizon poles on the line (logs/dev_poles_D*_M64.log), and the unpaired zero of the D = 5, l = 1 box at M 32, kt 36.
Prints the numbers as a table.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from data_graphs import INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, caption, footnote, host_specs, legend, marker  # noqa: E402

TARGETS = [(5, 1, 0.08), (6, 1, 0.30), (6, 2, 0.30), (10, 2, 0.2593)]


def jl(name):
    p = os.path.join(HERE, "counts", name)
    return [json.loads(x) for x in open(p)] if os.path.exists(p) else []


def line_poles(D):
    t = open(os.path.join(HERE, "logs", f"dev_poles_D{D}_M64.log")).read()
    m = re.search(r"on the line Im = omega: (\[.*\])", t)
    return [p[0] for p in eval(m.group(1))] if m else []


def main():
    pairs, refs = jl("pairs.jsonl"), jl("refine.jsonl")
    W, PW, PH = 1010, 330, 215
    svg = Svg(W)
    y0 = caption(svg, 16, 24, "Zeros of the wide upper strip of the l = 1, 2 ghost test field, D = 5, 6, 10",
                 "lambda plane, Im lambda from omega/2 to 3 omega/2; the odd sector's period 2 i omega maps a zero off the line Im = omega to its image conj(z) + 2 i omega")
    pos = [(100, 112), (580, 112), (100, 112 + PH + 90), (580, 112 + PH + 90)]
    print(f"{'D':>3} {'l':>2} {'kind':>10} {'Re':>16} {'Im / omega':>14}  source")
    for (D, l, aL), (X, Y) in zip(TARGETS, pos):
        plain = [r for r in pairs if r["tag"] == f"loc_D{D}_M32_l{l}" and r["mutate"] is None and not r["plants"]]
        plain = plain[-1] if plain else None
        ref = [r for r in refs if r["tag"] == f"ref_D{D}_M64_l{l}" and r["mutate"] is None]
        ref = ref[-1] if ref else None
        om = (ref or plain or {"omega": 1.0})["omega"]
        xmap, ymap = axes(svg, X, Y, PW, PH, (-2.6, aL + 0.05), (0.5, 1.5), "Re lambda", "Im lambda / omega", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
        svg.text(X, Y - 8, f"D = {D}, l = {l}", size=12, fill=INK, weight="bold")
        better_hint(svg, X, Y, PW, PH, "axis", label="faster decay*", reverse=True)
        svg.add(f'<line x1="{X}" y1="{ymap(1.0):.1f}" x2="{X + PW}" y2="{ymap(1.0):.1f}" stroke="{INK_SOFT}" stroke-dasharray="5 4"/>')
        for re_ in line_poles(D):
            if -2.6 <= re_ <= aL + 0.05:
                marker(svg, "cross", xmap(re_), ymap(1.0), SERIES[-1], f"candidate horizon pole {re_:+.4f} + i omega")
                print(f"{D:>3} {l:>2} {'pole':>10} {re_:>16.6f} {1.0:>14.6f}  dev_poles_D{D}_M64")
        if plain is None:
            continue
        for z in plain["summary"]["line"]:
            marker(svg, "square", xmap(z[0]), ymap(z[1] / plain["omega"]), SERIES[0], f"zero on the line (M 32): {z[0]:+.10f} + i omega")
            print(f"{D:>3} {l:>2} {'line':>10} {z[0]:>16.10f} {z[1] / plain['omega']:>14.8f}  loc_D{D}_M32_l{l} (M 32)")
        allz = [tuple(z) for z in plain["summary"]["lower"] + plain["summary"]["upper"]]
        matched = [z for z in allz if any(abs(z[0] - w[0]) < 1e-6 and abs(z[1] - (2 * plain["omega"] - w[1])) < 1e-6 for w in allz)]
        pz = [tuple(z) for z in ref["zeros"]] if ref else matched
        om_pair = ref["omega"] if ref else plain["omega"]
        for z in pz:
            marker(svg, "diamond", xmap(z[0]), ymap(z[1] / om_pair), SERIES[1], f"image pair member ({'M 64' if ref else 'M 32'}): {z[0]:+.12f} {z[1]:+.12f} i")
            print(f"{D:>3} {l:>2} {'pair':>10} {z[0]:>16.12f} {z[1] / om_pair:>14.10f}  {'refine M 64' if ref else 'loc M 32'}")
        # unpaired zeros of the M 32 record (kt 36)
        sm = plain["summary"]
        lo = [tuple(z) for z in sm["lower"]]
        hi = [tuple(z) for z in sm["upper"]]
        for z in hi + lo:
            img = (z[0], 2 * plain["omega"] - z[1])
            if all(abs(img[0] - w[0]) > 1e-6 or abs(img[1] - w[1]) > 1e-6 for w in hi + lo):
                marker(svg, "triangle", xmap(z[0]), ymap(z[1] / plain["omega"]), SERIES[3], f"unpaired zero at M 32, kt 36: {z[0]:+.9f} {z[1]:+.9f} i")
                callout(svg, xmap(z[0]), ymap(z[1] / plain["omega"]), "unpaired (M 32, kt 36)", dx=40, dy=-48)
                print(f"{D:>3} {l:>2} {'unpaired':>10} {z[0]:>16.12f} {z[1] / plain['omega']:>14.10f}  loc_D{D}_M32_l{l} (M 32, kt 36)")
    legend(svg, W - 20, 78, [("square: zero on the line Im = omega", SERIES[0]), ("diamond: image pair (M 64 polish)", SERIES[1]), ("triangle: unpaired, M 32 at kt 36 only", SERIES[3]),
                             ("cross: candidate horizon pole", SERIES[-1])])
    h = footnote(svg, ["ghost_dd_pairs.py --locate (Delves-Lyness, M 32) and --refine (M 64), crate ghost_dd at 794247c8-pinned CLD states", "counts/pairs.jsonl, counts/refine.jsonl"], host_specs(),
                 ["* left = faster decay, not better or worse", "zeros known to the layout and Taylor-order spread, not a bound", "the unpaired zero is absent at kt 60 and at M 64"], 112 + 2 * PH + 90 + 50,
                 "https://github.com/nmoinvaz/negative-mass-raw/tree/main/I486-mac")
    open(os.path.join(HERE, "wide_strip_zeros.svg"), "w").write(svg.finish(h))


if __name__ == "__main__":
    main()
