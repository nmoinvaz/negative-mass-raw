#!/usr/bin/env python3
"""Bracket of the binary128 bisection: #40's float64 midpoint +- B (exact decimals). Usage: bracket.py D [B]   prints "lo hi"."""
import json, os, sys
from decimal import Decimal, getcontext
getcontext().prec = 40
D = int(sys.argv[1]); B = Decimal(sys.argv[2] if len(sys.argv) > 2 else "1e-10")
f = {5: "D5_S_h0.00176777", 6: "D6_S_h0.00125"}[D]
s = json.load(open(os.path.expanduser(f"~/Source/negative-mass-raw/I40-dh610/runs/{f}/summary.json")))
mid = (Decimal(repr(s["lo"])) + Decimal(repr(s["hi"]))) / 2
print(f"{mid - B:.25e} {mid + B:.25e}")
