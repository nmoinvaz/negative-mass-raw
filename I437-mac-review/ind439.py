#!/usr/bin/env python3
"""IND439 (coordinator): #439's contribution tables summed independently, Fractions only. Usage: ind439.py <I439-mac> [--mutate=sum_off]"""
import csv, sys
from fractions import Fraction as F
d = sys.argv[1]; mut = "--mutate=sum_off" in sys.argv
T = F(-413696)
bad = []
for name, col in (("contrib_A.csv", "a"), ("contrib_B.csv", None)):
    rows = list(csv.DictReader(open(f"{d}/{name}")))
    c = col or next(k for k in rows[0] if k.strip().lower() in ("b", "b_n", "contrib", "contribution"))
    vals = [F(r[c]) for r in rows]
    if mut and name == "contrib_A.csv":
        vals[0] += 1
    s = sum(vals)
    den = all(10 % v.denominator == 0 for v in vals)
    n101 = [v for v in vals if v.numerator % 101 == 0]
    sh = [r for r, v in zip(rows, vals) if "share" in r and F(r["share"]) != v / T]
    ok = s == T and den and not n101 and not sh
    print(f"[{'pass' if ok else 'FAIL'}] {name}: {len(vals)} rows, column {c!r}; sum {s} (target {T}); denominators divide 10: {den}; "
          f"numerators divisible by 101: {len(n101)}; shares unequal to a/T: {len(sh)}")
    bad += [] if ok else [name]
print(f"failed {bad}")
sys.exit(1 if bad else 0)
