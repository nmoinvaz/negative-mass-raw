#!/usr/bin/env python3
"""#493: the stored bisection points that the laptop's bisections may reuse: those of #228 and #326 (dh610) farther than MARGIN from
that bisection's p*_h, where a fate cannot depend on the machine (#451 and cross_machine_fate.py found offsets of 1e-12 to 1e-11).
Run from this folder: python3 make_resume493.py (writes resume/<D6_B_h>.jsonl and prints the counts)."""
import json
import os

MARGIN = 1e-9
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = [("I228-dh610", "D6_B0.04_h0.0025"), ("I228-dh610", "D6_B0.04_h0.00125"), ("I228-dh610", "D6_B0.07_h0.00125"), ("I326-dh610", "D6_B0.2_h0.0025")]
for root, name in SRC:
    d = os.path.join(HERE, "..", root, "runs", "bisect", name)
    ps = json.load(open(os.path.join(d, "summary.json")))["pstar"]
    pts = [json.loads(x) for x in open(os.path.join(d, "points.jsonl"))]
    keep = [p for p in pts if p.get("phase") == "bisect" and abs(p["A"] - ps) > MARGIN]
    with open(os.path.join(HERE, "resume", name + ".jsonl"), "w") as f:
        for p in keep:
            f.write(json.dumps(p) + "\n")
    near = [p for p in pts if p.get("phase") == "bisect" and abs(p["A"] - ps) <= MARGIN]
    print(f"{root}/{name}: p*_h {ps!r}; {len(keep)} points kept (|A - p*_h| > {MARGIN:g}), {len(near)} dropped; nearest kept {min(abs(p['A'] - ps) for p in keep):.2e}")
