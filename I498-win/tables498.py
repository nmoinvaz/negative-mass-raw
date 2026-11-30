"""tables498.py [ATTEMPT_DIR ...]: #498's Run history tables, copied from the queue logs, memlog.csv, the stall-scan json and the edge records.

Run from the raw folder: python -I -X utf8 tables498.py [logs/attempt1 ...] > tables.md
Each ATTEMPT_DIR holds queue_lane0.log, queue_lane1.log and memlog.csv (default: the folder itself, the live attempt).
Peak memory of a step = max over memlog samples of the sum, over the step's process tree, of the peak working set (GiB).
"""
import glob
import json
import os
import re
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
FMT = "%Y-%m-%dT%H:%M:%S"


def parse_queue(path):
    steps, cur = [], {}
    for ln in open(path, encoding="utf-8-sig"):
        m = re.match(r"(\S+) (\S+) pid (\d+) -> (.*)", ln.strip())
        if m:
            cur[m.group(2)] = dict(name=m.group(2), t0=m.group(1), pid=int(m.group(3)), rc=None, t1=None, log=m.group(4))
            steps.append(cur[m.group(2)])
            continue
        m = re.match(r"(\S+) (\S+) rc=(-?\d+)", ln.strip())
        if m and m.group(2) in cur:
            cur[m.group(2)].update(t1=m.group(1), rc=int(m.group(3)))
            continue
        m = re.match(r"(\S+) (\S+) stopped at 4 h", ln.strip())
        if m and m.group(2) in cur:
            cur[m.group(2)].update(t1=m.group(1), rc="stopped")
    return steps


def parse_mem(path):
    rows = []
    if not os.path.exists(path):
        return rows
    for i, ln in enumerate(open(path, encoding="utf-8-sig")):
        if i == 0 or not ln.strip():
            continue
        f = ln.rstrip("\n").split(",", 5)
        procs = []
        for tok in (f[5].split() if len(f) > 5 else []):
            a = tok.split(":")
            procs.append((int(a[0]), int(a[1]), float(a[2]), float(a[3])))
        rows.append((datetime.strptime(f[0], FMT), float(f[1]), procs))
    return rows


def tree(pid, procs):
    keep, grew = {pid}, True
    while grew:
        grew = False
        for p, pp, _, _ in procs:
            if pp in keep and p not in keep:
                keep.add(p)
                grew = True
    return keep


def step_rows(adir):
    mem = parse_mem(os.path.join(adir, "memlog.csv"))
    out = []
    for lane in (0, 1):
        q = os.path.join(adir, f"queue_lane{lane}.log")
        if not os.path.exists(q):
            continue
        for s in parse_queue(q):
            t0 = datetime.strptime(s["t0"], FMT)
            t1 = datetime.strptime(s["t1"], FMT) if s["t1"] else None
            peak, n = None, 0
            for t, _, procs in mem:
                if t < t0 or (t1 and t > t1):
                    continue
                keep = tree(s["pid"], procs)
                tot = sum(pk for p, _, _, pk in procs if p in keep)
                n += 1
                peak = tot if peak is None else max(peak, tot)
            wall = int((t1 - t0).total_seconds()) if t1 else None
            out.append((lane, s["name"], s["t0"], s["t1"] or "", s["rc"], wall, peak, n))
    return out, mem


def hms(sec):
    if sec is None:
        return ""
    return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}"


def main():
    dirs = sys.argv[1:] or [HERE]
    for adir in dirs:
        rows, mem = step_rows(adir)
        print(f"### Steps ({os.path.relpath(adir, HERE) if adir != HERE else 'live attempt'})\n")
        print("| lane | step | start | end | rc | wall | peak GiB (samples) |")
        print("|---|---|---|---|---|---|---|")
        for lane, name, t0, t1, rc, wall, peak, n in rows:
            pk = f"{peak:.2f} ({n})" if peak is not None else f"not sampled ({n})"
            print(f"| {lane} | {name} | {t0} | {t1} | {rc} | {hms(wall)} | {pk} |")
        if mem:
            fr = [f for _, f, _ in mem]
            gaps = [(b[0] - a[0]).total_seconds() for a, b in zip(mem, mem[1:])]
            print(f"\nmemlog: {len(mem)} samples, free memory min {min(fr):.2f} GiB, max sample gap {max(gaps) if gaps else 0:.0f} s\n")
    print("### Stall scans\n")
    print("| B | h | hi - lo | p*_h | stopped | secs |")
    print("|---|---|---|---|---|---|")
    for p in sorted(glob.glob(os.path.join(HERE, "runs", "stallscan_B*_h*", "stallscan_h*.json"))):
        for r in json.load(open(p)):
            print(f"| {r['B']:g} | {r['h']:g} | {r['hi_lo']!r} | {r['ps']!r} | {r.get('stopped')} | {r.get('secs')} |")
    print("\n### Edge records\n")
    print("| file | e | edge | w_rel | status |")
    print("|---|---|---|---|---|")
    for p in sorted(glob.glob(os.path.join(HERE, "edge", "B*_h*.json"))):
        d = json.load(open(p))
        print(f"| {os.path.basename(p)} | {d.get('e')!r} | {d.get('edge')!r} | {d.get('w_rel')!r} | {d.get('status')} |")
    print("\nedge record keys (first file): ", end="")
    first = sorted(glob.glob(os.path.join(HERE, "edge", "B*_h*.json")))
    print(sorted(json.load(open(first[0])).keys()) if first else "no edge record yet")


if __name__ == "__main__":
    main()
