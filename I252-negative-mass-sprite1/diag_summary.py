#!/usr/bin/env python3
"""Summaries of the diagnostics D1 (seeds 101 ... 1100) and D2 (delta 3e-2 ... 1) from their CELL lines.
usage: diag_summary.py d1 LOG ... | d2 LOG ..."""
import re, sys, collections
pat = re.compile(r"(\w+)=(\[[^\]]*\]|\S+)")
mode, logs = sys.argv[1], sys.argv[2:]
cells = []
for p in logs:
    for line in open(p):
        j = line.find("CELL series=")
        if j >= 0:
            cells.append(dict(pat.findall(line[j + 5:])))
SER = ["W1p", "W1d", "W2p", "W2d", "W3p", "W3d", "E1", "E2", "E3", "N0"]
if mode == "d1":
    print("# D1: per (series, lane): over the gated columns, resolved, wrong, distinct wrong seeds, columns breaking 100 wrong <= resolved")
    for s in SER:
        for lane in ("F64", "Dd", "Qd"):
            g = [c for c in cells if c["series"] == s and c["lane"] == lane and c["gated"] == "1"]
            if not g:
                continue
            n = int(g[0]["seeds"].split("..")[1]) - int(g[0]["seeds"].split("..")[0]) + 1
            rs = sum(int(c["resolved"]) for c in g); wr = sum(int(c["wrong"]) for c in g)
            u = set(x for c in g for x in eval(c["wrong_seeds"]))
            br = [c["col"] for c in g if int(c["wrong"]) * 100 > int(c["resolved"])]
            worst = max(g, key=lambda c: int(c["wrong"]))
            print(f"{s:3} {lane:3} seeds {n}/cell cols {len(g)} resolved {rs:5} wrong {wr:3} distinct wrong seeds {len(u):3} max wrong in a cell {worst['wrong']:>2} ({worst['col']}) breaking {br}")
else:
    print("# D2: delta, unresolved/right/wrong/none per cell (100 seeds)")
    for s in SER:
        for lane in ("F64", "Dd", "Qd"):
            row = [c for c in cells if c["series"] == s and c["lane"] == lane]
            row.sort(key=lambda c: float(c["delta"]))
            print(f"{s:3} {lane:3} " + " | ".join(f"{c['col']}: {c['unresolved']}/{c['right']}/{c['wrong']}/{c['none']}" for c in row))
