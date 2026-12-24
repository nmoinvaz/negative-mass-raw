#!/usr/bin/env python3
"""Compare run_02 (the reproduced weak_sweep) with the table of section 6 of notes/warp/singularity_locator_206.md
(default grid, m = 100 ... 1e9, 'right + wrong'). Exits non-zero on any difference. usage: compare_206.py run_02_*.log"""
import re, sys
txt = open(sys.argv[1]).read().split("== ")[1:]
d = {}
for g in txt:
    name = g.split("\n")[0]
    for m in re.finditer(r"(W\d) m\s+(\S+) (\w+): unresolved\s+(\d+) right\s+(\d+) \(alpha covered\s+(\d+)\) wrong\s+(\d+)", g):
        w, mm, l, u, r, ac, wr = m.groups()
        d[(name, w, float(mm), l)] = (int(r), int(wr))
# the table of section 6 as printed there (W1 in quad-double: Unresolved throughout)
ref = {
    ("W1", "F64"): "0+0 1+1 10+2 99+1 99+1 99+1", ("W1", "Dd"): "0+0 0+0 0+0 0+0 45+0 100+0", ("W1", "Qd"): "0+0 0+0 0+0 0+0 0+0 0+0",
    ("W2", "F64"): "0+0 7+0 70+0 100+0 100+0 100+0", ("W2", "Dd"): "0+0 0+0 0+0 95+0 100+0 100+0", ("W2", "Qd"): "0+0 0+0 0+0 1+0 100+0 100+0",
    ("W3", "F64"): "0+1 9+1 55+1 100+0 100+0 100+0", ("W3", "Dd"): "0+0 0+4 37+2 100+0 99+1 99+1", ("W3", "Qd"): "0+0 0+0 16+12 99+1 100+0 100+0",
}
bad = 0
for (w, l), want in ref.items():
    got = " ".join("%d+%d" % d[("default grid", w, c, l)] for c in (100, 300, 1e3, 1e4, 1e6, 1e9))
    if got != want:
        bad += 1
        print("DIFFERS", w, l, "got", got, "want", want)
r = sum(v[0] for k, v in d.items() if k[0] == "default grid"); w = sum(v[1] for k, v in d.items() if k[0] == "default grid")
r1 = sum(v[0] for k, v in d.items() if k[0] == "grid of #191"); w1 = sum(v[1] for k, v in d.items() if k[0] == "grid of #191")
print("default grid: right", r, "wrong", w, "(note: 2340 and 30); grid of #191:", r1, w1, "(note: 2202 and 30)")
if (r, w, r1, w1) != (2340, 30, 2202, 30):
    bad += 1
print("cells compared: 9 rows; differences:", bad)
sys.exit(1 if bad else 0)
