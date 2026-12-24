#!/usr/bin/env python3
"""make_jobs_rn7.py RECRUNS OUT: the job file of the second roundoff realization: the three members at h = 0.005 with the bracket (0.98 p*_h, 1.02 p*_h) around the record's p*_h, so the bisection takes
another path to the same p*_h (as #305's, #313's and #342's)."""
import json, os, sys
sys.path.insert(0, os.path.expanduser("~/w333/notes/wormhole_evolution"))
import settled_mass_route7 as s7
s7.setup("~/raw333/r", "~/out333/raw/I333-negative-mass-sprite1")
r = s7.r
root, out = sys.argv[1], sys.argv[2]
rt = json.load(open(s7.ROUTEF))
lines = []
for nm, B in zip(s7.NEWNAMES, rt["B"]):
    spec = (B, rt["xc"], rt["w"])
    ps = json.load(open(os.path.join(root, r.tag_of("G", spec), "h0.005", "pstar", "summary.json")))["ps"]
    lines.append(f"{spec[0]:g} {spec[1]:g} {spec[2]:g} 0.005 {0.98 * ps!r} {1.02 * ps!r}")
open(out, "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
