"""tab522.py: r_min per h and case, copied from each run's last log line and checked against its JSON.

Usage: python -I -X utf8 tab522.py <I522-win folder>
Prints two markdown tables (runs, diagnostics). A line starting 'MISMATCH' is printed when a log line and its JSON
disagree on r_min (10 digits), on rel (3 digits) or on the target; none is expected.
"""
import json
import os
import re
import sys

raw = sys.argv[1]
pat = re.compile(r"run (mid|small) h (\S+): 2 M1 (\S+), rmin (\S+) \(rel (\S+)\) at x\+ (\S+), x_c (\S+), depth (\d+); (\d+) s")


def last(path):
    lines = [l for l in open(path, encoding="utf-8", errors="replace").read().splitlines() if l.strip()]
    return lines[-1]


def read(logname, jsonpath):
    m = pat.match(last(os.path.join(raw, "logs", logname)))
    if not m:
        return None, "MISMATCH: no match in %s" % logname
    j = json.load(open(jsonpath, encoding="utf-8"))
    warn = []
    if "%.10f" % j["rmin"] != m.group(4):
        warn.append("rmin %.10f vs log %s" % (j["rmin"], m.group(4)))
    if "%+.3e" % (j["rmin"] / j["target"] - 1) != m.group(5):
        warn.append("rel %+.3e vs log %s" % (j["rmin"] / j["target"] - 1, m.group(5)))
    if "%.10f" % j["target"] != m.group(3):
        warn.append("target %.10f vs log %s" % (j["target"], m.group(3)))
    return m, ("MISMATCH: %s (%s)" % ("; ".join(warn), logname)) if warn else None


H = ["0.000625", "0.0003125", "0.00015625", "0.000078125", "0.0000390625"]
bad = []
rows = {}
for case in ("mid", "small"):
    for h in H:
        name = "v_%s_h%s" % (case, h)
        m, w = read("runs_%s.log" % name, os.path.join(raw, "runs", name + ".json"))
        if w:
            bad.append(w)
        rows[(case, h)] = m

print("| h | mid r_min | mid rel | mid x+ | small r_min | small rel | small x+ |")
print("|---|---|---|---|---|---|---|")
for h in H:
    a, b = rows[("mid", h)], rows[("small", h)]
    print("| %s | %s | %s | %s | %s | %s | %s |" % (h, a.group(4), a.group(5), a.group(6), b.group(4), b.group(5), b.group(6)))
print()
print("Planted 2 M1: mid %s, small %s." % (rows[("mid", H[0])].group(3), rows[("small", H[0])].group(3)))
print()
print("| diagnostic (small, h = 0.0003125) | r_min | rel | x+ |")
print("|---|---|---|---|")
base = rows[("small", "0.0003125")]
print("| default run | %s | %s | %s |" % (base.group(4), base.group(5), base.group(6)))
for tag, label in (("XP14", "XP = 14"), ("rcut0.005", "rcut = 0.005")):
    name = "v_small_h0.0003125_%s" % tag
    m, w = read("diag_%s.log" % name, os.path.join(raw, "diag", name + ".json"))
    if w:
        bad.append(w)
    print("| %s | %s | %s | %s |" % (label, m.group(4), m.group(5), m.group(6)))
for w in bad:
    print(w)
