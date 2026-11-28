#!/usr/bin/env python3
"""Wall time and peak resident memory of the Singular runs of record, from logs/*.time (`/usr/bin/time -v`). Usage: python3 summary.py > summary.txt"""
import glob, os, re, collections
rows = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "*.time"))):
    name = os.path.basename(f)[:-5]
    if name.startswith("dev_"):
        continue
    t = open(f).read()
    m = re.search(r"Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): (.*)", t)
    r = re.search(r"Maximum resident set size \(kbytes\): (\d+)", t)
    if not (m and r):
        continue
    parts = [float(x) for x in m.group(1).split(":")]
    wall = sum(x * 60 ** i for i, x in enumerate(reversed(parts)))
    kind = name.split("_")[0]
    key = (kind, name.split("_")[1] if kind in ("pairs", "zvar", "zspec") else ("all" if kind in ("one", "nosat") else ""))
    rows[key].append((wall, int(r.group(1)) / 1024, name))
print(f"{'case':<28}{'runs':>5}{'wall min s':>12}{'wall max s':>12}{'peak MiB':>10}  slowest")
for key, v in sorted(rows.items()):
    ws = [x[0] for x in v]
    print(f"{key[0] + ' ' + key[1]:<28}{len(v):>5}{min(ws):>12.1f}{max(ws):>12.1f}{max(x[1] for x in v):>10.0f}  {max(v)[2]}")
tot = sum(x[0] for v in rows.values() for x in v)
print(f"total Singular wall time {tot / 60:.0f} min over {sum(len(v) for v in rows.values())} runs")
