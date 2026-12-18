#!/usr/bin/env python3
"""Post hoc identity check on the planted bisections at dx = 1e-4 (written after the planted p* check missed by 3 %).

A proportional ghost (centre 3, width 1) with amplitude B evolves like one normal field of amplitude
p' = sqrt(p^2 + eps_G B^2). For each planted bisection file, the two evaluations that bracket its final p* (the nearest
collapse above and the nearest dispersal below, or the reverse) are rerun as B = 0 at p'. Pass: status equal, steps
equal, |t - t0| <= 1e-9, |peak - peak0| <= 1e-9, for every pair. `--mutate=wrongmap` uses p'^2 = p^2 - eps_G B^2 (the
wrong sign) and must fail. Shares the evolution code with the planted check (admix.run), so it tests the ghost sector
against the normal sector of the same code, not the code against another one.

    python3 same_pprime_planted.py [--dx=1e-4] [--Lg=0.0125] [--dir=RAW/planted/dx1e-4] [--mutate=wrongmap] [--out=FILE]
"""
import glob
import json
import math
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i45/notes/ghost_admixture"))
import admix  # noqa: E402

o = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
dx, Lg = float(o.get("dx", 1e-4)), float(o.get("Lg", 0.0125))
d = o.get("dir", os.path.expanduser("~/Source/negative-mass-raw/I45-rpi5/planted/dx1e-4"))
mut = o.get("mutate", "none")
TOL = 1e-9
base = dict(n=2, dx=dx, Lg=Lg, rg=3.0, dg=1.0, disp_tmin=7.0)
coll = lambda s: s in (1, 2)
out = open(o["out"], "w") if "out" in o else None
bad = 0
total = 0
skipped = 0
for f in sorted(glob.glob(os.path.join(d, "planted_*_dx0.0001_none.jsonl"))):
    name = os.path.basename(f).split("_dx")[0].replace("planted_", "")
    if name == "B0":
        continue
    eg = -1.0 if name.startswith("hyperbola") else 1.0
    ev = [json.loads(x) for x in open(f) if x.strip()]
    ev = [e for e in ev if e.get("kind") == "eval" and e["stage"] == "bisect"]
    # final bracket: the largest dispersal p below the smallest collapse p above it, among the last evaluations
    cl = sorted(e["p"] for e in ev if coll(e["status"]))
    di = sorted(e["p"] for e in ev if not coll(e["status"]))
    last = ev[-1]["p"]
    # pair: nearest opposite-class points around the final p
    below = [e for e in ev if e["p"] <= last]
    above = [e for e in ev if e["p"] > last]
    pair = []
    if below:
        pair.append(max(below, key=lambda e: e["p"]))
    if above:
        pair.append(min(above, key=lambda e: e["p"]))
    for e in pair:
        B = e["B"]
        q = e["p"] ** 2 + (-eg if mut == "wrongmap" else eg) * B ** 2
        if q <= 0.0:   # the wrong map has no normal-field amplitude here
            skipped += 1
            print(f"SKIP {name:<14} p={e['p']:.12f}: p'^2 = {q:.6e} <= 0", flush=True)
            continue
        pp = math.sqrt(q)
        r0 = admix.run(pp, 0.0, **base)
        same = (r0["status"] == e["status"] and r0["nsteps"] == e["nsteps"] and abs(r0["t"] - e["t"]) <= TOL
                and abs(r0["peak"] - e["peak"]) <= TOL)
        total += 1
        bad += not same
        line = dict(plant=name, B=B, p=e["p"], pprime=pp, ghost=dict(status=e["status"], t=e["t"], peak=e["peak"], steps=e["nsteps"]),
                    normal=dict(status=r0["status"], t=r0["t"], peak=r0["peak"], steps=r0["nsteps"]), same=bool(same))
        print(f"{'SAME' if same else 'DIFF'} {name:<14} p'={pp:.12f}  ghost: st {e['status']} t {e['t']:.9f} peak {e['peak']:.9f} "
              f"steps {e['nsteps']} | B=0: st {r0['status']} t {r0['t']:.9f} peak {r0['peak']:.9f} steps {r0['nsteps']}", flush=True)
        if out:
            out.write(json.dumps(line) + "\n")
            out.flush()
print(f"{total - bad} of {total} pairs identical" + (f" (mutate={mut})" if mut != "none" else "") + (f", {skipped} skipped" if skipped else ""))
sys.exit(1 if bad else 0)
