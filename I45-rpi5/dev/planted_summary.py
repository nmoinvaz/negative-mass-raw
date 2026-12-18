"""Markdown table of the planted check from planted.log, and the union summary line.
    python3 planted_summary.py PLANTED.log [UNION.log]"""
import re, sys
rows = []
for l in open(sys.argv[1]):
    m = re.match(r"(PASS|FAIL) planted (\w+) B=([\d.]+): p\* ([\d.]+) exact ([\d.]+) rel ([\d.e+-]+) bound ([\d.e+-]+)", l)
    if m:
        rows.append(m.groups())
print("| plant | B | p* measured | p* exact | rel. error | bound | result |")
print("|---|---|---|---|---|---|---|")
for r, kind, B, p, ex, rel, bd in rows:
    print(f"| {kind} | {B} | {p} | {ex} | {rel} | {bd} | {r} |")
print(f"\n{sum(r[0] == 'PASS' for r in rows)} of {len(rows)} points PASS")
if len(sys.argv) > 2:
    print([l.strip() for l in open(sys.argv[2]) if l.startswith("n collapse")][0])
