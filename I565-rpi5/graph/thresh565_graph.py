#!/usr/bin/env python3
"""Graph of the c03 chain: Im s / (1 - w), Re s and a^2 against alpha_0, inherited (#559) and new (#565) stars.

usage: thresh565_graph.py ROWS.json OUT.svg [--new-below=1.1344] [--guard=0.994]
ROWS.json is the `thresh565.py kab --out=X.md` json (alpha, re_s, im_s, ratio, a2 per star).
Also prints the plotted numbers as a table.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data_graphs as G  # noqa: E402


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
    rows = json.load(open(args[0]))
    out = args[1]
    a_new = float(opt.get("new-below", 1.1344))
    guard = float(opt.get("guard", 0.994))
    rows.sort(key=lambda r: r["alpha"])
    old = [r for r in rows if r["alpha"] >= a_new - 1e-9]                       # #559's stars, the anchor included
    new = [r for r in rows if r["alpha"] < a_new - 1e-9]
    print("| alpha_0 | Im s / (1 - w) | Re s | a^2 | run |\n|---|---|---|---|---|")
    for r in reversed(rows):
        print(f"| {r['alpha']:.4f} | {r['ratio']:.4f} | {r['re_s']:+.4e} | {r['a2']:.5f} | {'I559' if r in old else 'I565'} |")
    xlo = min(r["alpha"] for r in rows) - 0.002
    xhi = max(r["alpha"] for r in rows) + 0.002
    svg = G.Svg(760)
    series = [("I559 stars", G.SERIES[0], old), ("I565 stars", G.SERIES[1], new)]
    x0, w, h = 84, 640, 150
    y = 60
    panels = [
        ("Im s / (1 - omega) along the chain", "the branch point is at 1; the declared guard is %.3f" % guard, "ratio", (min(r["ratio"] for r in rows) - 0.01, 1.005),
         "Im s / (1 - omega)", lambda v: f"{v:.3f}", "none"),
        ("Re s along the chain", "positive means growing; no sign change expected above the noise floor of D", "re_s", None,
         "Re s (1e-8)", lambda v: f"{v:.0f}", "scale"),
        ("a^2 = (Re k)^2 along the chain", "k = sqrt(1 + (s + i omega)^2); a^2 reaching 0 is the branch point", "a2", (0.0, max(r["a2"] for r in rows) * 1.05),
         "a^2", lambda v: f"{v:.2f}", "none"),
    ]
    for title, sub, key, yr, ylabel, yfmt, mode in panels:
        top = G.caption(svg, x0, y, title, sub)
        scale = 1e8 if mode == "scale" else 1.0
        vals = [r[key] * scale for r in rows]
        if yr is None:
            yr = (min(0.0, min(vals)) - 0.1 * abs(max(vals)), max(vals) * 1.15)
        xm, ym = G.axes(svg, x0, top, w, h, (xlo, xhi), yr, "alpha_0 (the chain runs from right to left)", ylabel, xfmt=lambda v: f"{v:.3f}", yfmt=yfmt)
        if key == "ratio":
            for yy, lab in ((1.0, "branch point"), (guard, "guard")):
                svg.line(x0, ym(yy), x0 + w, ym(yy), G.INK_SOFT)
                svg.text(x0 + w - 4, ym(yy) - 4, lab, size=10, anchor="end")
        if key == "re_s":
            svg.line(x0, ym(0.0), x0 + w, ym(0.0), G.INK_SOFT)
        for name, col, pts in series:
            for r in pts:
                G.marker(svg, "circle", xm(r["alpha"]), ym(r[key] * scale), col, f"{name}: alpha_0 {r['alpha']:.4f}, {ylabel} {r[key] * scale:.5g}")
        y = top + h + 66
    G.legend(svg, x0 + w, 40, [(n, c) for n, c, p in series if p])
    last = min(rows, key=lambda r: r["alpha"])
    warn = ["Re s is within 1e-7 of 0 at every star: signs come from box counts and the delay sign, not from Re s alone"]
    height = G.footnote(svg, ["#565 chain tracker (thresh565.py, chain559 rules)", "#559 stars inherited unchanged"], G.host_specs(), warn, y - 20,
                        "https://github.com/nmoinvaz/negative-mass-raw")
    open(out, "w").write(svg.finish(height))
    print(f"wrote {out} ({len(rows)} stars, last alpha_0 {last['alpha']:.4f}, ratio {last['ratio']:.4f})")


if __name__ == "__main__":
    main()
