"""tab536.py: copies the values of I536-win\\points\\*.json into markdown tables (no differences, no verdicts).

Usage: python -I -X utf8 tab536.py <I536-win folder>
Prints one row per (step, speed): s from Lanczos, s from the dense solver where it ran, as stored.
"""
import glob
import json
import os
import sys

raw = sys.argv[1]
files = sorted(glob.glob(os.path.join(raw, "points", "p_*.json")),
               key=lambda p: (json.load(open(p))["sigma"], json.load(open(p))["m"], json.load(open(p))["nth"],
                              json.load(open(p))["mutation"] or ""))
print("| sigma R | m | sign | nth | n | mutation | v/vc | s (Lanczos) | s (dense) |")
print("|---|---|---|---|---|---|---|---|---|")
for p in files:
    d = json.load(open(p))
    for v, s, dense in d["rows"]:
        print("| %g | %g | %+d | %d | %d | %s | %g | %.12f | %s |" % (
            d["sigma"], d["m"], d["sign"], d["nth"], d["n"], d["mutation"] or "-", v, s,
            "%.12f" % dense if dense is not None else "-"))
print()
print("Files: " + ", ".join(os.path.basename(p) for p in files))
