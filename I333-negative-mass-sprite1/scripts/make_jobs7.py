#!/usr/bin/env python3
"""make_jobs7.py OUT_REC OUT_REP [H...]: job files, one line "B XC W H LO HI" per (point, h). The route is ROUTE.json's. The bracket of each point is the first sign change of the fate over A = 1e-4 * 2^k at that h
(settled_mass_route.bracket_scan, #283's). The reproduction point (#305's X2 at h = 0.005) takes the bracket of #305's stored run (its first two amplitudes)."""
import json, os, sys, time
HERE = os.path.expanduser("~/w333/notes/wormhole_evolution")
sys.path.insert(0, HERE)
import settled_mass_route7 as s7
s7.setup("~/raw333/r", "~/out333/raw/I333-negative-mass-sprite1")
r, s5 = s7.r, s7.s5
out_rec, out_rep = sys.argv[1], sys.argv[2]
hs = [float(x) for x in sys.argv[3:]] or [0.005, 0.01]
rt = json.load(open(s7.ROUTEF))
lines = []
for h in hs:
    for nm, B in zip(s7.NEWNAMES, rt["B"]):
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
