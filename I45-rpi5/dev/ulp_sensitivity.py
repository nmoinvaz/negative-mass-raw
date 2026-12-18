#!/usr/bin/env python3
"""Is the ghost-versus-normal difference in same_pprime_planted.py within rounding sensitivity? (post hoc, criterion fixed here)

same_pprime_planted.py (tolerance 1e-9 on t and peak) matched 1 of 12 pairs at dx = 1e-4; status and step count matched in
all 12. Hypothesis: the bisection pairs lie within 1e-8 or so of p*, where a rounding-size change of the input is amplified
by about 1/delta. Test: for each pair, rerun the B = 0 evolution at p' moved by one unit in the last place, up and down
(numpy.nextafter), with everything else equal. Pass for a pair: status and step count of the ghost run and of both moved
runs agree with the unmoved normal run, and
    |t_ghost - t_normal|    <= 10 max(|t_up - t_normal|, |t_down - t_normal|, 1e-9)
    |peak_ghost - peak_normal| <= 10 max(|peak_up - peak_normal|, |peak_down - peak_normal|, 1e-9).
The control is the same script on same_pprime_wrongmap.jsonl (p' from the wrong sign of B^2): it must fail.

    python3 ulp_sensitivity.py FILE.jsonl [--dx=1e-4] [--Lg=0.0125] [--out=FILE]
"""
import json
import math
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i45/notes/ghost_admixture"))
import admix  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
o = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
dx, Lg = float(o.get("dx", 1e-4)), float(o.get("Lg", 0.0125))
base = dict(n=2, dx=dx, Lg=Lg, rg=3.0, dg=1.0, disp_tmin=7.0)
out = open(o["out"], "w") if "out" in o else None
rows = [json.loads(x) for x in open(args[0]) if x.strip()]
bad = 0
for r in rows:
    pp, g, nm = r["pprime"], r["ghost"], r["normal"]
    up = admix.run(float(np.nextafter(pp, 2.0)), 0.0, **base)
    dn = admix.run(float(np.nextafter(pp, 0.0)), 0.0, **base)
    ok = g["status"] == nm["status"] == up["status"] == dn["status"] and g["steps"] == nm["steps"] == up["nsteps"] == dn["nsteps"]
    dt_g, dp_g = abs(g["t"] - nm["t"]), abs(g["peak"] - nm["peak"])
    dt_m = max(abs(up["t"] - nm["t"]), abs(dn["t"] - nm["t"]), 1e-9)
    dp_m = max(abs(up["peak"] - nm["peak"]), abs(dn["peak"] - nm["peak"]), 1e-9)
    ok = ok and dt_g <= 10 * dt_m and dp_g <= 10 * dp_m
    bad += not ok
    line = dict(plant=r["plant"], pprime=pp, steps=(g["steps"], nm["steps"], up["nsteps"], dn["nsteps"]),
                dt_ghost=dt_g, dt_ulp=dt_m, dpeak_ghost=dp_g, dpeak_ulp=dp_m, ok=bool(ok))
    print(f"{'OK  ' if ok else 'FAIL'} {r['plant']:<14} |dt| ghost {dt_g:.2e} ulp {dt_m:.2e}   |dpeak| ghost {dp_g:.2e} ulp {dp_m:.2e}"
          f"   steps {line['steps']}", flush=True)
    if out:
        out.write(json.dumps(line) + "\n")
        out.flush()
print(f"{len(rows) - bad} of {len(rows)} pairs within 10 x the one-ulp change")
sys.exit(1 if bad else 0)
