#!/usr/bin/env python3
"""log2json.py LOG OUT.json: the Omega's printed by `order10.py grid` in LOG (a development run of one grid), as {"G1": ev, "G2": ev} for the parts that read saved grids
(the one grid stands for both; the slopes are set to -4 pi). Reads the lines '    OmegaI = VALUE' and the '  N=... dps=D ...' line."""
import json, re, sys
import mpmath as mp
mp.mp.dps = 900
ev = {}
for line in open(sys.argv[1]):
    m = re.match(r"\s+Omega(\d+) = (\S+)$", line)
    if m:
        ev[f"Om{m.group(1)}"] = m.group(2)
    m = re.match(r"\s+\|G(\d+)\| at the root / \|slope\| = (\S+)$", line)
    if m:
        ev[f"resid{m.group(1)}"] = m.group(2)
        ev[f"slope{m.group(1)}"] = mp.nstr(-4 * mp.pi, 880)          # development: the slope is taken as -4 pi (the grid's own slopes are printed as digits only)
    m = re.match(r"\s+(N=\d+ w=\S+ V=\d+ dps=\d+ panels=\d+)", line)
    if m:
        ev["grid"] = m.group(1)
json.dump({"G1": ev, "G2": ev}, open(sys.argv[2], "w"), indent=1)
print(sorted(ev))
