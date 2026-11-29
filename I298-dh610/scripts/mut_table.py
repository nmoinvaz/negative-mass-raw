#!/usr/bin/env python3
"""Reads the mutation logs of a directory (NAME.an.log, NAME.pl.log from mutlane.sh): the checks that fail under each mutation (analysis and planted together), the baseline (`base`), and
prints a markdown table and the MUTATIONS dict of the driver (name -> failing checks). usage: mut_table.py DIR [--dict]"""
import os
import re
import sys

d = sys.argv[1]
names = sorted({f.rsplit(".", 2)[0] for f in os.listdir(d) if f.endswith(".an.log") or f.endswith(".pl.log")})


def fails(path):
    if not os.path.exists(path):
        return None
    return [m.group(1) for ln in open(path) for m in [re.match(r"\[FAIL\] ([^:]+):", ln)] if m]


rows, parts, base = {}, {}, None
for n in names:
    a, p = fails(f"{d}/{n}.an.log"), fails(f"{d}/{n}.pl.log")
    if a is None or p is None:
        print(f"# {n}: missing log(s)", file=sys.stderr)
        continue
    rows[n] = a + p
    parts[n] = (a, p)
base = rows.get("base", [])
if "--dict" in sys.argv:
    print("MUTATIONS = {")
    for n in sorted(rows):
        if n != "base":
            print(f'    "{n}": dict(analyze={sorted(parts[n][0])}, planted={sorted(parts[n][1])}),')
    print("}")
else:
    print(f"baseline (no mutation): {', '.join(base) if base else 'none'}\n")
    print("| mutation | checks that fail beyond the baseline | checks that stop failing |\n|---|---|---|")
    for n in sorted(rows):
        if n == "base":
            continue
        new = [c for c in rows[n] if c not in base]
        gone = [c for c in base if c not in rows[n]]
        print(f"| `{n}` | {', '.join(new) if new else 'none'} | {', '.join(gone) if gone else 'none'} |")
