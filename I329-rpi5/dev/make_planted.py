#!/usr/bin/env python3
"""Planted dataset for fanalyze: #227's coarse D = 5, 6 raw files copied as the coarse h, and a 'fine' folder whose float64 offsets, stall
offsets (eps) and noise offsets (nrows) are #227's scaled by exactly 4^a_true (a_true = 1.3), the noise run 1.5 times the stall.
Usage: make_planted.py OUT   (OUT/runs/D{5,6}F, runs/f64_D{5,6}, runs/stall/D{5,6}, coarse/runs/stall/D{5,6}).  Expected: a = 1.3 at every
level, H2 and H3 pass, N1/N2 ratios 1.5 x the seed ratio."""
import copy, json, os, shutil, sys
from decimal import Decimal, getcontext
getcontext().prec = 40
SRC = os.path.expanduser("~/Source/negative-mass-raw/I227-rpi5/runs")
OUT = sys.argv[1]; A = 1.3; F = 4.0 ** A; NF = 1.5
for D in (5, 6):
    for d in (f"runs/D{D}F", f"runs/f64_D{D}", f"runs/stall/D{D}", f"coarse/runs/stall/D{D}"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    shutil.copy(f"{SRC}/D{D}F/bisect.json", f"{OUT}/runs/D{D}F/bisect.json")
    b = json.load(open(f"{SRC}/D{D}F/bisect.json")); ps = (Decimal(b["lo"]) + Decimal(b["hi"])) / 2
    for f in sorted(os.listdir(f"{SRC}/f64_D{D}")):
        if f.startswith("f64_bisect_k"):
            r = json.load(open(f"{SRC}/f64_D{D}/{f}"))
            r["pstar"] = float(ps + Decimal(F) * (Decimal(r["pstar"]) - ps))
            if r["stopped"] is not None:   # #227's D5 k3 stopped static through X at width 2.7e-13; the planted record is a resolved one
                r["stopped"] = None; r["lo"] = r["pstar"] - 3e-17; r["hi"] = r["pstar"] + 3e-17
            json.dump(r, open(f"{OUT}/runs/f64_D{D}/{f}", "w"))
    for f in sorted(os.listdir(f"{SRC}/stall/D{D}")):
        if not f.startswith("stall_F_k"):
            continue
        r = json.load(open(f"{SRC}/stall/D{D}/{f}"))
        c = copy.deepcopy(r); c["nrows"] = copy.deepcopy(r["rows"])
        for row in c["nrows"]:
            for tag in ("m", "p"):
                row[tag]["eps"] *= NF
        json.dump(c, open(f"{OUT}/coarse/runs/stall/D{D}/{f}", "w"))
        r["nrows"] = copy.deepcopy(c["nrows"])
        for key in ("rows", "nrows"):
            for row in r[key]:
                for tag in ("m", "p"):
                    row[tag]["eps"] *= F
        json.dump(r, open(f"{OUT}/runs/stall/D{D}/{f}", "w"))
print("planted a =", A, "factor", F)
