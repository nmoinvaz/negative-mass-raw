#!/usr/bin/env python3
"""Graphs of I374-mac: where the analytic conical members end, and S along some of them.

Reads the member-side records of conical_degeneration.py (one JSON line per member-side, record/sides_<side>_<N>.jsonl) and writes
eta_end.svg (the end of each member against F(0), both signs of F'(0)) and S_along.svg (S/scale along six member-sides).
Usage: plot_degeneration.py PLUS.jsonl MINUS.jsonl OUTDIR
Standard library only; data_graphs.py is the vendored copy of the arriba graph-data primitives."""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data_graphs import (GRID, INK, INK_SOFT, SERIES, Svg, axes, callout, caption, footnote, host_specs, legend, marker)  # noqa: E402

KINDS = [("fold", SERIES[0]), ("F->0", SERIES[1]), ("a3->0", SERIES[2]), ("other", SERIES[3]), ("none to 200", SERIES[9])]
KCOL = dict(KINDS)
REPO = "https://github.com/nmoinvaz/negative-mass-raw"


def load(path):
    return [json.loads(ln) for ln in open(path)]


def end_kind(r):
    e = r["C"]["end"]
    if e["kind"] == "End":
        return "none to 200"
    ck = e.get("ckind")
    return {"fold": "fold", "F->0": "F->0", "a3->0": "a3->0", "kappa": "a3->0"}.get(ck, "other")


def eta_F(r):
    e = r["C"]["end"]
    return abs(e["xstar"] if e["kind"] == "Singular" and e["xstar"] is not None else e["x"])


def fig_eta_end(plus, out, sources, machine):
    svg = Svg(900)
    y0 = caption(svg, 16, 24, "End of each analytic conical member on eta > 0 (F' = 0 and S11 = 0 never occur before it)",
                 "188 members (#167's 100 and a grid of 88), plus side; the minus side of (f, g) is the plus side of (f, -g). 'none to 200': no end up to eta = 200")
    legend(svg, 884, y0 + 6, [(k, c) for k, c in KINDS])
    panels = [("F'(0) = g > 0", 1, 60), ("F'(0) = g < 0", -1, 480)]
    top, h, w = y0 + 26, 330, 360
    for title, sg, x in panels:
        xm, ym = axes(svg, x, top, w, h, (0.08, 10, "log"), (3e-4, 300, "log"), "|F(0)|  (F(0) < 0: diamond)", "end of the member, |eta|  (log)",
                      xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
        svg.text(x + 4, top + 14, title, size=12, fill=INK)
        for r in plus:
            if (r["g"] > 0) != (sg > 0):
                continue
            k = end_kind(r)
            val = min(eta_F(r), 280.0) if k != "none to 200" else 200.0
            shape = "circle" if r["f"] > 0 else "diamond"
            marker(svg, shape, xm(abs(r["f"])), ym(val), KCOL[k], f"f = {r['f']:g}, g = {r['g']:g}: {k} at |eta| = {eta_F(r):.6g}")
    return svg, top + h + 46


def pow10_label(v):
    """Tick labels at powers of ten only (the primitive's 1-2-5 ticks are too dense over three decades)."""
    e = math.log10(v)
    return f"{v:g}" if abs(e - round(e)) < 1e-9 else ""


def fig_S(plus, out, sources, machine):
    svg = Svg(900)
    y0 = caption(svg, 16, 24, "S = O+ + O- along six members, in units of its leading term at eta = 0: S eta / (-8 g (f^2 - 1))",
                 "S at 40 digits on the crate's states, against |eta| / eta_end (the end of the member: fold, F -> 0, a3 -> 0, or 200); rings: simple zeros of S; no poles occur")
    wanted = [(2.0, 1.0), (0.6, 3.0), (0.5, -0.1), (3.0, 0.1), (2.0, -100.0), (0.5, 1.0)]
    recs = {(r["f"], r["g"]): r for r in plus}
    top = y0 + 14
    for i, key in enumerate(wanted):
        r = recs.get(key)
        if r is None:
            continue
        col, row = i % 2, i // 2
        x, y, w, h = 80 + col * 440, top + row * 215, 340, 150
        S = r["S"]
        f, g = key
        lead = -8 * g * (f * f - 1)
        end = max(abs(v) for v in S["grid"])
        pts_t = [(abs(e) / end, max(-3.0, min(3.0, v * abs(e) / lead))) for e, v in zip(S["grid"], S["S"]) if abs(e) / end >= 1e-3]
        xm, ym = axes(svg, x, y, w, h, (1e-3, 1.0, "log"), (-3.0, 3.0), "|eta| / eta_end", "S eta / leading", xfmt=pow10_label, yfmt=lambda v: f"{v:g}")
        k = end_kind(r)
        pts = " ".join(f"{xm(a):.1f},{ym(b):.1f}" for a, b in pts_t)
        svg.add(f'<polyline points="{pts}" fill="none" stroke="{KCOL[k]}" stroke-width="1.8"/>')
        svg.text(x + 4, y - 8, f"f = {f:g}, g = {g:g}: {k}, eta_end = {end:.6g}", size=11, fill=INK)
        for z in S["zeros"]:
            t = abs(z) / end
            if t >= 1e-3:
                svg.add(f'<circle cx="{xm(t):.1f}" cy="{ym(0):.1f}" r="5" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    return svg, top + 3 * 215 - 10


def main():
    plus = load(sys.argv[1])
    minus = load(sys.argv[2])
    out = sys.argv[3]
    sources = ["conical_degeneration.py (branch wip/i374-conical-degeneration)", "crate conical_global (multishoot 5.0.0, multisolver 0.3.0, rustc 1.94.0)", "scipy DOP853"]
    machine = host_specs()
    warnings = []
    print("end kinds (plus side):", {k: sum(1 for r in plus if end_kind(r) == k) for k, _ in KINDS})
    for name, fn in (("eta_end.svg", fig_eta_end), ("S_along.svg", fig_S)):
        svg, bottom = fn(plus, out, sources, machine)
        height = footnote(svg, sources, machine, warnings, bottom, REPO)
        with open(os.path.join(out, name), "w") as fh:
            fh.write(svg.finish(height))
        print("wrote", os.path.join(out, name))


if __name__ == "__main__":
    main()
