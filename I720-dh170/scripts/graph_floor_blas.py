#!/usr/bin/env python3
"""The floor A_eff per BLAS and kernel at (l, gamma) = (5, 1000) and (6, 1000), base, and eps_Y of each of the 24 realizations.

  python3 scripts/graph_floor_blas.py > floor_blas_A.txt      # from I720-dh170/; reads logs/blas_check_real.txt and the floor_*.jsonl, writes floor_blas_A.svg there
"""
import glob, json, math, os, re, statistics

from data_graphs import INK, INK_SOFT, SERIES, SHAPES, Svg, axes, callout, caption, footnote, host_specs, legend, marker

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KINDS = [("acc", "Accelerate", os.path.join(HERE, "..", "I720-mac", "acc_l{l}")), ("hsw", "OpenBLAS Haswell", os.path.join(HERE, "hsw_l{l}")),
         ("nhm", "OpenBLAS Nehalem", os.path.join(HERE, "nhm_l{l}"))]
SLOT = {(l, k): 6 * (l - 5) + 2 * i for l in (5, 6) for i, (k, _, _) in enumerate(KINDS)}
TICK = {SLOT[(l, k)]: n.replace("OpenBLAS ", "") for l in (5, 6) for k, n, _ in KINDS}
A_PRED = 1.57e-10 * 0.075  # taylor_drift.md: A of sprite1's 24 times the Mac / OpenBLAS ratio of #686's one realization


def slot_labels(svg, xmap, bottom):
    for x, name in TICK.items():
        svg.text(xmap(x), bottom + 15, name, size=11, anchor="middle")


def estimates():
    out = {}
    for line in open(os.path.join(HERE, "logs", "blas_check_real.txt")):
        m = re.match(r"RESULT (\w+) l=(\d): n (\d+)  median eps_Y (\S+) .*? A_eff (\S+) \(bootstrap SD of ln (\S+);", line)
        if m:
            out[(int(m[2]), m[1])] = dict(n=int(m[3]), med=float(m[4]), A=float(m[5]), s=float(m[6]))
    return out


def eps_y(k, l):
    d = dict(KINDS_DIR)[k].format(l=l)
    rows = {}
    for f in sorted(glob.glob(os.path.join(d, f"floor_l{l}_g1000_base_e*.jsonl"))):
        rows[int(re.search(r"_e(\d+)\.jsonl$", f)[1])] = json.loads(open(f).readline())["eps_y"]
    return rows


KINDS_DIR = [(k, d) for k, _, d in KINDS]


