#!/usr/bin/env python3
"""Finite differences of #512's accepted s1 near 1.0575 (u = 1.0575 - alpha): the numbers behind P11's coefficients (README, planted truth).
Usage: python3 scripts/p11_derivs.py runs/history_down_s1_I512.json"""
import json, sys
st = json.load(open(sys.argv[1]))["stars"]
rows = sorted((s["alpha"], complex(*s["s"])) for s in st if s.get("ok"))[:5]
h = rows[1][0] - rows[0][0]
d1 = [(rows[i + 1][1] - rows[i][1]) / h for i in range(4)]            # d s / d alpha; d/du = - d/d alpha
d2 = [(d1[i + 1] - d1[i]) / h for i in range(3)]
d3 = [(d2[i + 1] - d2[i]) / h for i in range(2)]
print("alpha", [r[0] for r in rows])
print("Im s", [round(r[1].imag, 9) for r in rows])
print("d Im/du  at the midpoints", [round(-x.imag, 4) for x in d1])
print("d2 Im/du2 at the midpoints", [round(x.imag, 2) for x in d2])
print("d3 Im/du3", [round(-x.imag, 0) for x in d3])
print("Re s", [r[1].real for r in rows])
