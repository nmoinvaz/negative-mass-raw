"""c*(F_inf) at three floors against the first-order prediction. Reads record.csv, writes record_cstar.svg."""
import csv
import os
import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullFormatter

here = os.path.dirname(os.path.abspath(__file__))
rows = [r for r in csv.DictReader(open(os.path.join(here, "record.csv"))) if r["kind"] == "record"]
floors = sorted({r["f"] for r in rows}, key=float)
col = {"1e-05": "#1b6ca8", "1e-06": "#c0561b", "1e-07": "#3b8a3e"}
fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 4.2))
for f in floors:
    R = [r for r in rows if r["f"] == f]
    F = [float(r["F_inf"]) for r in R]
    c = [float(r["c_star"]) for r in R]
    pred = [float(r["prediction"]) for r in R]
    a1 = float(R[0]["a1"])
    c0 = pred[0] - a1 * F[0]
    xs = [0, 0.052]
    a.plot(xs, [c0 + a1 * x for x in xs], color=col[f], lw=1, ls="--")
    a.plot(F, c, "o", color=col[f], ms=4)
    a.annotate(f"floor {float(f):g}", (F[0], c[0]), textcoords="offset points", xytext=(-52, 4), color=col[f], fontsize=9)
    b.loglog(F, [abs(float(r["diff"])) for r in R], "o-", color=col[f], ms=4, lw=1)
    b.loglog(F, [float(r["tolerance"]) for r in R], color=col[f], lw=1, ls=":")
a.set_xlabel("F_inf")
a.set_ylabel("c* (eta* = floor)")
a.set_title("points: bisection, dashed: c_pred + a1 F_inf")
b.set_xlabel("F_inf")
b.set_ylabel("|c* - (c_pred + a1 F_inf)|")
b.set_title("difference (solid) against its tolerance (dotted)")
for ax in (a, b):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
b.xaxis.set_minor_formatter(NullFormatter())
fig.tight_layout()
fig.savefig(os.path.join(here, "record_cstar.svg"))
