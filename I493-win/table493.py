"""table493.py [RAW]: the tables of #493's Run history, copied from the files: steps (start, end, rc, wall, peak memory from
memlog.csv), each bisection's hi - lo, p*_h, new runs against stored points, and every pair's fates and event times from the stored
runs' meta. It reports; it interprets nothing. Run from the raw folder: python -I -X utf8 table493.py > tables.md"""
import csv
import glob
import json
import os
import re
import sys
from datetime import datetime

import numpy as np

raw = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(raw)


def ts(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%S")


# steps from the queue logs: "<time> <step> pid <pid> -> <log>", "<time> <step> rc=<rc>", "<time> <step> stopped at 4 h"
steps = {}
order = []
for lane in (0, 1, 2):
    p = os.path.join(raw, f"queue_lane{lane}.log")
    if not os.path.exists(p):
        continue
    for line in open(p, encoding="utf-8-sig"):
        m = re.match(r"(\S+) (\S+) pid (\d+) -> (.+)", line.strip())
        if m:
            key = (lane, m.group(2), m.group(4).strip())
            steps[key] = dict(lane=lane, name=m.group(2), start=ts(m.group(1)), pid=int(m.group(3)), end=None, rc=None, log=m.group(4).strip())
            order.append(key)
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


def tf(v):
    return "none" if v is None else f"{v:.4f}"


print("### Steps\n")
print("| lane | step | start | end | rc | wall | peak working set (GiB) |")
print("|---|---|---|---|---|---|---|")
for k in order:
    s = steps[k]
    print(f"| {s['lane']} | {s['name']} | {s['start'].strftime('%H:%M:%S')} | {s['end'].strftime('%H:%M:%S') if s['end'] else ''} | {s['rc']} | {wall(s)} | {s['peak']:.2f} |")
print(f"\nMinimum free physical memory in memlog.csv: {free_min:.2f} GiB ({len(rows)} samples).\n")

# the bisections of this folder: new runs are the stored points without memo, stored points are those replayed from resume
print("### Bisections\n")
print("| B | hk | h | lo | hi | hi - lo | p*_h | new runs | stored points replayed | resume lines | lo new | hi new | stopped | error | secs |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
brk = {}
for sp in sorted(glob.glob(os.path.join(raw, "runs", "bisect", "*", "summary.json"))):
    s = json.load(open(sp))
    pts = [json.loads(x) for x in open(os.path.join(os.path.dirname(sp), "points.jsonl")) if x.strip()]
    bp = [p for p in pts if p.get("phase") == "bisect"]
    new = {p["A"] for p in bp if not p.get("memo")}
    memo = {p["A"] for p in bp if p.get("memo")}
    rl = os.path.join(raw, "resume", f"D6_B{s['B']:g}_h{s['h']:g}.jsonl")
    nres = sum(1 for x in open(rl) if x.strip()) if os.path.exists(rl) else 0
    brk[(s["B"], s["hk"])] = (s["lo"], s["hi"], s["pstar"], sp)
    print(f"| {s['B']:g} | {s['hk']} | {s['h']:g} | {s['lo']!r} | {s['hi']!r} | {s['hi'] - s['lo']:.3e} | {s['pstar']!r} | {len(new)} (summary runs {s['runs']}) | {len(memo)} | {nres} | "
          f"{s['lo'] in new} | {s['hi'] in new} | {s['stopped']} | {s['error']} | {s['secs']:.0f} |")
print()

# the threshold the pairs of B = 0.2, hk 2 read: #451's bisection on this machine
sp = os.path.join(root, "I451-win", "runs", "bisect_B0.2_hk2", "D6_B0.2_h0.00125", "summary.json")
if os.path.exists(sp):
    s = json.load(open(sp))
    brk[(0.2, 2)] = (s["lo"], s["hi"], s["pstar"], sp)

# the earlier p*_h of #228 (B = 0.04, 0.07) and #326 (B = 0.2), copied for the difference
print("### p*_h here and in #228's or #326's bisection (copied)\n")
print("| B | hk | folder read by the pairs | p*_h here or read | earlier folder | earlier p*_h | difference |")
print("|---|---|---|---|---|---|---|")
for (B, hk), (lo, hi, ps, sp) in sorted(brk.items()):
    h = json.load(open(sp))["h"]
    ep = os.path.join(root, "I326-dh610" if B == 0.2 else "I228-dh610", "runs", "bisect", f"D6_B{B:g}_h{h:g}", "summary.json")
    if os.path.exists(ep):
        e = json.load(open(ep))
        print(f"| {B:g} | {hk} | {os.path.relpath(sp, root).replace(os.sep, '/')} | {ps!r} | {os.path.relpath(ep, root).replace(os.sep, '/')} | {e['pstar']!r} | {ps - e['pstar']:+.3e} |")
    else:
        print(f"| {B:g} | {hk} | {os.path.relpath(sp, root).replace(os.sep, '/')} | {ps!r} | (not found) | | |")
print()

# new runs here at an amplitude the earlier bisection (dh610) also ran: same fate or not (copied from both points.jsonl)
print("### New runs at amplitudes the earlier bisection also ran\n")
print("| B | hk | new runs also in the earlier points | same fate | different fate |")
print("|---|---|---|---|---|")
diffs = []
for sp in sorted(glob.glob(os.path.join(raw, "runs", "bisect", "*", "summary.json"))):
    s = json.load(open(sp))
    ep = os.path.join(root, "I326-dh610" if s["B"] == 0.2 else "I228-dh610", "runs", "bisect", f"D6_B{s['B']:g}_h{s['h']:g}")
    if not os.path.exists(os.path.join(ep, "points.jsonl")):
        continue

    def pts(d):
        return {p["A"]: p for p in (json.loads(x) for x in open(os.path.join(d, "points.jsonl")) if x.strip()) if p.get("phase") == "bisect"}
    po, pn = pts(ep), pts(os.path.dirname(sp))
    both = [A for A in pn if not pn[A].get("memo") and A in po]
    dif = [A for A in both if po[A]["fate"] != pn[A]["fate"]]
    eps = json.load(open(os.path.join(ep, "summary.json")))["pstar"]
    print(f"| {s['B']:g} | {s['hk']} | {len(both)} | {len(both) - len(dif)} | {len(dif)} |")
    for A in dif:
        diffs.append((s["B"], s["hk"], A, po[A], pn[A], A - eps))
print()
if diffs:
    print("| B | hk | A | earlier fate (T) | here fate (T) | A minus the earlier p*_h |")
    print("|---|---|---|---|---|---|")
    for B, hk, A, o, n, d in diffs:
        print(f"| {B:g} | {hk} | {A!r} | {o['fate']} ({o['T']:.4f}) | {n['fate']} ({n['T']:.4f}) | {d:+.3e} |")
    print()

# the pairs
runs = {}
for pth in sorted(glob.glob(os.path.join(raw, "runs", "pairs", "pair_D6_B*.npz"))):
    m = json.loads(str(np.load(pth, allow_pickle=False)["meta"]))
    runs[(m["B"], round(np.log2(0.0025 / m["h"])) + 1, m["delta"], m["side"])] = m

print("### Fates per pair\n")
print("| B | hk | delta | tcap | fate40 (-, +) | T40 (-, +) | fate_loc (-, +) |")
print("|---|---|---|---|---|---|---|")
for B, hk, dl in sorted({(k[0], k[1], k[2]) for k in runs}, key=lambda x: (x[0], x[1], -x[2])):
    if (B, hk, dl, -1) not in runs or (B, hk, dl, 1) not in runs:
        print(f"| {B:g} | {hk} | {dl:g} | | incomplete | | |")
        continue
    ms, mp_ = runs[(B, hk, dl, -1)], runs[(B, hk, dl, 1)]
    print(f"| {B:g} | {hk} | {dl:g} | {ms['tcap']:g} | ({ms['rec']['fate40']}, {mp_['rec']['fate40']}) | ({tf(ms['rec']['T40'])}, {tf(mp_['rec']['T40'])}) | "
          f"({ms['rec']['fate_loc']}, {mp_['rec']['fate_loc']}) |")
print()

print("### Pairs\n")
print("| B | hk | h | delta | side | A | fate40 | T40 | fate_loc | c:0.75 (t, tau) | c:0.5 (t, tau) | e:2.0 (t, tau) | e:3.0 (t, tau) | last t | slices | secs | A beyond lo (side -1) or hi (side +1) by |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for pth in sorted(glob.glob(os.path.join(raw, "runs", "pairs", "pair_D6_B*.npz"))):
    z = np.load(pth, allow_pickle=False)
    m = json.loads(str(z["meta"]))
    rec = m["rec"]
    loc = rec["loc"]

    def cr(k):
        return f"({loc[k][0]:.4f}, {loc[k][1]:.4f})" if k in loc else "-"
    hk = round(np.log2(0.0025 / m["h"])) + 1
    lo, hi, _, _ = brk[(m["B"], hk)]
    out = (lo - m["A"]) if m["side"] < 0 else (m["A"] - hi)
    print(f"| {m['B']:g} | {hk} | {m['h']:g} | {m['delta']:g} | {m['side']:+d} | {m['A']!r} | {rec['fate40']} | {tf(rec['T40'])} | {rec['fate_loc']} | "
          f"{cr('c:0.75')} | {cr('c:0.5')} | {cr('e:2.0')} | {cr('e:3.0')} | {z['t'][-1]:.2f} | {rec['nslices']} | {m['secs']:.0f} | {out:+.2e} |")