def main():
    est = estimates()
    series = {(l, k): eps_y(k, l) for l in (5, 6) for k, _, _ in KINDS}
    width, left, pw = 760, 90, 640
    svg = Svg(width)
    svg.text(16, 22, "The floor A on Accelerate and two OpenBLAS kernels, 24 realizations each, gamma = 1000", size=14, fill=INK, weight="bold")
    legend(svg, width - 16, 44, [(n, SERIES[i]) for i, (_, n, _) in enumerate(KINDS)])
    xlab = "BLAS and kernel; l = 5 left, l = 6 right"
    y = 64
    caption(svg, left, y, "A_eff = median eps_Y / median of the smallest sines", "bars: A_eff exp(+-1 s), s the bootstrap SD of ln A_eff (4000 resamples, seed 720); line: the Accelerate level predicted before the runs")
    ph = 210
    xmap, ymap = axes(svg, left, y + 56, pw, ph, (-1, 11), (8e-12, 6e-10, "log"), xlab, "A_eff", xfmt=lambda v: "", yfmt=lambda v: f"{v:.0e}")
    svg.line(xmap(5), y + 56, xmap(5), y + 56 + ph, INK_SOFT)
    slot_labels(svg, xmap, y + 56 + ph)
    for l in (5, 6):
        svg.text(xmap(SLOT[(l, "hsw")]), y + 50, f"l = {l}", size=12, fill=INK, anchor="middle", weight="bold")
    svg.line(xmap(-1), ymap(A_PRED), xmap(11), ymap(A_PRED), INK)
    svg.text(xmap(5) + 6, ymap(A_PRED) - 5, f"predicted for Accelerate: 0.075 x A of sprite1's 24 = {A_PRED:.1e}", size=10, fill=INK)
    print("A_eff per BLAS and kernel (blas-check output, bootstrap SD of ln A_eff)")
    print(f"  {'l':>1} {'kernel':<11} {'n':>3} {'median eps_Y':>13} {'A_eff':>10} {'s':>6} {'A_eff exp(-s)':>14} {'A_eff exp(+s)':>14}")
    for l in (5, 6):
        for i, (k, name, _) in enumerate(KINDS):
            e = est[(l, k)]
            lo, hi = e["A"] * math.exp(-e["s"]), e["A"] * math.exp(e["s"])
            x = xmap(SLOT[(l, k)])
            svg.line(x, ymap(lo), x, ymap(hi), SERIES[i], 2)
            for yy in (lo, hi):
                svg.line(x - 5, ymap(yy), x + 5, ymap(yy), SERIES[i], 2)
            marker(svg, SHAPES[i], x, ymap(e["A"]), SERIES[i], f"{name}, l = {l}: A_eff {e['A']:.3e}, 1 s interval {lo:.3e} .. {hi:.3e}, n = {e['n']}")
            print(f"  {l:>1} {k:<11} {e['n']:>3} {e['med']:>13.3e} {e['A']:>10.3e} {e['s']:>6.3f} {lo:>14.3e} {hi:>14.3e}")
    y2 = y + 56 + ph + 74
    caption(svg, left, y2, "eps_Y of each realization (extra_chunks e = 0 .. 23)", "bars: medians; ring: #686's one Mac realization, which is e = 0 here to the last bit")
    ph2 = 230
    xmap, ymap = axes(svg, left, y2 + 56, pw, ph2, (-1, 11), (2e-16, 3e-13, "log"), xlab, "eps_Y", xfmt=lambda v: "", yfmt=lambda v: f"{v:.0e}")
    svg.line(xmap(5), y2 + 56, xmap(5), y2 + 56 + ph2, INK_SOFT)
    slot_labels(svg, xmap, y2 + 56 + ph2)
    print("\neps_Y of the 24 realizations (smallest, median, largest)")
    for l in (5, 6):
        for i, (k, name, _) in enumerate(KINDS):
            rows = series[(l, k)]
            vals = sorted(rows.values())
            med = statistics.median(vals)
            xc = SLOT[(l, k)]
            for e, v in rows.items():
                jit = ((e * 5) % 24 - 11.5) / 24 * 1.5
                marker(svg, SHAPES[i], xmap(xc + jit), ymap(v), SERIES[i], f"{name}, l = {l}, e = {e}: eps_Y {v:.3e}")
            svg.line(xmap(xc - 0.85), ymap(med), xmap(xc + 0.85), ymap(med), INK, 2)
            print(f"  l = {l} {k:<4} n {len(vals)}  {vals[0]:.3e}  {med:.3e}  {vals[-1]:.3e}")
    e0 = series[(5, "acc")][0]
    jit = ((0 * 5) % 24 - 11.5) / 24 * 1.5
    callout(svg, xmap(SLOT[(5, "acc")] + jit), ymap(e0), "#686's Mac draw: 2nd lowest of 24", dx=30, dy=22)
    height = footnote(svg, ["taylor_drift.py blas-check, branch wip/i720-floor-blas", "ensembles: raw I720-dh170 (OpenBLAS 0.3.34, Intel i7-7700) and I720-mac (Accelerate, Apple M5)"],
                      host_specs(), ["error bars are a spread over chunk grids (bootstrap SD of ln A_eff), not a bound; dh170 ran at load 3 - 8 shared with other jobs"], y2 + 56 + ph2 + 44, "https://github.com/nmoinvaz/negative-mass")
    with open(os.path.join(HERE, "floor_blas_A.svg"), "w") as f:
        f.write(svg.finish(height))


if __name__ == "__main__":
    main()
