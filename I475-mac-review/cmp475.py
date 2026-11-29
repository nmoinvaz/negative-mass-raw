#!/usr/bin/env python3
"""CMP-IND (coordinator): #475's committed forms against #378's table_270.json, exact in sympy. Usage: cmp475.py <raw> [--mutate=one_off]"""
import json, sys
import sympy as sp
raw = sys.argv[1]; mut = "--mutate=one_off" in sys.argv
F = json.load(open(f"{raw}/I475-mac/real/forms_all124.json"))
T = json.load(open(f"{raw}/I378-mac/table_270.json"))
pi, z3, z5, z53 = sp.symbols("pi_ z3 z5 z53")
basis = [pi**9, pi**3 * z3**2, pi * z3 * z5, pi * z53]
bad, nz, ab = [], 0, 0
for i, (k, v) in enumerate(F.items()):
    a = [sp.Rational(x) for x in v["A"]]
    if mut and i == 0:
        a[2] += sp.Rational(1, 1000)
    if v.get("B") is not None:
        ab += 1
        if [sp.Rational(x) for x in v["B"]] != [sp.Rational(x) for x in v["A"]]:
            bad.append((k, "B != A"))
    t = sp.sympify(T[k], locals={"pi_": pi, "z3": z3, "z5": z5, "z53": z53})
    d = sp.expand(t - sum(c * b for c, b in zip(a, basis)))
    if d != 0:
        bad.append((k, str(d)[:80]))
    nz += a[3] != 0
ok = not bad and len(F) == 124 and nz == 98
print(f"[{'pass' if ok else 'FAIL'}] CMP-IND: {len(F)} keys, {len(F) - len(bad)} equal exactly, route B present for {ab} (equal to A where present), nonzero zeta(5,3) coefficient in {nz} (target 98)")
for b in bad[:5]:
    print("   differs:", b)
sys.exit(0 if ok else 1)
