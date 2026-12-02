"""hist523.py: copies I523-win's run history out of queue_lane*.log, memlog.csv and logs\\*.log.

Usage: python -I -X utf8 hist523.py <I523-win folder>   (prints markdown to stdout, no interpretation).
Peak memory of a step: the largest PeakWorkingSet64 the sampler (every 10 s) saw for the step's python child
(parent pid = the pid in queue_lane<L>.log); '-' when no sample fell inside the step.
Prints: the step table; the PL lines of `planted`; the last line of each `mut_*` log; the last line of each run.
"""
import os
import re
import sys
from datetime import datetime

raw = sys.argv[1]
T = "%Y-%m-%dT%H:%M:%S"


def ts(s):
    return datetime.strptime(s, T)


# memlog rows: (time, free, [(pid, ppid, ws, peak)])
mem = []
mp = os.path.join(raw, "memlog.csv")
if os.path.exists(mp):
    for line in open(mp, encoding="utf-8-sig"):
        f = line.rstrip("\r\n").split(",", 5)
        if f[0] == "time" or len(f) < 6:
            continue
        procs = []
        for tok in f[5].split():
            a = tok.split(":")
            if len(a) == 4:
                procs.append((int(a[0]), int(a[1]), float(a[2]), float(a[3])))
        try:
            mem.append((ts(f[0]), float(f[1]), procs))
        except ValueError:
            pass

steps = []
for lane in (0, 1, 2, 3):
    qp = os.path.join(raw, "queue_lane%d.log" % lane)
    if not os.path.exists(qp):
        continue
    cur = None
    for line in open(qp, encoding="utf-8-sig"):
        line = line.rstrip("\r\n")
        m = re.match(r"(\S+) (\S+) pid (\d+) -> (.*)$", line)
        if m:
            cur = dict(lane=lane, name=m.group(2), start=ts(m.group(1)), pid=int(m.group(3)), log=m.group(4),
                       end=None, rc="running")
            steps.append(cur)
            continue
        m = re.match(r"(\S+) (\S+) rc=(-?\d+)$", line)
        if m and cur and cur["name"] == m.group(2):
            cur["end"], cur["rc"] = ts(m.group(1)), m.group(3)
            continue
        m = re.match(r"(\S+) (\S+) stopped at 5 h$", line)
        if m and cur and cur["name"] == m.group(2):
            cur["end"], cur["rc"] = ts(m.group(1)), "stopped"


def last_line(path):
    if not os.path.exists(path):
        return ""
    txt = [l for l in open(path, encoding="utf-8", errors="replace").read().splitlines() if l.strip()]
    return txt[-1] if txt else ""


rows, lasts, muts, pl = [], [], [], []
for s in sorted(steps, key=lambda s: (s["lane"], s["start"])):
    end = s["end"]
    peak, n = None, 0
    for t, free, procs in mem:
        if t < s["start"] or (end and t > end):
            continue
        for pid, ppid, ws, pk in procs:
            if ppid == s["pid"] or pid == s["pid"]:
                n += 1
                peak = pk if peak is None else max(peak, pk)
    wall = "%d" % (end - s["start"]).total_seconds() if end else "-"
    rows.append("| %d | %s | %s | %s | %s | %s | %s | %s |" % (
        s["lane"], s["name"], s["start"].strftime(T), end.strftime(T) if end else "-", s["rc"], wall,
        "%.2f" % peak if peak is not None else "-", n))
    last = last_line(s["log"])
    if s["name"] == "planted":
        pl = [l for l in open(s["log"], encoding="utf-8", errors="replace").read().splitlines()
              if l.strip().startswith(("PL", "planted"))]
    elif s["name"].startswith("mut_"):
        muts.append("%s (rc %s): %s" % (s["name"], s["rc"], last or "(no log line)"))
    else:
        lasts.append("%s%s" % (last, "" if last else "(%s: no log line)" % s["name"]))
        if last and not last.startswith("  class"):
            lasts[-1] += "    <-- does not start with '  class' (%s)" % s["name"]

print("| lane | step | start | end | rc | wall s | peak GiB | samples |")
print("|---|---|---|---|---|---|---|---|")
print("\n".join(rows))
print()
print("`planted` PL lines (`logs\\planted.log`):")
print()
print("```")
print("\n".join(pl))
print("```")
print()
if muts:
    print("Last line of each `mut_*` log:")
    print()
    print("```")
    print("\n".join(muts))
    print("```")
    print()
print("Last log line of each run (`logs\\<step>.log`), in the order of the step table:")
print()
print("```")
print("\n".join(lasts))
print("```")
if mem:
    print()
    gap = max((b[0] - a[0]).total_seconds() for a, b in zip(mem, mem[1:])) if len(mem) > 1 else 0
    print("memlog.csv: %d samples, %s to %s, minimum free memory %.2f GiB, largest sampler gap %d s." % (
        len(mem), mem[0][0].strftime(T), mem[-1][0].strftime(T), min(m[1] for m in mem), gap))
