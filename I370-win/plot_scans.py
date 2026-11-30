"""plot_scans.py: -D(gamma) of the compact phantom star at alpha_0 = 1.30, l = 2 to 6, from data/scan_a1.30_l*.csv.

Run from this folder:  python -I -X utf8 plot_scans.py     (writes scans_D.svg beside the data)
Every D in the five scans is negative; the plot shows -D on a log axis. l = 2, 3 are the 397-point scans (#369), l = 4, 5, 6 the
100-point scans (#370). Colors: the dataviz skill's categorical slots 1 to 5 (validated, adjacent pairs, light surface); the
curves are also labeled at their right ends.
"""
import os

import matplotlib

matplotlib.use("svg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SCANS = [(2, "scan_a1.30_l2_g397.csv", "#257de0"), (3, "scan_a1.30_l3_g397.csv", "#f47230"), (4, "scan_a1.30_l4.csv", "#00b894"),
         (5, "scan_a1.30_l5.csv", "#f2a600"), (6, "scan_a1.30_l6.csv", "#ee7fac")]
INK, INK2, GRID = "#191919", "#666666", "#e3e3e3"

plt.rcParams.update({"svg.fonttype": "none", "font.family": "sans-serif", "font.size": 10, "axes.edgecolor": GRID,
                     "text.color": INK, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2})
fig, ax = plt.subplots(figsize=(8.4, 5.0))
fig.patch.set_facecolor("#ffffff")
ends = []
for l, name, col in SCANS:
    d = np.loadtxt(os.path.join(HERE, "data", name), delimiter=",", skiprows=1)
    assert np.all(d[:, 1] < 0), f"l = {l}: D not negative everywhere"
    ax.plot(d[:, 0], -d[:, 1], color=col, lw=2, marker="o", ms=3.5 if len(d) < 200 else 2.5, mec="#ffffff", mew=0.5,
            label=f"l = {l} ({len(d)} points)", solid_capstyle="round")
    ends.append((l, col, d[-1, 0], -d[-1, 1]))
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(1e-3, 300)
ax.set_xlabel("real gamma")
ax.set_ylabel("-D(gamma)")
ax.grid(True, which="major", color=GRID, lw=0.8)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.set_title("Compact phantom star, alpha_0 = 1.30: -D(gamma) is positive at every point, l = 2 to 6", loc="left", fontsize=11, color=INK)
leg = ax.legend(loc="lower left", frameon=False, labelcolor=INK)
fig.subplots_adjust(left=0.10, right=0.90, top=0.92, bottom=0.11)
fig.canvas.draw()

# direct labels at the right ends, pushed apart to at least 12 pt (pixels from transData, points in the offset)
pts = sorted((ax.transData.transform((x, y))[1], l, col, x, y) for l, col, x, y in ends)
ypos = []
for i, (py, l, col, x, y) in enumerate(pts):
    ypos.append(py if i == 0 else max(py, ypos[-1] + 12 * fig.dpi / 72))
for (py, l, col, x, y), pyl in zip(pts, ypos):
    ax.annotate(f"l = {l}", xy=(x, y), xytext=(8, (pyl - py) * 72 / fig.dpi), textcoords="offset points", va="center", ha="left", color=INK, fontsize=9,
                annotation_clip=False, arrowprops=None)
fig.savefig(os.path.join(HERE, "scans_D.svg"), format="svg", facecolor=fig.get_facecolor())
print("wrote scans_D.svg")
