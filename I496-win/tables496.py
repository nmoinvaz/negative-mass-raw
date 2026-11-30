#!/usr/bin/env python3
"""#496 run tables: python tables496.py [raw_dir]  ->  tables.md in raw_dir (default: this folder).

Reads queue_lane<L>.log (step start, end, rc), memlog.csv (peak working set per step, by process tree), zeros/*.jsonl,
logs/*.log and lane*_done. Copies lines, interprets nothing.
"""
import csv
import glob
import json
import os
import re
import sys
from datetime import datetime

raw = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
T = lambda s: datetime.strptime(s, "%Y-%m-%dT%H:%M:%S")
out = []
P = out.append


def hms(sec):
    sec = int(round(sec))
    return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}"


# steps from the queue logs
steps = []
for L in range(4):
    fn = os.path.join(raw, f"queue_lane{L}.log")
    if not os.path.exists(fn):
        continue
    cur = {}
    for ln in open(fn, encoding="utf-8-sig"):
        ln = ln.strip()
        m = re.match(r"(\S+) (\S+) pid (\d+) -> ", ln)
        if m:
            cur[m.group(2)] = dict(lane=L, name=m.group(2), pid=int(m.group(3)), start=T(m.group(1)), end=None, rc=None, note="")
            steps.append(cur[m.group(2)])
            continue
        m = re.match(r"(\S+) (\S+) rc=(-?\d+)", ln)
        if m:
            s = cur[m.group(2)]
            s["end"], s["rc"] = T(m.group(1)), int(m.group(3))
            continue
        m = re.match(r"(\S+) (\S+) stopped at 12 h", ln)
        if m:
            s = cur[m.group(2)]
            s["end"], s["note"] = T(m.group(1)), "12 h cap"

# memory per step: descendants of the step pid in memlog.csv inside the step's window
mem = []
free = []
fn = os.path.join(raw, "memlog.csv")
for r in list(csv.reader(open(fn, encoding="utf-8-sig")))[1:]:
    t = T(r[0])
    free.append((float(r[1]), t))
    procs = []
    for tok in (r[5].split() if len(r) > 5 else []):
        pid, ppid, ws, pk = tok.split(":")
        procs.append((int(pid), int(ppid), float(ws), float(pk)))
    mem.append((t, procs))
for s in steps:
    end = s["end"] or datetime.max
    rows = [(t, p) for t, p in mem if s["start"] <= t <= end]
    desc = {s["pid"]}
    for _ in range(4):
        for t, procs in rows:
            for pid, ppid, ws, pk in procs:
                if ppid in desc:
                    desc.add(pid)
    s["desc"] = desc
    s["rows"] = rows
    pk = max((x[3] for t, procs in rows for x in procs if x[0] in desc), default=None)
    ws = max((x[2] for t, procs in rows for x in procs if x[0] in desc), default=None)
    s["peak"], s["ws"], s["how"] = pk, ws, ""
# a k7 step runs k7_after_find.py, which the sampler does not match; its k7 children hang off an unsampled process.
# Attribute to it the sampled processes inside its window that belong to no other step's tree.
for s in steps:
    if s["peak"] is None and s["end"] and s["end"] > s["start"]:
        others = set().union(*[o["desc"] for o in steps if o is not s])
        sel = [x for t, procs in s["rows"] for x in procs if x[0] not in others]
        if sel:
            s["peak"], s["ws"], s["how"] = max(x[3] for x in sel), max(x[2] for x in sel), " by elimination"

P("## Steps\n")
P("| lane | step | start | end | rc | wall | peak working set GiB (max ws GiB) |")
P("|---|---|---|---|---|---|---|")
for s in steps:
    wall = hms((s["end"] - s["start"]).total_seconds()) if s["end"] else "running"
    pk = "none sampled" if s["peak"] is None else f"{s['peak']:.2f} ({s['ws']:.2f}){s['how']}"
    P(f"| {s['lane']} | {s['name']} | {s['start']:%Y-%m-%d %H:%M:%S} | {s['end']:%Y-%m-%d %H:%M:%S} | {s['rc']} | {wall} | {pk} |")
P("")
P("Steps that never started: k7 of lanes 1 and 3 (their finds were stopped). The rc -1 of lanes 1 and 3 is the exit code their step "
  "returned after its processes were ended at 14:03:20; there is no `stopped at 12 h` line. \"by elimination\": the k7 step's own "
  "process is not sampled, so its peak is the largest over sampled processes in its window that belong to no other step's tree.\n")
P(f"memlog.csv: {len(mem)} rows, {mem[0][0]:%H:%M:%S} to {mem[-1][0]:%H:%M:%S}, minimum free memory {min(f for f, t in free):.2f} GiB (whole machine).\n")

P("## lane*_done\n")
for L in range(4):
    fn = os.path.join(raw, f"lane{L}_done")
    if os.path.exists(fn):
        P(f"- lane{L}_done: `{open(fn, encoding='utf-8-sig').read().strip()}`")
P("")

P("## Finds\n")
for tag in ("D4_l1_box1", "D4_l1_box2", "D4_l1_box2b", "D4_l2_box3"):
    P(f"### {tag}\n")
    lg = os.path.join(raw, "logs", f"find_{tag}.log")
    P("log:\n")
    P("```")
    for ln in open(lg, encoding="utf-8").read().splitlines():
        P(ln)
    P("```\n")
    rows = [json.loads(x) for x in open(os.path.join(raw, "zeros", f"{tag}.jsonl")) if x.strip()]
    evs = {}
    for r in rows:
        evs[r["ev"]] = evs.get(r["ev"], 0) + 1
    P(f"events in `zeros/{tag}.jsonl`: {evs}\n")
    for r in rows:
        if r["ev"] in ("zero", "done", "unresolved", "bad"):
            P(f"- {json.dumps(r)}")
    ev = [json.loads(x) for x in open(os.path.join(raw, "zeros", f"{tag}_evals.jsonl")) if x.strip()]
    if ev:
        lr = [e["ld"][0] for e in ev]
        P(f"\nevaluations in `zeros/{tag}_evals.jsonl`: {len(ev)}; ld[0] from {min(lr):.2f} to {max(lr):.2f}; max tail {max(e['tail'] for e in ev):.3g}; last: mu {ev[-1]['mu']}, ld {ev[-1]['ld']}")
    P("")

P("## k7\n")
for fn in sorted(glob.glob(os.path.join(raw, "logs", "k7_*.log"))):
    P(f"### {os.path.basename(fn)}\n")
    P("```")
    for ln in open(fn, encoding="utf-8").read().splitlines():
        P(ln.replace(raw, "<raw>").replace(os.path.dirname(sys.executable), "<venv>/Scripts") if ln.startswith("run:") else ln)
    P("```\n")

open(os.path.join(raw, "tables.md"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print(f"wrote {os.path.join(raw, 'tables.md')}")
