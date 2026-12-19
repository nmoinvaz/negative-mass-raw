#!/usr/bin/env python3
"""Largest relative and absolute root difference per row pair, using cmp_scans.read (rows with equal root counts only).
    python maxdiff.py STORED RERUN"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i56/phase2/radial"))
import cmp_scans as C
a, _ = C.read(sys.argv[1]); b, _ = C.read(sys.argv[2])
worst = (0.0, None); worst_abs = (0.0, None); nroots = 0
for k in a:
    if k in b and len(a[k]) == len(b[k]):
        for (x, _, _), (y, _, _) in zip(a[k], b[k]):
            nroots += 1
            r = abs(x - y) / abs(y) if y else 0.0
            if r > worst[0]: worst = (r, (k, x, y))
            if abs(x - y) > worst_abs[0]: worst_abs = (abs(x - y), (k, x, y))
print(f"{os.path.basename(sys.argv[1])}: {len(a)} rows, {nroots} roots compared, max rel diff {worst[0]:.2e} {worst[1]}, max abs diff {worst_abs[0]:.2e}")
