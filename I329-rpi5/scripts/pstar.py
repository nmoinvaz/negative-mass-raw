#!/usr/bin/env python3
"""p* of a binary128 bisection folder (the midpoint of its final bracket), 20 digits. Usage: pstar.py runs/D6F"""
import json, sys
from decimal import Decimal, getcontext
getcontext().prec = 40
b = json.load(open(sys.argv[1] + "/bisect.json"))
print(f"{(Decimal(b['lo']) + Decimal(b['hi'])) / 2:.25e}")
