"""table451.py [RAW]: the tables of #451's Run history from the files: steps (start, end, rc, wall, peak memory from memlog.csv),
the bisection's hi - lo and p*_h, and every pair's fates and event times, copied from the stored runs' meta. It reports; it
interprets nothing. Run from the raw folder: python3 table451.py > tables.md"""
import csv
import glob
import json
import os
import re
import sys
from datetime import datetime

import numpy as np

raw = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))


def ts(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%S")


# steps from the queue logs: "<time> <step> pid <pid> -> <log>", "<time> <step> rc=<rc>", "<time> <step> stopped at 4 h"
steps = {}
order = []
for lane in (0, 1):
    p = os.path.join(raw, f"queue_lane{lane}.log")
    if not os.path.exists(p):
        continue
    for line in open(p, encoding="utf-8-sig"):
        m = re.match(r"(\S+) (\S+) pid (\d+) -> (.+)", line.strip())
        if m:
            key = (lane, m.group(2), m.group(4).strip())
            steps[key] = dict(lane=lane, name=m.group(2), start=ts(m.group(1)), pid=int(m.group(3)), end=None, rc=None, log=m.group(4).strip())
            order.append(key)
            last = key
            continue
        m = re.match(r"(\S+) (\S+) rc=(-?\d+)", line.strip())
        if m:
            k = [k for k in order if k[0] == lane and k[1] == m.group(2) and steps[k]["rc"] is None][-1]
            steps[k]["end"], steps[k]["rc"] = ts(m.group(1)), int(m.group(3))
            continue
        m = re.match(r"(\S+) (\S+) stopped at 4 h", line.strip())
        if m:
            k = [k for k in order if k[0] == lane and k[1] == m.group(2) and steps[k]["rc"] is None][-1]
            steps[k]["end"], steps[k]["rc"] = ts(m.group(1)), "stopped"

# peak memory per step from memlog.csv: the largest peak working set of the step's python processes (its launcher pid and children)
rows = []
mp = os.path.join(raw, "memlog.csv")
if os.path.exists(mp):
    with open(mp, encoding="utf-8-sig") as f:
        for r in csv.reader(f):
            if r and r[0] != "time":
                rows.append(r)
free_min = min(float(r[1]) for r in rows) if rows else float("nan")
for k, s in steps.items():
    pk, ws = 0.0, 0.0
    for r in rows:
        t = ts(r[0])
        if t < s["start"] or (s["end"] and t > s["end"]):
            continue
        for tok in (r[5].split() if len(r) > 5 else []):
            pid, ppid, w, p = tok.split(":")
            if int(pid) == s["pid"] or int(ppid) == s["pid"]:
                pk, ws = max(pk, float(p)), max(ws, float(w))
    s["peak"], s["ws"] = pk, ws


def wall(s):
    if s["end"] is None:
        return "running"
    sec = int((s["end"] - s["start"]).total_seconds())
    return f"{sec // 3600} h {sec % 3600 // 60:02d} min {sec % 60:02d} s" if sec >= 3600 else f"{sec // 60} min {sec % 60:02d} s"


print("### Steps\n")
print("| lane | step | start | end | rc | wall | peak working set (GiB) |")
print("|---|---|---|---|---|---|---|")
for k in order:
    s = steps[k]
    print(f"| {s['lane']} | {s['name']} | {s['start'].strftime('%H:%M:%S')} | {s['end'].strftime('%H:%M:%S') if s['end'] else ''} | {s['rc']} | {wall(s)} | {s['peak']:.2f} |")
print(f"\nMinimum free physical memory in memlog.csv: {free_min:.2f} GiB ({len(rows)} samples).\n")

# the bisection(s) of this folder
print("### Bisection\n")
for sp in sorted(glob.glob(os.path.join(raw, "runs", "bisect_*", "*", "summary.json"))):
    s = json.load(open(sp))
    pts = [json.loads(x) for x in open(os.path.join(os.path.dirname(sp), "points.jsonl")) if x.strip()]
    print(f"- B = {s['B']:g}, hk {s['hk']}, h = {s['h']:g}: lo {s['lo']!r}, hi {s['hi']!r}, hi - lo {s['hi'] - s['lo']:.3e}, p*_h {s['pstar']!r}, "
          f"runs {s['runs']} ({len(pts)} points stored), tol {s['tol']:g}, stopped {s['stopped']}, error {s['error']}, secs {s['secs']:.0f}")
print()

# the pairs, one line per pair: fates and event times of the - and + sides as stored
runs = {}
for pth in sorted(glob.glob(os.path.join(raw, "runs", "pairs", "pair_D6_B*.npz"))):
    m = json.loads(str(np.load(pth, allow_pickle=False)["meta"]))
    runs[(m["B"], round(np.log2(0.0025 / m["h"])) + 1, m["delta"], m["side"])] = m
root = os.path.dirname(raw)
print("### p*_h bracket each pair started from (summary.json of the folder named)\n")
print("| B | hk | folder | lo | hi | hi - lo | p*_h used |")
print("|---|---|---|---|---|---|---|")
brk = {}
for B, hk in sorted({(k[0], k[1]) for k in runs}):
    h = runs[(B, hk, next(k[2] for k in runs if k[0] == B and k[1] == hk), -1)]["h"]
    cands = [os.path.join(raw, "runs", "bisect_B0.2_hk2")] if (B, hk) == (0.2, 2) else \
        [os.path.join(root, "I326-dh610", "runs", "bisect")] if (B, hk) == (0.2, 1) else [os.path.join(root, "I228-dh610", "runs", "bisect")]
    sp = os.path.join(cands[0], f"D6_B{B:g}_h{h:g}", "summary.json")
    s = json.load(open(sp))
    brk[(B, hk)] = (s["lo"], s["hi"])
    print(f"| {B:g} | {hk} | {os.path.relpath(sp, root).replace(os.sep, '/')} | {s['lo']!r} | {s['hi']!r} | {s['hi'] - s['lo']:.3e} | {s['pstar']!r} |")
print()

print("### Fates per pair\n")
print("| B | hk | delta | fate40 (-, +) | T40 (-, +) | fate_loc (-, +) |")
print("|---|---|---|---|---|---|")
for B, hk, dl in sorted({(k[0], k[1], k[2]) for k in runs}, key=lambda x: (x[0], x[1], -x[2])):
    ms, mp_ = runs[(B, hk, dl, -1)]["rec"], runs[(B, hk, dl, 1)]["rec"]

    def tf(v):
        return "none" if v is None else f"{v:.4f}"
    print(f"| {B:g} | {hk} | {dl:g} | ({ms['fate40']}, {mp_['fate40']}) | ({tf(ms['T40'])}, {tf(mp_['T40'])}) | ({ms['fate_loc']}, {mp_['fate_loc']}) |")
print()

print("### Pairs\n")
print("| B | hk | h | delta | side | A | fate40 | T40 | fate_loc | c:0.75 (t, tau) | c:0.5 (t, tau) | e:2.0 (t, tau) | e:3.0 (t, tau) | last t | slices | secs | outside stored bracket by |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for pth in sorted(glob.glob(os.path.join(raw, "runs", "pairs", "pair_D6_B*.npz"))):
    z = np.load(pth, allow_pickle=False)
    m = json.loads(str(z["meta"]))
    rec = m["rec"]
    loc = rec["loc"]

    def cr(k):
        return f"({loc[k][0]:.4f}, {loc[k][1]:.4f})" if k in loc else "-"
    t = z["t"]

    def outside(m):
        lo, hi = brk[(m["B"], round(np.log2(0.0025 / m["h"])) + 1)]
        return f"{(lo - m['A']) if m['side'] < 0 else (m['A'] - hi):+.2e}"
    print(f"| {m['B']:g} | {round(np.log2(0.0025 / m['h'])) + 1} | {m['h']:g} | {m['delta']:g} | {m['side']:+d} | {m['A']!r} | {rec['fate40']} | "
          f"{rec['T40'] if rec['T40'] is None else format(rec['T40'], '.4f')} | {rec['fate_loc']} | {cr('c:0.75')} | {cr('c:0.5')} | {cr('e:2.0')} | {cr('e:3.0')} | "
          f"{t[-1]:.2f} | {rec['nslices']} | {m['secs']:.0f} | {outside(m)} |")
