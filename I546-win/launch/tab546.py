"""tab546.py: r_min and its bias per case and h, copied from each run's last log line and checked against its JSON.

Usage: python -I -X utf8 tab546.py <I546-win folder>
Prints one markdown table. A line starting 'MISMATCH' is printed when a log line and its JSON disagree on r_min (10
digits), on rel (3 digits), or on the target; none is expected. The last column is the
difference of the two rel columns in percentage points (arithmetic only, no reading).
"""
import json
import os
import re
import sys

raw = sys.argv[1]
pat = re.compile(r"runB (\S+) h (\S+): 2 M1 (\S+), rmin (\S+) \(rel (\S+)\) at x\+ (\S+), x_c (\S+), depth (\d+); (\d+) s")
CASES = [("0.00107", "0.0028"), ("0.00107", "0.0056"), ("0.00107", "0.0112"),
         ("0.00182", "0.0056"), ("0.00182", "0.0112"), ("0.00182", "0.0224")]
COARSE, FINE = "0.000078125", "0.0000390625"
bad = []


def read(t2, wd, h):
    name = "B_%s_%s_h%s" % (t2, wd, h)
    lines = [l for l in open(os.path.join(raw, "logs", "runs_%s.log" % name), encoding="utf-8", errors="replace")
             .read().splitlines() if l.strip()]
    m = pat.match(lines[-1])
    j = json.load(open(os.path.join(raw, "runs", name + ".json"), encoding="utf-8"))
    if not m:
        bad.append("MISMATCH: no match in the last line of %s" % name)
        return None
    if "%.10f" % j["rmin"] != m.group(4):
        bad.append("MISMATCH: %s rmin %.10f vs log %s" % (name, j["rmin"], m.group(4)))
    if "%+.3e" % (j["rmin"] / j["target"] - 1) != m.group(5):
        bad.append("MISMATCH: %s rel %+.3e vs log %s" % (name, j["rmin"] / j["target"] - 1, m.group(5)))
    if "%.10f" % j["target"] != m.group(3):
        bad.append("MISMATCH: %s target %.10f vs log %s" % (name, j["target"], m.group(3)))
    return dict(rmin=j["rmin"], rel=j["rmin"] / j["target"] - 1, xp=m.group(6))


print("| 2 M1 | wd | h | r_min | bias | x+ at r_min | h | r_min | bias | x+ at r_min | fine - coarse (pp) |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for t2, wd in CASES:
    c, f = read(t2, wd, COARSE), read(t2, wd, FINE)
    print("| %s | %s | %s | %.10f | %+.2f %% | %s | %s | %.10f | %+.2f %% | %s | %+.2f |" % (
        t2, wd, COARSE, c["rmin"], 100 * c["rel"], c["xp"], FINE, f["rmin"], 100 * f["rel"], f["xp"],
        100 * (f["rel"] - c["rel"])))
print()
print("\n".join(bad) if bad else "Log lines and JSON agree on target, r_min and bias for all 12 runs.")
