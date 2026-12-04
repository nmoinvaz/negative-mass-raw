#!/usr/bin/env python3
"""#539: the nine boxes common to run 0 (runs/real539_none.json, before mom took a complex q) and run 2 (runs/real539y_none.json, after it) hold
the same M, obs_c, dN and wind.  Exits 1 if any differs.  Mutation --mutate=perturb adds 1e-12 to one M and must fail."""
import json, sys, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
a = json.load(open("runs/real539_none.json"))["boxes"]
b = {x["spec"]: x for x in json.load(open("runs/real539y_none.json"))["boxes"]}
if "--mutate=perturb" in sys.argv:
    a[0]["M"] = [a[0]["M"][0] + 1e-12, a[0]["M"][1]] if isinstance(a[0]["M"], list) else a[0]["M"] + 1e-12
worst, bad = 0.0, []
for x in a:
    y = b.get(x["spec"])
    if y is None:
        bad.append((x["spec"], "missing")); continue
    for k in ("M", "obs_c", "dN", "wind"):
        u, v = x[k], y[k]
        d = max(abs(p - q) for p, q in zip(u, v)) if isinstance(u, list) else abs(u - v)
        worst = max(worst, d)
        if d > 0: bad.append((x["spec"], k, d))
ok = not bad
print(("PASS" if ok else "FAIL") + f"  repro: {len(a)} boxes of run 0 against run 2, max |difference| over M, obs_c, dN, wind {worst:.1e} (bar 0)" + (f"; {bad[:3]}" if bad else ""))
sys.exit(0 if ok else 1)
