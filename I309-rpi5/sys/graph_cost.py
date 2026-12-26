#!/usr/bin/env python3
"""graph_cost.py   from the folder above: cost.svg, the CPU time of every job against the baseline, from compare_summary.md."""
import os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from data_graphs import Axis, GRID, INK, INK_SOFT, SERIES, Svg, better_arrow, callout, caption, footnote, legend, segment

os.chdir(os.path.dirname(here))
JOBS = [("walkdump", "walk() alone, 442 walks"), ("bin", "the three binaries"), ("offgrid", "conical_offgrid.py, ctl"),
        ("global", "conical_global.py"), ("loglog", "conical_loglog.py")]
ARMS = [("off", "feature off", SERIES[0]), ("on", "feature on", SERIES[1])]

loads = []
for side in ("base", "new"):
    for arm, _, _ in ARMS:
        for job, _ in JOBS:
            loads += [float(v) for v in re.findall(r"^# .*\bload ([\d.]+)", open(f"{side}_{arm}_{job}.log").read(), re.M)]


def run_seconds(folder, control):
    return int(re.findall(r"^checks: .* (\d+) s$", open(f"{folder}/ctl_{control}.log").read(), re.M)[-1])


ndrift = run_seconds("ctl_base_on_global", "n-drift"), run_seconds("ctl_new_on_global", "n-drift")

data = {}
for line in open("compare_summary.md"):
    c = [s.strip() for s in line.split("|")[1:-1]]
    m = re.match(r"([-+][\d.]+)% \((\d+) s to (\d+) s\)", c[-1]) if len(c) == 7 else None
    if m:
        data[c[0], c[1]] = (float(m[1]), int(m[2]), int(m[3]))

W, x, w, top, row, bh = 760, 190, 450, 62, 40, 14
h = row * len(JOBS)
svg = Svg(W)
caption(svg, 16, 22, "CPU time of walk() on multishoot's Walker against walk.rs's own recursion",
        "user + system time, change against the same job at f402220; lower is better")
legend(svg, W - 16, 22, [(name, color) for _, name, color in ARMS])
lo = min(-80.0, min(v[0] for v in data.values()) - 5)
hi = max(20.0, max(v[0] for v in data.values()) + 5)
xmap = Axis(lo, hi, x, x + w)
for t in xmap.ticks():
    px = xmap(t)
    svg.line(px, top, px, top + h, INK_SOFT if t == 0 else GRID)
    svg.text(px, top + h + 15, f"{t:+.0f}" if t else "0", size=11, anchor="middle", tabular=True)
svg.line(x, top + h, x + w, top + h, INK_SOFT)
svg.text(x + w / 2, top + h + 34, "CPU time change (%)", size=12, fill=INK, anchor="middle")
for i, (job, label) in enumerate(JOBS):
    y = top + i * row
    svg.text(x - 10, y + row / 2 + 4, label, size=11, fill=INK, anchor="end")
    for k, (arm, name, color) in enumerate(ARMS):
        by = y + 5 + k * (bh + 2)
        if (arm, job) not in data:
            continue
        pct, a, b = data[arm, job]
        px = xmap(pct)
        segment(svg, min(px, xmap(0)), max(px, xmap(0)) + 2, by, bh, color, f"{label}, {name}: {a} s to {b} s, {pct:+.1f}%")
        text = f"{pct:+.1f}% ({a} s to {b} s)"
        if pct < 0:
            svg.text(xmap(0) + 6, by + bh - 3, text, size=10, anchor="start", tabular=True)
        else:
            svg.text(px + 6, by + bh - 3, text, size=10, anchor="start", tabular=True)
if ("off", "bin") in data:
    callout(svg, xmap(data["off", "bin"][0]) + 8, top + row + 12, "walk.rs's x recursion is gone", dx=40, dy=42)
by = top + [j for j, _ in JOBS].index("global") * row + 5 + bh + 2
svg.text(x + 8, by + bh - 3, f"its planted n-drift control walks farther: {ndrift[0]} s to {ndrift[1]} s", size=10, fill=INK)
better_arrow(svg, x + 100, top + h + 36, x + 34, top + h + 36, label="faster")
height = footnote(svg, ["base: walk.rs at f402220", "new: walk.rs at 5638eb1", "multishoot 5.0.0, rustc 1.100.1"],
                  "rpi5-ubuntu: Raspberry Pi 5, 8 GB, one core per job",
                  [f"shared machine, 1-minute load {min(loads):.1f} to {max(loads):.1f} on 4 cores", "one run per job"], top + h + 40,
                  "https://github.com/nmoinvaz/negative-mass")
open("cost.svg", "w").write(svg.finish(height))
print("| job | " + " | ".join(n for _, n, _ in ARMS) + " |\n|---|---|---|")
for job, label in JOBS:
    print(f"| {label} | " + " | ".join(f"{data[a, job][0]:+.1f}%" if (a, job) in data else "-" for a, _, _ in ARMS) + " |")
