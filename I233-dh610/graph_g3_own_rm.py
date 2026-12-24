#!/usr/bin/env python3
"""G3 in its declared form (#233): the relative difference of D between the two layouts at each grid point, each star at its own
matching radius, from the gate_d lines of run_08_g35/g40/g4015.jsonl beside it. Writes graph_g3_own_rm.svg and prints the table."""
import json
import math
import os

from data_graphs import better_hint, SERIES, INK, INK_SOFT, Svg, axes, callout, caption, footnote, host_specs, legend, marker, SHAPES

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [("3.5", "run_08_g35.jsonl"), ("4.0", "run_08_g40.jsonl"), ("4.015", "run_08_g4015.jsonl")]


def load(name):
    for ln in open(os.path.join(HERE, name)):
        l = json.loads(ln)
        if l.get("cmd") == "gate_d":
            d1, d2 = [float(x) for x in l["d1"]], [float(x) for x in l["d2"]]
            return [abs(a - b) / max(abs(a), abs(b)) for a, b in zip(d1, d2)]
    raise SystemExit(f"no gate_d line in {name}")


def main():
    data = [(a, load(n)) for a, n in FILES]
    print("alpha_c  grid points  min        median     max")
    for a, r in data:
        print(f"{a:<8} {len(r):<12} {min(r):.2e}  {sorted(r)[len(r) // 2]:.2e}  {max(r):.2e}")
    W, X, Y, PW, PH = 760, 84, 70, 640, 300
    svg = Svg(W)
    caption(svg, 16, 24, "G3, declared form: D from the two layouts, each at its own matching radius",
            "relative difference at each of the 57 grid points (sigma^2 from -0.2 to 0.995 thr, 0 at point 24); the bar is 1e-12")
    xm, ym0 = axes(svg, X, Y, PW, PH, (-1.0, 57.0), (-5.0, -1.5), "grid point (index in the declared grid)", "relative difference of D (lower is better)",
                   xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"1e{v:.0f}")
    ym = lambda v: ym0(math.log10(v))
    for i, (a, r) in enumerate(data):
        for j, v in enumerate(r):
            marker(svg, SHAPES[i], xm(j), ym(max(v, 1e-5)), SERIES[i], f"alpha_c {a}, point {j}: relative difference {v:.2e}")
    top = max(data[0][1])
    callout(svg, xm(30), ym(top), "nearly constant in the point: 4.5e-3 to 4.6e-3 at 3.5", dx=-30, dy=-24)
    better_hint(svg, X, Y, PW, PH, "right", label="lower", reverse=True)
    legend(svg, X + PW, Y - 8, [(f"alpha_c = {a}", SERIES[i]) for i, (a, _) in enumerate(data)])
    h = footnote(svg, ["crate 8d60308 (native build), run_08_g35/g40/g4015.jsonl", "at one common matching radius the difference is 0 at every point (run_11)"], host_specs(),
                 ["load average 25 (shared machine)"], Y + PH + 44, repo_url="https://github.com/nmoinvaz/negative-mass-raw")
    open(os.path.join(HERE, "graph_g3_own_rm.svg"), "w").write(svg.finish(h))


main()
