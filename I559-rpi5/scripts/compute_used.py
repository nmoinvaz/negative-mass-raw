#!/usr/bin/env python3
"""Counted compute of I559-rpi5: the sum of (end - start) over every job of every lane in queue.log (a job still running counts to now), by lane prefix and in total.
Usage: python3 scripts/compute_used.py [queue.log]; the declared 1.0 h bound for dev runs is added by the reader."""
import re
import sys
from datetime import datetime

path = sys.argv[1] if len(sys.argv) > 1 else "queue.log"
start, tot, rows = {}, 0.0, []
for line in open(path):
    m = re.match(r"(\S+) (start|end) (\S+)", line)
    if not m:
        continue
    t, kind, name = datetime.fromisoformat(m.group(1)), m.group(2), m.group(3)
    if re.fullmatch(r"c0[34]_(pass2|s1|s2)", name):    # a wrapper job runs a nested list; its jobs are counted, the wrapper is not
        continue
    if kind == "start":
        start[name] = t
    elif name in start:
        d = (t - start.pop(name)).total_seconds()
        tot += d
        rows.append((name, d))
now = datetime.now().astimezone()
run = [(n, (now - t).total_seconds()) for n, t in start.items()]
for n, d in run:
    tot += d
for n, d in sorted(rows + run, key=lambda r: -r[1])[:8]:
    print(f"  {n:28s} {d / 60:7.1f} min{'  (running)' if (n, d) in run else ''}")
print(f"counted compute {tot / 3600:.2f} h over {len(rows)} finished jobs and {len(run)} running")
