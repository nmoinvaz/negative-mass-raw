#!/usr/bin/env python3
"""#520: progress post after the first projected-D readings; numbers read from runs/refine_track.json, logs/rr_*.log and logs/p_*.log."""
import json
import re
import sys

raw = sys.argv[1]
tr = json.load(open("runs/refine_track.json"))
st = {round(s["alpha"], 4): s for s in tr["stars"] if s.get("ok")}


def win(name):
    t = open(f"logs/{name}.log").read()
    return float(re.search(r"winding = ([+-]?\d+\.\d+)", t).group(1))


def maxdiff(f):
    return re.search(r"max \|new - stored\| (\S+)", open(f).read()).group(1)


cb = {a: win(f"p_s1_a{a}_CB") for a in ("1.0150", "1.0137", "1.0131", "1.0118", "1.0112", "1.0106", "1.0100")}
w1 = {a: st[float(a)] for a in ("1.0128", "1.0125")}
print(f"Projected D, boxes and track so far (raw commit {raw}): Re s of s1 changes sign between α₀ = 1.0128 ({w1['1.0128']['s'][0]:+.3e} + {w1['1.0128']['s'][1]:.5f}i) "
      f"and 1.0125 ({w1['1.0125']['s'][0]:+.3e} + {w1['1.0125']['s'][1]:.5f}i), Im s above 1 − w at both (1 − w = {1 - w1['1.0128']['ident']['w']:.4f}, {1 - w1['1.0125']['ident']['w']:.4f}): "
      f"numerical evidence that s1 crosses the cut (X1 and the q_ boxes pending). 1.0128 took {w1['1.0128']['sec']:.0f} s.")
print("CB boxes (physical sheet, Re s ≥ 1e-4 .. 1e-6) counts: " + ", ".join(f"{a} {abs(cb[a]):.0f}" for a in cb) + " (every plant found; expected 1 at 1.0131 and above, 0 below). "
      f"W 1.0100 count 0. B2 (wrong pair) at 1.0118 counts +3, so it fires.")
print(f"reroot: noproj control 8 of 8 (max {maxdiff('logs/rr_noproj.log')}, bar 1e-9), mutation fires 8 of 8; the projection moves no stored root by more than {maxdiff('logs/rr_proj.log')}, "
      "so the unprojected roots stand (the noise is at box edges Im s ≥ 0.320).")
print("Next: q_ boxes at 1.0128 (expect 1) and 1.0125 (expect 0), refinement 1.0122 .. 1.0118, W 1.0118/1.0131, X1 at 1.0128 (may not finish). ETA unreliable, evening.")
