"""Per-step peak memory from I366-win memlog files.

usage: python -I -X utf8 peaks366.py
A step's process tree: launcher pid L (from queue log) and every process whose ppid chain reaches L.
Reports max per-process peak_GiB (PeakWorkingSet) and max tree ws sum, first and last sample times.
"""
import csv
import sys

RAW = r"C:\Users\nathan\Source\negative-mass-raw\I366-win"

# (step, memlog file, launcher pid, start, end)
STEPS = [
    ("n1_l2 #1", "logs/attempt1/memlog.csv", 20716, "2026-11-30T14:16:56", "2026-11-30T14:25:49"),
    ("rep_l2 #1", "logs/attempt1/memlog.csv", 18400, "2026-11-30T14:16:56", "2026-11-30T14:27:36"),
    ("rep_l3 #1", "logs/attempt1/memlog.csv", 21356, "2026-11-30T14:16:56", "2026-11-30T14:27:36"),
    ("n1_l2 #2", "memlog.csv", 20140, "2026-11-30T14:28:23", "2026-11-30T14:29:48"),
    ("rep_l2 #2", "memlog.csv", 25416, "2026-11-30T14:28:23", "2026-11-30T22:28:23"),
    ("rep_l3 #2", "memlog.csv", 17684, "2026-11-30T14:28:23", "2026-11-30T22:28:23"),
    ("n1b_l2", "memlog.csv", 15884, "2026-11-30T14:50:02", "2026-11-30T15:00:05"),
    ("n3b_l2", "memlog.csv", 20404, "2026-11-30T15:00:05", "2026-11-30T15:14:19"),
    ("zoom_l2", "memlog.csv", 20304, "2026-11-30T15:14:19", "2026-11-30T15:23:11"),
    ("h1_l2", "memlog.csv", 4388, "2026-11-30T15:23:11", "2026-11-30T23:23:11"),
    ("s1_l2", "memlog.csv", 24216, "2026-11-30T22:28:52", "2026-12-01T06:28:52"),
    ("s1_l3", "memlog.csv", 20752, "2026-11-30T22:28:52", "2026-12-01T06:28:52"),
]


def load(path):
    rows = []
    with open(f"{RAW}/{path}", newline="", encoding="utf-8") as f:
        r = csv.reader(f)
        next(r)
        for row in r:
            t, free, n, wss, pks = row[:5]
            procs = {}
            for tok in (row[5].split() if len(row) > 5 else []):
                pid, ppid, ws, pk = tok.split(":")
                procs[int(pid)] = (int(ppid), float(ws), float(pk))
            rows.append((t, float(free), procs))
    return rows


def tree(procs, root):
    keep = {root} if root in procs else set()
    changed = True
    while changed:
        changed = False
        for pid, (ppid, _, _) in procs.items():
            if pid not in keep and ppid in keep:
                keep.add(pid)
                changed = True
    return keep


cache = {}
print("step | window | samples | peak_GiB (max per-process peak) | max tree ws GiB | min free GiB in window")
for name, path, root, t0, t1 in STEPS:
    rows = cache.setdefault(path, load(path))
    pk = 0.0
    wsmax = 0.0
    freemin = 1e9
    n = 0
    first = last = None
    for t, free, procs in rows:
        if t < t0 or t > t1:
            continue
        freemin = min(freemin, free)
        k = tree(procs, root)
        if not k:
            continue
        n += 1
        first = first or t
        last = t
        pk = max(pk, max(procs[p][2] for p in k))
        wsmax = max(wsmax, sum(procs[p][1] for p in k))
    print(f"{name} | {t0} to {t1} | {n} ({first} .. {last}) | {pk:.2f} | {wsmax:.2f} | {freemin:.2f}")
