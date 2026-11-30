#!/usr/bin/env python3
"""I329: per-bracket offsets p*_float64(k) - p*_binary128 (K = 8 float64 bisections per D), their sign, mean, sd and rms, and the
cross-machine comparison arithmetic.  Usage: per_bracket.py RAW   (RAW = the I329-rpi5 folder)"""
import json, math, os, sys
from decimal import Decimal, getcontext
getcontext().prec = 40
RAW = os.path.abspath(sys.argv[1])
XM = 1.3e-11                               # #451/#493: family G, D = 6, B = 0.04, h = 0.00125, up to
for D in (5, 6):
    b = json.load(open(f"{RAW}/runs/D{D}F/bisect.json"))
    ps = (Decimal(b["lo"]) + Decimal(b["hi"])) / 2
    offs = []
    print(f"D = {D}: p*_binary128 = {ps:.14e} (bracket width {float(Decimal(b['hi']) - Decimal(b['lo'])):.2e})")
    print(f"  {'k':>2} {'p*_float64':>22} {'p*_f64 - p*_b128':>18} {'bracket width':>14}")
    for k in range(8):
        f = json.load(open(f"{RAW}/runs/f64_D{D}/f64_bisect_k{k}.json"))
        o = float(Decimal(repr(f["pstar"])) - ps)
        offs.append(o)
        print(f"  {k:>2} {f['pstar']:>22.15e} {o:>+18.3e} {f['hi'] - f['lo']:>14.2e}")
    n = len(offs); m = sum(offs) / n
    sd = math.sqrt(sum((o - m) ** 2 for o in offs) / (n - 1)); rms = math.sqrt(sum(o * o for o in offs) / n)
    print(f"  mean {m:+.3e}  sd {sd:.3e}  rms {rms:.3e}  min {min(offs):+.3e}  max {max(offs):+.3e}  same sign: {all(o * m > 0 for o in offs)}")
    if D == 6:
        print(f"  cross-machine arithmetic: #451/#493 1.3e-11 / rms = {XM / rms:.1f}; the difference of two independent machines' offsets has rms sqrt(2) rms = "
              f"{math.sqrt(2) * rms:.3e}, and 1.3e-11 / that = {XM / (math.sqrt(2) * rms):.1f}")
