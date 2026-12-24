"""Graph of #281's two estimators against the total-step prediction, per member and per h.

    python3 asym_throat_graph.py --code=<checkout>/notes/wormhole_evolution --runs=../runs --out=asym_throat_k_c.svg

Reads the stored runs through asym_throat.stored_suite (the reader `analyze` uses) and prints the plotted numbers.
"""
import math
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data_graphs import GRID, INK, INK_SOFT, SERIES, Svg, axes, better_hint, callout, caption, dodge_markers, footnote, host_specs, legend, marker

ARGS = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if "=" in a)
CODE = os.path.abspath(ARGS.get("code", "."))
RUNS = os.path.abspath(ARGS.get("runs", "../runs"))
OUT = ARGS.get("out", "asym_throat_k_c.svg")
sys.path.insert(0, CODE)
import asym_throat as at  # noqa: E402

FLOOR = 1e-9
BAR = 1e-3
D_SLOT = {4: 0, 5: 1, 6: 2}


def points(S):
    """One row per run: member, D, h index, v_end, |rel k_inf|, |rel c at r = 50|, |rel cx|, with signs."""
    rows = []
    for mid, m in S.items():
        for q, (h, s) in enumerate(sorted(m["runs"].items(), reverse=True)):
            rows.append(dict(mid=mid, D=m["D"], q=q, h=h, v=s["v_end"], k=s["kinf"] / s["k_pred"] - 1, c=s["c"] / s["c_pred"] - 1, cx=s["cx"] / s["c_pred"] - 1))
    return rows


def log_axis(vals):
    lo = 10 ** math.floor(math.log10(max(min(v for v in vals if v > 0), FLOOR)))
    return lo, 10 ** math.ceil(math.log10(max(max(vals), BAR * 1.5)))


def fmt_log(v):
    return f"{v:.0e}".replace("e-0", "e-").replace("e+0", "e+")


def panel(svg, rows, top, title, sub, series, x, w, h, xl=(-0.6, 0.4)):
    """series: list of (field, selector, color, shape, label)."""
    vals = [abs(r[f]) for r in rows for f, sel, *_ in series if sel(r)]
    yl = log_axis(vals + [BAR])
    y = caption(svg, x, top, title, sub)
    xmap, ymap = axes(svg, x, y, w, h, xl, (*yl, "log"), "locus drift v at the end of the run (negative: toward the R end)",
                      "|measured / predicted - 1|", xfmt=lambda v: f"{round(v, 1) + 0.0:+.1f}", yfmt=fmt_log)
    svg.add(f'<line x1="{x}" y1="{ymap(BAR):.1f}" x2="{x + w}" y2="{ymap(BAR):.1f}" stroke="{INK}" stroke-width="1" stroke-dasharray="5 4"/>')
    svg.text(x + 0.8 * w, ymap(BAR) - 5, "bar 1e-3", size=10, fill=INK, anchor="end")
    better_hint(svg, x, y, w, h, "right", label="better*", reverse=True)
    dodged = dodge_markers({i: {(r["mid"], r["q"]): (xmap(r["v"]), ymap(max(abs(r[f]), FLOOR))) for r in rows if sel(r)}
                            for i, (f, sel, *_) in enumerate(series)})
    for i, (f, sel, color, shape, label) in enumerate(series):
        for r in rows:
            if sel(r):
                px, py = dodged[i][(r["mid"], r["q"])]
                marker(svg, shape, px, py, color, f"{r['mid']} D={r['D']}  h={r['h']:g}  {label}: {r[f]:+.2e} (v={r['v']:+.4f})")
    return y + h, xmap, ymap, dodged


def main():
    S = at.stored_suite([RUNS])
    rows = points(S)
    n_runs = len(rows)
    total = sum(len(m[3]) for m in at.MEMBERS.values())
    print(f"{n_runs} of {total} runs\n\n    id    D  h        v_end     k_inf rel    c(r=50) rel    cx rel")
    for r in rows:
        print(f"    {r['mid']:<4s}  {r['D']}  {r['h']:<8g} {r['v']:+8.4f}  {r['k']:+.2e}   {r['c']:+.2e}     {r['cx']:+.2e}")

    svg = Svg(760)
    x, w, ph = 80, 590, 190
    d_items = [(f"D = {d}", SERIES[i]) for d, i in D_SLOT.items() if any(r["D"] == d for r in rows)]
    series_a = []
    for d, i in D_SLOT.items():
        for q, shape in ((0, "circle"), (1, "square")):
            if any(r["D"] == d and r["q"] == q for r in rows):
                series_a.append(("k", (lambda r, d=d, q=q: r["D"] == d and r["q"] == q), SERIES[i], shape, f"D={d} k_inf" + (" at h" if q == 0 else " at h/2")))
    bottom, xmap, ymap, dodged = panel(
        svg, rows, 24, "k_inf of the throat locus against 2/(nA^2 - n - 1), A the total step",
        "one marker per run; circle h, square h/2; *closer to zero is better; dashed line is the 1e-3 bar", series_a, x, w, ph)
    legend(svg, x + w, 20, d_items)
    worst = max(rows, key=lambda r: abs(r["k"]))
    for i, (f, sel, *_) in enumerate(series_a):
        if sel(worst):
            px, py = dodged[i][(worst["mid"], worst["q"])]
            callout(svg, px, py, f"largest: {worst['mid']} {worst['k']:+.1e}", dx=-26, dy=-22)

    series_b = []
    for d, i in D_SLOT.items():
        for field, shape, label in (("c", "circle", "c at r = 50 against n^2A^2/2 (1 - v^2)"), ("cx", "diamond", "extrapolated c/(1 - v^2) against n^2A^2/2")):
            if any(r["D"] == d for r in rows):
                series_b.append((field, (lambda r, d=d: r["D"] == d), SERIES[i], shape, label))
    top_b = bottom + 66
    bottom, xmap, ymap, dodged = panel(
        svg, rows, top_b, "c = |rho|/H^2 of the throat locus against the drift-corrected prediction (conditional on v = nu)",
        "circle: c at r = 50 against n^2A^2/2 (1 - v^2); diamond: extrapolated c/(1 - v^2) against n^2A^2/2; *closer to zero is better", series_b, x, w, ph)
    miss = max(rows, key=lambda r: abs(r["c"]))
    if abs(miss["c"]) > BAR:
        for i, (f, sel, *_) in enumerate(series_b):
            if f == "c" and sel(miss):
                px, py = dodged[i][(miss["mid"], miss["q"])]
                callout(svg, px, py, f"over the bar: {miss['mid']} {miss['c']:+.1e}", dx=26, dy=-14)

    commit = subprocess.run(["git", "-C", CODE, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    warnings = ["shared machine, load 10 or more from other projects (the results do not depend on timing)"]
    if n_runs < total:
        warnings.append(f"partial: {n_runs} of {total} runs")
    if any(r["D"] > 4 for r in rows):
        warnings.append("D = 5 and 6 read at X = 200 (D = 4 at X = 400)")
    height = footnote(svg, [f"asym_throat.py {commit}"], host_specs(), warnings, bottom + 44,
                      repo_url="https://github.com/nmoinvaz/negative-mass-raw")
    with open(OUT, "w") as f:
        f.write(svg.finish(height))
    print(f"\nwrote {OUT}")


main()
