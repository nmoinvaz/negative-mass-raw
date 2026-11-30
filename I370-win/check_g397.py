"""Read-only check of the kit's g397.csv: strip the np.float64(...) wrapper in memory and compare with numpy's logspace and #6's grid."""
import re
import sys

import numpy as np

kit = sys.argv[1]
i6 = sys.argv[2]
vals = []
with open(kit, encoding="utf-8") as f:
    next(f)
    for line in f:
        m = re.match(r"np\.float64\((.+)\),(\d+)\s*$", line)
        assert m, line
        vals.append(float(m.group(1)))
g = np.array(vals)
ref = np.logspace(-3, np.log10(300.0), 397)
print("n", g.size, "bit-for-bit equal to np.logspace(-3, log10(300), 397):", bool(np.array_equal(g, ref)),
      "max rel diff", float(np.max(np.abs(g / ref - 1))))
ref100 = np.logspace(-3, np.log10(300.0), 100)
ref199 = np.logspace(-3, np.log10(300.0), 199)
print("every 4th point equals np.logspace(..., 100):", bool(np.array_equal(g[::4][:100], ref100[:100])), "n", g[::4].size)
print("every 2nd point equals np.logspace(..., 199):", bool(np.array_equal(g[::2], ref199)), "n", g[::2].size)
d = np.loadtxt(i6, delimiter=",", skiprows=1)[:, 0]
print("I6-mac l2 scan grid: n", d.size, "equals logspace 100:", bool(np.array_equal(d, ref100)), "equals g[::4]:",
      bool(np.array_equal(d, g[::4])))
