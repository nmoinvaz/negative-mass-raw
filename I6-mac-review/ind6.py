#!/usr/bin/env python3
"""ind6: own parse of #6's scans and kappa tables (criteria in README.md beside this file).

    python3 ind6.py scans|kappa [--mutate=flip|shift]

Imports nothing from the repository. Exit 1 when a check fails.
"""
import csv
import os
import sys

MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "I6-mac", "data")
CASES = [(a, l) for a in ("1.10", "1.20", "1.30") for l in (2, 3)]
RESULTS = []


def check(name, ok, detail):
    RESULTS.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}", flush=True)


def rows(name):
    return list(csv.DictReader(open(os.path.join(DATA, name))))


if sys.argv[1] == "scans":
    ok = True
    for i, (a, l) in enumerate(CASES):
        r = rows(f"scan_a{a}_l{l}.csv")
        g = [float(x["gamma"]) for x in r]
        D = [float(x["D"]) for x in r]
        if MUT == "flip" and i == 0:
            D[50] = -D[50]
        sc = sum(1 for p, q in zip(D, D[1:]) if p * q < 0)
        good = len(D) == 100 and max(D) < 0 and sc == 0
        ok &= good
        print(f"  a0 {a} l {l}: {len(D)} points, gamma {g[0]:.1e} to {g[-1]:.1f}, max D {max(D):+.2e}, |D| at the largest gamma {abs(D[-1]):.1e}, sign changes {sc} {'ok' if good else 'OFF'}")
    check("K1", ok, "six scans: 100 points, D < 0 throughout, no sign change")
elif sys.argv[1] == "kappa":
    neg, mins = {}, []
    for a, l in CASES:
        r = rows(f"kappa_a{a}_l{l}.csv")
        dc = [float(x["kappa_eff_minus_kappa_c"]) for x in r]
        de = [float(x["kappa_eff_minus_kappa_ext"]) - (1e-6 if MUT == "shift" else 0.0) for x in r]
        neg[(a, l)] = sum(1 for x in dc if x < 0)
        mins.append(min(de))
        print(f"  a0 {a} l {l}: {len(r)} gamma; kappa_eff - kappa_c < 0 at {neg[(a, l)]}; min kappa_eff - kappa_ext {min(de):.3e}")
    want = {k: (9 if k == ("1.30", 2) else 0) for k in neg}
    m = min(mins)
    check("K2", neg == want and f"{m:.1e}" == "4.5e-07", f"negative counts {neg} (want 9 at a0 1.30, l 2 only); min kappa_eff - kappa_ext {m:.3e} (rounds to {m:.1e}; want 4.5e-07)")
bad = [n for n, ok in RESULTS if not ok]
print(f"\n{len(RESULTS)} criteria, {len(RESULTS) - len(bad)} pass; failed: {bad}; mutation {MUT}", flush=True)
sys.exit(1 if bad else 0)
