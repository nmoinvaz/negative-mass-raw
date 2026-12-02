#!/usr/bin/env python3
"""#520: the progress post of part 6, every number read from runs/ and logs/ (no numpy).  python3 scripts/post_part6.py > body.md"""
import json
import os
import re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ft = {round(s["alpha"], 4): s for s in json.load(open(f"{R}/runs/refine_track.json"))["stars"] if s.get("ok")}


def row(al):
    s = complex(*ft[al]["s"])
    w = ft[al]["ident"]["w"]
    return s, s.imag / (1 - w)


def count(name):
    t = open(f"{R}/logs/{name}.log").read()
    m = re.search(r"RESULT .*winding = ([+-][0-9.]+)", t)
    return abs(round(float(m.group(1)))) if m else None


spread = max(float(x) for x in re.findall(r"spread over the 8 ([0-9.e+-]+)", open(f"{R}/logs/refine_track.log").read()))
s1, o1 = row(1.0128)
s2, o2 = row(1.0125)
print(f"Refinement done: s1 followed 1.0131 to 1.0118 in steps of 0.0003 with the projected ray D (6 stars, F7 spread at most {spread:.1e}, bar 1e-8).")
print(f"Re s changes sign between alpha_0 = 1.0128 (Re s {s1.real:+.3e}, Im s/(1 - w) {o1:.4f}) and 1.0125 ({s2.real:+.3e}, {o2:.4f}): on the cut, above the branch height.")
print(f"CB box counts on the physical sheet: 1.0128 {count('q_s1_a1.0128_CB')} (expected 1), 1.0125 {count('q_s1_a1.0125_CB')} (expected 0, left edge Re s = 1e-4; zeros with 0 < Re s < 1e-4 are not excluded).")
print("Running: X1 (old D) at 1.0128, limit 4 h; queued: CB boxes 1.0122 and 1.0119, `report`, `kmin`.")
print("Raw: nmoinvaz/negative-mass-raw I520-rpi5, commit fd60fc37.")
