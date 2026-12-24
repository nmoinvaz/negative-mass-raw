#!/usr/bin/env python3
"""E3 of #233: the final scaled residual of each resolve against ln P at the outer radius, both arms.
Reads run_05_e3a.jsonl and run_05_e3b.jsonl beside it, writes graph_e3_floor.svg and prints the table."""
import json
import math
import os

from data_graphs import better_hint, SERIES, SURFACE, INK, INK_SOFT, Svg, axes, callout, caption, footnote, host_specs, legend, marker, SHAPES

HERE = os.path.dirname(os.path.abspath(__file__))
ARMS = [("a", "base layout rule", SERIES[0], SHAPES[0]), ("b", "layout=1, base condition", SERIES[1], SHAPES[1])]
TOP = 1e3  # non-finite residuals are drawn on this line
LIMIT = 708.4  # -ln of the smallest normal f64, 2.2e-308


def load(arm):
    """(tail, ln P(r_t), final residual or None); a resolve_error line has no ln P, which is interpolated linearly in the tail"""
    rows = []
    for ln in open(os.path.join(HERE, f"run_05_e3{arm}.jsonl")):
        l = json.loads(ln)
        if l.get("cmd") == "resolve":
            f = l["fnorm"][-1]
            rows.append([l["tail"], l["lnP_rt"], f if math.isfinite(f) else None])
        elif l.get("cmd") == "resolve_error":
            rows.append([l["tail"], None, None])
    for i, r in enumerate(rows):
        if r[1] is None:
            (t0, p0, _), (t1, p1, _) = rows[i - 1], rows[i + 1]
            r[1] = p0 + (p1 - p0) * (r[0] - t0) / (t1 - t0)
            r.append("interpolated")
    return rows


def main():
    data = {a: load(a) for a, *_ in ARMS}
    print("arm  tail  ln P(r_t)  final residual")
    for a, rows in data.items():
        for t, lp, f, *note in rows:
            print(f"{a}  {t:4d}  {lp:9.1f}  {'non-finite' if f is None else f'{f:.2e}'}  {' '.join(note)}")
    W, X, Y, PW, PH = 760, 84, 70, 640, 330
    svg = Svg(W)
    caption(svg, 16, 24, "E3: the residual of a resolve against ln P at the outer radius",
            "the star at alpha_c = 3.9, tail grown in steps of 20/k, each solve from the one before; 1e-24 is the acceptance line")
    lo = -1000
    hidden = sum(1 for rows in data.values() for _, lp, *_ in rows if lp < lo)
    xm, ym0 = axes(svg, X, Y, PW, PH, (float(lo), -100.0), (-30.0, 3.0), "ln P(r_t) at the outer radius", "final scaled residual (lower is better)",
                   xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"1e{v:.0f}")
    ym = lambda v: ym0(math.log10(v))
    svg.line(X, ym(1e-24), X + PW, ym(1e-24), INK_SOFT, 1)
    svg.text(X + PW - 4, ym(1e-24) - 5, "1e-24", size=10, anchor="end")
    svg.line(xm(-LIMIT), Y, xm(-LIMIT), Y + PH, INK, 1)
    svg.text(xm(-LIMIT) - 5, ym(1e-12), "f64 limit -708", size=10, fill=INK, anchor="end")
    svg.text(X + 4, ym(TOP) + 16, "non-finite", size=10)
    for a, label, color, shape in ARMS:
        for t, lp, f, *_ in data[a]:
            if lp < lo:
                continue
            y = ym(TOP if f is None else f)
            marker(svg, shape, xm(lp), y, color, f"arm {a}, tail {t}/k: ln P(r_t) {lp:.1f}, " + ("non-finite" if f is None else f"residual {f:.2e}"))
    conv = {a: [(lp, f) for _, lp, f, *_ in data[a] if f is not None and f <= 1e-24] for a in data}
    lp_a, f_a = min(conv["a"])
    lp_b, f_b = max(conv["b"])
    callout(svg, xm(lp_b), ym(f_b), "layout=1 from tail 100", dx=-24, dy=-60)
    callout(svg, xm(lp_a), ym(f_a), f"base rule to {lp_a:.0f}", dx=-30, dy=-60)
    better_hint(svg, X, Y, PW, PH, "right", label="lower", reverse=True)
    legend(svg, X + PW, Y - 8, [(label, color) for _, label, color, _ in ARMS])
    h = footnote(svg, ["crate 7f918bc (native build), run_05_e3a/b.jsonl", "arm a tail 140: ln P interpolated", f"{hidden} non-finite points below ln P {lo} not drawn"], host_specs(),
                 ["load average 25 (shared machine)"], Y + PH + 44, repo_url="https://github.com/nmoinvaz/negative-mass-raw")
    open(os.path.join(HERE, "graph_e3_floor.svg"), "w").write(svg.finish(h))


main()
