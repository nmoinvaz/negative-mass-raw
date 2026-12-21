#!/usr/bin/env python3
"""Graph of #112: the phantom family past w = 1 as quasi-bound stars.

Reads #10's stored rows (I10-rpi5/follow.jsonl) and #112's rows (run/pilot.jsonl, run/follow.jsonl) and writes
phantom_quasi.svg beside this script, plus a table on stdout.  Run from this folder:
    python3 phantom_quasi_graph.py
"""
import json
import math
import os
import sys

from data_graphs import (INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, caption, footnote, host_specs,
                         legend, marker)

HERE = os.path.dirname(os.path.abspath(__file__))
RAW10 = os.path.join(HERE, "..", "I10-rpi5", "follow.jsonl")
NEW = [os.path.join(HERE, "run", "pilot.jsonl"), os.path.join(HERE, "run", "follow.jsonl")]
COMMIT = "7302b12"
CTL = "51188c4"
REPO = "https://github.com/nmoinvaz/negative-mass"


def rows_of(path):
    if not os.path.exists(path):
        return []
    return [r for r in (json.loads(l) for l in open(path)) if not r.get("stop")]


def load():
    old = rows_of(RAW10)
    new = [r for p in NEW for r in rows_of(p)]
    return old, new


def polyline(svg, xs, ys, color, width=2.0):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    svg.add(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"/>')


def table(old, new):
    print(f"{'alpha_c':>9} {'Re w':>10} {'N':>10} {'M':>11} {'-ln(-Im w)':>12} {'2I(r_s)':>10} {'R_c':>7}")
    pick = old[::40] + old[-1:] + new[:1] + new[1:2] + new[4::40] + new[-1:]
    for r in pick:
        lw = f"{-r['ln_wI']:12.2f}" if "ln_wI" in r else f"{'0 (exact)':>12}"
        ti = f"{r['two_I']:10.1f}" if "two_I" in r else f"{'':>10}"
        rc = f"{r['R_c']:7.0f}" if "R_c" in r else f"{r.get('R', 0):7.0f}"
        print(f"{r['alpha_c']:9.5f} {r['w']:10.6f} {r['N']:10.3f} {r['M']:11.3f} {lw} {ti} {rc}")
    print(f"{len(old)} stored rows (#10), {len(new)} continued rows (#112)")


def main(out):
    old, new = load()
    if not new:
        sys.exit("no continued rows")
    allr = old + new
    W, X, PW, PH = 960, 86, 780, 200
    svg = Svg(W)
    svg.text(16, 24, "Phantom boson-star family past w = 1: quasi-bound stars", size=15, fill=INK, weight="bold")

    amax = max(r["alpha_c"] for r in allr)
    wmax = max(r["w"] for r in allr)
    a_ax = (1.0, float(math.ceil(amax)))
    xs = [r["alpha_c"] for r in allr]

    # panel A: Re w against alpha_c
    y0 = caption(svg, X, 52, "A  Re w along the family", "w < 1: bound stars, Im w = 0 (#10). w > 1: Re w of the quasi-bound star")
    xm, ym = axes(svg, X, y0, PW, PH, a_ax, (0.0, math.ceil(wmax * 5) / 5), "central lapse alpha_c (code units)",
                  "Re w (code units)", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
    svg.line(X, ym(1.0), X + PW, ym(1.0), INK_SOFT, 1)
    svg.text(X + PW + 6, ym(1.0) + 4, "w = 1", size=11, fill=INK)
    polyline(svg, [xm(r["alpha_c"]) for r in old], [ym(r["w"]) for r in old], SERIES[0])
    polyline(svg, [xm(r["alpha_c"]) for r in new], [ym(r["w"]) for r in new], SERIES[1])
    fold = min(old, key=lambda r: r["w"])
    callout(svg, xm(fold["alpha_c"]), ym(fold["w"]), f"fold, w = {fold['w']:.4f}", dx=60, dy=-30)
    legend(svg, X + PW, y0 - 8, [("stored rows of #10 (Im w = 0)", SERIES[0]), ("continued rows (#112)", SERIES[1])])
    bottom = y0 + PH + 42

    # panel B: N and |M|
    y1 = caption(svg, X, bottom + 20, "B  N and |M| along the family",
                 "N = core norm to R_c plus the barrier tail to r_t; M = m(R_c), negative")
    ymax = math.ceil(max(max(r["N"] for r in allr), max(-r["M"] for r in allr)) / 200) * 200
    xm, ym = axes(svg, X, y1, PW, PH, a_ax, (0.0, ymax), "central lapse alpha_c (code units)",
                  "N and |M| (code units)", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
    polyline(svg, [xm(r["alpha_c"]) for r in allr], [ym(r["N"]) for r in allr], SERIES[0])
    polyline(svg, [xm(r["alpha_c"]) for r in allr], [ym(-r["M"]) for r in allr], SERIES[2])
    last_old = old[-1]
    callout(svg, xm(last_old["alpha_c"]), ym(last_old["N"]), "w = 1, end of #10", dx=-70, dy=-40)
    legend(svg, X + PW, y1 - 8, [("N", SERIES[0]), ("|M|", SERIES[2])])
    bottom = y1 + PH + 42

    # panel C: leak exponent
    y2 = caption(svg, X, bottom + 20, "C  leak exponent -ln(-Im w) against Re w, w > 1",
                 "Im w < 0, from the flux identity; larger means longer lived; conditional on A1 and A2")
    wl = [r["w"] for r in new]
    ly = [-r["ln_wI"] for r in new]
    lo = 10 ** math.floor(math.log10(min(ly)))
    hi = 10 ** math.ceil(math.log10(max(ly + [2 * math.pi * abs(r["M"]) / math.sqrt(r["w"] ** 2 - 1) for r in new])))
    xm, ym = axes(svg, X, y2, PW, PH, (1.0, math.ceil(max(wl) * 20) / 20), (lo, hi, "log"), "Re w (code units)",
                  "-ln(-Im w)", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
    gam = [2 * math.pi * abs(r["M"]) / math.sqrt(r["w"] ** 2 - 1) for r in new]
    polyline(svg, [xm(w) for w in wl], [ym(v) for v in gam], SERIES[2], width=1.5)
    polyline(svg, [xm(w) for w in wl], [ym(v) for v in ly], SERIES[1])
    legend(svg, X + PW, y2 - 8, [("-ln(-Im w), solver", SERIES[1]), ("2 pi |M| / sqrt(w^2 - 1), flat barrier by hand", SERIES[2])])
    marker(svg, "circle", xm(wl[0]), ym(ly[0]), SERIES[1], f"alpha_c {new[0]['alpha_c']:.6f}, Re w {wl[0]:.6f}, "
           f"-ln(-Im w) {ly[0]:.1f}")
    marker(svg, "diamond", xm(wl[-1]), ym(ly[-1]), SERIES[1], f"alpha_c {new[-1]['alpha_c']:.5f}, Re w {wl[-1]:.5f}, "
           f"-ln(-Im w) {ly[-1]:.2f}")
    callout(svg, xm(wl[0]), ym(ly[0]), f"w = {wl[0]:.5f}: {ly[0]:.3g}", dx=60, dy=30)
    callout(svg, xm(wl[-1]), ym(ly[-1]), f"w = {wl[-1]:.3f}: {ly[-1]:.3g}", dx=-60, dy=-30)
    better_hint(svg, X, y2, PW, PH, "right", label="longer-lived")
    bottom = y2 + PH + 44

    machine = "rpi5-ubuntu, " + (host_specs() or "Raspberry Pi 5") + ", 8 GB"
    height = footnote(svg, [f"continued rows: phantom_quasi.py follow at {COMMIT}, controls at {CTL}", "stored rows: I10-rpi5 follow.jsonl"],
                      machine, ["Im w is conditional on A1 (static real metric) and A2 (vacuum beyond R_c): numerical evidence"],
                      bottom, repo_url=REPO)
    with open(out, "w") as f:
        f.write(svg.finish(height))
    table(old, new)
    print("wrote", out)


if __name__ == "__main__":
    main(os.path.join(HERE, "phantom_quasi.svg"))
