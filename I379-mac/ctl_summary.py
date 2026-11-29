#!/usr/bin/env python3
"""Summarize control runs: for each NAME the set of checks that fired (FAIL lines) in PREFIX_NAME.log, its exit code, and, with --declared FILE.json
({name: [ids]}), whether the set equals the declared one ("on target").
usage: ctl_summary.py PREFIX [--declared FILE.json] [--out FILE.json]"""
import json
import os
import re
import sys

raw = os.path.dirname(os.path.abspath(__file__))
prefix = sys.argv[1]
declared = json.load(open(sys.argv[sys.argv.index("--declared") + 1])) if "--declared" in sys.argv else None
res = {}
for f in sorted(os.listdir(raw)):
    m = re.match(rf"{prefix}_(.+)\.rc$", f)
    if not m or m.group(1) == "queue":
        continue
    name = m.group(1)
    rc = open(os.path.join(raw, f)).read().strip()
    log = open(os.path.join(raw, f"{prefix}_{name}.log")).read()
    err = os.path.getsize(os.path.join(raw, f"{prefix}_{name}.err"))
    fired = sorted({x.split(":")[0].replace("FAIL", "").strip() for x in re.findall(r"^FAIL .*$", log, re.M)})
    done = bool(re.search(r"^\d+ checks, \d+ failed", log, re.M))
    res[name] = {"rc": rc, "fired": fired, "stderr_bytes": err, "complete": done}
if "--out" in sys.argv:
    json.dump({k: v["fired"] for k, v in res.items()}, open(sys.argv[sys.argv.index("--out") + 1], "w"), indent=1)
ontarget = 0
for name, r in res.items():
    line = f"{name:12s} rc={r['rc']} stderr={r['stderr_bytes']:5d} {'done' if r['complete'] else 'CRASH'}  fired: {' '.join(r['fired']) or '(none)'}"
    if declared is not None and name in declared:
        ok = sorted(declared[name]) == r["fired"] and (r["rc"] == "1" if declared[name] else r["rc"] == "0") and r["stderr_bytes"] == 0
        ontarget += ok
        line += "   ON TARGET" if ok else "   OFF TARGET (declared: " + " ".join(sorted(declared[name])) + ")"
    print(line)
if declared is not None:
    print(f"{ontarget} of {len([n for n in res if n in declared])} on target")
