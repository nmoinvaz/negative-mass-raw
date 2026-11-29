#!/usr/bin/env python3
"""dev scaffold 5 (#428): where does the Ser precision tracker over-claim? coefficient of the leading O+ term versus K."""
import sys, os, runpy
sys.argv = [sys.argv[0], "--no-controls"]
HERE = os.path.expanduser("~/Source/negative-mass-i428/notes/warp")
sys.path.insert(0, HERE)
g = runpy.run_path(os.path.join(HERE, "conical_closure_eta0_ind2.py"), run_name="ind2")
run_fam, coef, R_ = g["run_fam"], g["coef"], g["R_"]
for fam, gv, Ks in (("pm1", R_(2), range(2, 10)), ("even", None, range(2, 15, 2))):
    for name in ("Om", "Op", "h", "Delta", "sq", "S11"):
        row = []
        for K in Ks:
            try:
                r = run_fam(fam, gv, K)
            except AssertionError as ex:
                row.append((K, "assert")); continue
            S = r[name]
            lo = {"Om": r["Om"].val, "Op": r["Op"].val}.get(name, S.val)
            row.append((K, S.prec, str(coef(S, lo)) if S.prec > lo else None))
        print(fam, name, row)
