#!/usr/bin/env python3
"""theta_0 at the same point and ds under several floors (dev_06_theta.jsonl, arcdiag=2): prints the ratios to the default floor."""
import json
import statistics
import sys

f = sys.argv[1] if len(sys.argv) > 1 else "dev_06_theta.jsonl"
rows = [json.loads(l) for l in open(f) if l.startswith('{"cmd":"arc_theta_floors"')]
floors = [x["floor"] for x in rows[0]["floors"]]
print(f"{len(rows)} steps, alpha_c {rows[0]['alpha_c']:.4f} to {rows[-1]['alpha_c']:.4f}")
print(f"{'floor':>8s} {'median theta0':>13s} {'median ratio':>12s} {'min ratio':>9s} {'max ratio':>9s} {'ratio>1':>8s} {'conv':>6s} {'median iters':>12s}")
bad = 0
for j, fl in enumerate(floors):
    th = [r["floors"][j]["theta0"] for r in rows]
    ratio = [r["floors"][j]["theta0"] / r["floors"][0]["theta0"] for r in rows if r["floors"][0]["converged"] and r["floors"][j]["converged"] and r["floors"][0]["theta0"] > 0]
    conv = sum(r["floors"][j]["converged"] for r in rows)
    it = [r["floors"][j]["iters"] for r in rows]
    print(f"{fl:8.0e} {statistics.median(th):13.4f} {statistics.median(ratio):12.3f} {min(ratio):9.3f} {max(ratio):9.3f} {sum(1 for x in ratio if x > 1):4d}/{len(ratio):<3d} {conv:3d}/{len(rows):<2d} {statistics.median(it):12.1f}")
    if fl == 1e-1:
        verdict = statistics.median(ratio) >= 1.2 and all(x > 1 for x in ratio)
        print(f"A5 (floor 1e-1: ratio > 1 at every step and median >= 1.2): {'holds' if verdict else 'FAILS'}")
        bad = 0 if verdict else 1
sys.exit(bad)
