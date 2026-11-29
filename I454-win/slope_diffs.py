"""slope_diffs.py: the runner's arithmetic on the copied numbers, not the analysis. Reads each static step's log
(logs/static_D<D>.log), takes the interpolated event time at tol 1e-2 per m, and prints the difference per halving of h
against ln 4 / W_exact (W = 1.18197 at D = 4, 2.16486 at D = 6, as declared in README.md). Run from this folder:
python slope_diffs.py"""
import math
import re

W = {4: 1.18197, 6: 2.16486}
for D in (4, 6):
    t = {}
    for line in open("logs/static_D%d.log" % D, encoding="utf-8"):
        m = re.match(r"static m = (\d+) h = \S+: .*tol 1e-2: .*interpolated t = (\S+)", line)
        if m:
            t[int(m.group(1))] = float(m.group(2))
    ref = math.log(4) / W[D]
    print("D = %d: ln 4 / W = %.6f" % (D, ref))
    for m in sorted(t)[:-1]:
        d = t[m + 1] - t[m]
        print("  m %d -> %d: t %.6f -> %.6f, difference %.6f, relative to ln 4 / W %+.3e" % (m, m + 1, t[m], t[m + 1], d, d / ref - 1))
