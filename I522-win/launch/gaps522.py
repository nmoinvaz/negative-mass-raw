"""gaps522.py: sampler gaps over 60 s in memlog.csv, and the minimum free memory with and without the first row after each gap.

Usage: python -I -X utf8 gaps522.py <I522-win folder>/memlog.csv
A sleeping laptop (Modern Standby) stops the sampler; its first row after wake reads free memory 0 once.
"""
import sys
from datetime import datetime

T = "%Y-%m-%dT%H:%M:%S"
rows = []
for line in open(sys.argv[1], encoding="utf-8-sig"):
    f = line.rstrip("\r\n").split(",", 5)
    if f[0] == "time" or len(f) < 6:
        continue
    rows.append((datetime.strptime(f[0], T), float(f[1])))
print("rows %d, %s to %s" % (len(rows), rows[0][0].strftime(T), rows[-1][0].strftime(T)))
after = set()
tot = 0.0
print("gaps over 60 s:")
for i, (a, b) in enumerate(zip(rows, rows[1:])):
    d = (b[0] - a[0]).total_seconds()
    if d > 60:
        tot += d
        after.add(i + 1)
        print("  %s -> %s  %6.0f s  (free before %.2f, first row after %.2f GiB)" % (
            a[0].strftime(T), b[0].strftime(T), d, a[1], b[1]))
print("sum of gaps over 60 s: %.0f s" % tot)
print("minimum free memory, all rows: %.2f GiB" % min(r[1] for r in rows))
print("minimum free memory, without the first row after each gap: %.2f GiB" % min(
    r[1] for i, r in enumerate(rows) if i not in after))
