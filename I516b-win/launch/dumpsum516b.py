"""dumpsum516b.py: copies the fields of each run's dump and r_min out of the run json and log, no thresholds, no verdicts.

Usage: python -I -X utf8 dumpsum516b.py <I516b-win folder>   (prints markdown to stdout).
Per run: dump length n, x+ of the first and last point (xp0, xp0 + (n - 1) dxp), the least r on the dump with its index and x+,
the run's own r_min (code 1: `ESC rmin` of the last log line; code 2: levels[-1].boundary.rmin_esc of the json), their difference.
"""
import json
import os
import re
import sys

raw = sys.argv[1]
runs = [("c1_hD_C0.2", "runs", "hD_C0.2_e-1_rc0.02.json"), ("c1_hD_C0.3", "runs", "hD_C0.3_e-1_rc0.02.json"),
        ("c1_hC_C0.2", "runs", "hC_C0.2_e-1_rc0.02.json"), ("c1_hC_C0.3", "runs", "hC_C0.3_e-1_rc0.02.json"),
        ("c2_hD_C0.2", "runs2", "sc_hD_C0.2_e-1.json"), ("c2_hD_C0.3", "runs2", "sc_hD_C0.3_e-1.json"),
        ("c2_hC_C0.2", "runs2", "sc_hC_C0.2_e-1.json"), ("c2_hC_C0.3", "runs2", "sc_hC_C0.3_e-1.json")]

print("| step | h | n | x+ first | x+ last | least r on dump | index | x+ at least r | run's r_min | difference |")
print("|---|---|---|---|---|---|---|---|---|---|")
for name, sub, fn in runs:
    d = json.load(open(os.path.join(raw, sub, fn), encoding="utf-8"))
    dm = d["dump"]
    r = dm["r"]
    n = len(r)
    i = min(range(n), key=lambda k: r[k])
    xp = lambda k: dm["xp0"] + k * dm["dxp"]
    if name.startswith("c1_"):
        last = [l for l in open(os.path.join(raw, "logs", name + ".log"), encoding="utf-8").read().splitlines() if l.strip()][-1]
        rmin = float(re.search(r"ESC rmin (\S+?);", last).group(1))
    else:
        rmin = d["levels"][-1]["boundary"]["rmin_esc"]
    print("| %s | %g | %d | %.7f | %.7f | %.15g | %d | %.7f | %.15g | %.3g |" % (
        name, dm["dxp"], n, xp(0), xp(n - 1), r[i], i, xp(i), rmin, abs(r[i] - rmin)))
