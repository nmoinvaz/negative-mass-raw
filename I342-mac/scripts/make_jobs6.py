#!/usr/bin/env python3
"""make_jobs6.py OUT_REC OUT_REP: the job files of the runs of record, one line "B XC W H LO HI" per (point, h). The route is the frozen file's (frozen_342.json). The bracket of each point is the first
sign change of the fate over A = 1e-4 * 2^k at that h (settled_mass_route.bracket_scan, #283's), h = 0.005 first (the longest jobs start earliest). The reproduction point (#305's X2 at h = 0.005)
takes the bracket of #305's stored run (its first two amplitudes)."""
import json, os, sys, time
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i342/notes/wormhole_evolution"))
import settled_mass_route6 as s6
r, s5 = s6.r, s6.s5
out_rec, out_rep = sys.argv[1], sys.argv[2]
fz = json.load(open(s6.FROZEN))
rt = fz["route"]
lines = []
for h in (0.005, 0.01):
    for nm, B in zip(s6.NEWNAMES, rt["B"]):
        spec = (B, rt["xc"], rt["w"])
        t0 = time.time()
        lo, hi, rows = r.bracket_scan(spec, h)
        print(f"{nm} {spec} h {h:g}: bracket {lo} {hi} " + str([(x["A"], x["fate"]) for x in rows]) + f" ({time.time() - t0:.0f} s)", flush=True)
        if lo is None:
            raise SystemExit(f"{nm} h {h}: no bracket")
        lines.append(f"{spec[0]:g} {spec[1]:g} {spec[2]:g} {h:g} {lo!r} {hi!r}")
open(out_rec, "w").write("\n".join(lines) + "\n")
spec = s5.REP5[1]
pts = [json.loads(l) for l in open(os.path.join(s5.I305, "runs", r.tag_of("G", spec), "h0.005", "pstar", "points.jsonl"))][:2]
open(out_rep, "w").write(f"{spec[0]:g} {spec[1]:g} {spec[2]:g} 0.005 {pts[0]['A']!r} {pts[1]['A']!r}\n")
print(open(out_rec).read() + open(out_rep).read())
