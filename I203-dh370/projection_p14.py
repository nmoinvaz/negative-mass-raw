"""Cost of the rtol 1e-14 pass of 12.8 on (a) and (b), from the rows of the rtol 1e-12 pass.
  python3 projection_p14.py ROWS_1E12 ROWS_SIX NOW_UTC > projection_p14.txt   (run from notes/warp of the checkout)
The records to run are (a) and (b) less the six (their 1e-14 runs are d1bb5e9's), in three batches: (b), then (a) without the F_inf = 2 records, then the F_inf = 2 records.  One run costs t(rtol 1e-12, to the end) times the step ratio
(accepted steps at 1e-14 over 1e-12 on the six) times the share of the accepted steps that come before the first crossing, f = 0.92
(stop-cross at 1e-12 on (1.5, 3e4) and (4, 3e4): 9059 of 9824 and 7794 of 8481, first crossing identical to the full run's);
time per step is taken equal at the two tolerances."""
import datetime
import json
import sys

sys.path.insert(0, ".")
rows_path, six_path, now = sys.argv[1], sys.argv[2], sys.argv[3]
argv, sys.argv = sys.argv, [sys.argv[0]]
import conical_kappa_ends as ke  # noqa: E402
import conical_kappa_ends_rtolcheck as rc  # noqa: E402

rows = ke.read_rows([rows_path])
six = ke.read_rows([six_path])
a = {k for k, _ in rc.subset_a([rows_path])}
b = [(fi, c) for _, fi, c in rc.subset_b()]
run = (a | set(b)) - set(rc.REFS)
ratio = {k: six[k]["amended"]["runs"]["1e-14"]["acc"] / six[k]["amended"]["runs"]["1e-12"]["acc"] for k in six}
print(f"(a) {len(a)}, (b) {len(b)} (all in (a): {all(k in a for k in b)}), the six {len(rc.REFS)} ({len(set(rc.REFS) & a)} in (a)), to run: {len(run)}\n")
print("step ratio 1e-14 / 1e-12 on the six: " + ", ".join(f"({k[0]:g}, {k[1]:g}) {v:.2f}" for k, v in sorted(ratio.items())) + "\n")
cls = {"F_inf <= 16": (lambda f: f <= 16, (min(ratio[k] for k in ratio if k[0] <= 16), sum(ratio[k] for k in ratio if k[0] <= 16) / sum(1 for k in ratio if k[0] <= 16), max(ratio[k] for k in ratio if k[0] <= 16))),
       "F_inf 24, 32": (lambda f: f in (24, 32), (min(ratio.values()), 3.0, max(ratio.values()))),
       "F_inf >= 64": (lambda f: f >= 64, (min(ratio[k] for k in ratio if k[0] >= 64), sum(ratio[k] for k in ratio if k[0] >= 64) / sum(1 for k in ratio if k[0] >= 64), max(ratio[k] for k in ratio if k[0] >= 64)))}
F_SHARE = (0.92, 0.92, 1.0)


def cost(keys):
    tot = [0.0, 0.0, 0.0]
    for k in keys:
        t = rows[k]["amended"]["runs"]["1e-12"]["t"]
        for name, (sel, rr) in cls.items():
            if sel(k[0]):
                for i in range(3):
                    tot[i] += t * rr[i] * F_SHARE[i]
    return tot


print("| part | records | rtol 1e-12 time (h) | rtol 1e-14 to the first crossing, low / central / high (h) |")
print("|---|---|---|---|")
parts = [("(b), the 20 drawn", [k for k in b if k in run])]
mirror = {k for k in run if k[0] == 2.0}
parts += [("(a) less (b), the six and F_inf = 2", sorted(run - set(b) - mirror))]
parts += [("(a) with F_inf = 2 (mirror of -2)", sorted(mirror))]
parts += [("all to run", sorted(run))]
for name, keys in parts:
    t12 = sum(rows[k]["amended"]["runs"]["1e-12"]["t"] for k in keys) / 3600
    c = [v / 3600 for v in cost(keys)]
    print(f"| {name} | {len(keys)} | {t12:.2f} | {c[0]:.1f} / {c[1]:.1f} / {c[2]:.1f} |")
for name, (sel, rr) in cls.items():
    ks = [k for k in run if sel(k[0])]
    c = [v / 3600 for v in cost(ks)]
    print(f"| {name} | {len(ks)} | {sum(rows[k]['amended']['runs']['1e-12']['t'] for k in ks) / 3600:.2f} | {c[0]:.1f} / {c[1]:.1f} / {c[2]:.1f} |")
t0 = datetime.datetime.fromisoformat(now)
c = [v / 3600 for v in cost(sorted(run))]
print("\nend if started at " + now + " UTC and run on one process at the load of the 1e-12 pass (17 to 26): " + ", ".join((t0 + datetime.timedelta(hours=h)).strftime("%F %H:%M") for h in c))
print("only (b): " + ",".join(f"{fi:g}:{cc:g}" for fi, cc in b))
print("only (a) less (b), the six and F_inf = 2: " + ",".join(f"{k[0]:g}:{k[1]:g}" for k in sorted(run - set(b) - mirror)))
print("only F_inf = 2: " + ",".join(f"{k[0]:g}:{k[1]:g}" for k in sorted(mirror)))
