"""steps454.py RAWFOLDER: step table (start, end, rc, wall, peak GiB) from queue_lane<L>.log and memlog.csv, and the event
table (interpolated t at tol 1e-2 per kind, D and m) from logs/*.log, as markdown."""
import csv
import glob
import os
import re
import sys
from datetime import datetime

raw = sys.argv[1]


def ts(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%S")


steps = {}   # (lane, name) -> dict
for lane in (0, 1):
    p = os.path.join(raw, "queue_lane%d.log" % lane)
    if not os.path.exists(p):
        continue
    for line in open(p, encoding="utf-8-sig"):
        m = re.match(r"(\S+) (\S+) pid (\d+) -> (.*)$", line.strip())
        if m:
            steps[(lane, m.group(2))] = dict(start=ts(m.group(1)), pid=int(m.group(3)), log=os.path.basename(m.group(4)))
            continue
        m = re.match(r"(\S+) (\S+) rc=(-?\d+)", line.strip())
        if m:
            steps[(lane, m.group(2))].update(end=ts(m.group(1)), rc=int(m.group(3)))
            continue
        m = re.match(r"(\S+) (\S+) stopped", line.strip())
        if m:
            steps[(lane, m.group(2))].update(end=ts(m.group(1)), rc="stopped")

# peak per step: samples between start and end, processes whose pid or ppid is the step's launcher pid
peak = {k: 0.0 for k in steps}
free_min = {k: 1e9 for k in steps}
mp = os.path.join(raw, "memlog.csv")
if os.path.exists(mp):
    for row in csv.reader(open(mp, encoding="utf-8-sig")):
        if not row or row[0] == "time":
            continue
        t = ts(row[0])
        for k, v in steps.items():
            end = v.get("end", datetime.max)
            if not (v["start"] <= t <= end):
                continue
            free_min[k] = min(free_min[k], float(row[1]))
            for tok in row[5].split():
                pid, ppid, ws, pk = tok.split(":")
                if int(pid) == v["pid"] or int(ppid) == v["pid"]:
                    peak[k] = max(peak[k], float(pk))

print("| lane | step | start | end | rc | wall | peak GiB |")
print("|---|---|---|---|---|---|---|")
for (lane, name), v in sorted(steps.items(), key=lambda kv: (kv[0][0], kv[1]["start"])):
    end = v.get("end")
    wall = ""
    if end:
        s = int((end - v["start"]).total_seconds())
        wall = "%d min %02d s" % (s // 60, s % 60)
    print("| %d | %s | %s | %s | %s | %s | %.2f |" % (lane, name, v["start"].strftime("%H:%M:%S"),
          end.strftime("%H:%M:%S") if end else "", v.get("rc", "running"), wall, peak[(lane, name)]))
print()
print("Minimum free memory over all samples (GiB):", min(free_min.values()) if free_min else "")
print()
print("| kind | D | m | h | wall (s) | interpolated t at tol 1e-2 |")
print("|---|---|---|---|---|---|")
for (lane, name), v in sorted(steps.items(), key=lambda kv: (kv[0][0], kv[1]["start"])):
    logp = os.path.join(raw, "logs", v["log"])
    for line in open(logp, encoding="utf-8", errors="replace"):
        m = re.match(r"(\w+) m = (\d+) h = (\S+): ([\d.]+) s .*?tol 1e-2: .*interpolated t = (\S+)", line)
        if m:
            print("| %s | %s | %s | %s | %s | %s |" % (m.group(1), name.split("_D")[1], m.group(2), m.group(3), m.group(4), m.group(5)))
