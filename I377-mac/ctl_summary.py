"""Summarize the mutation runs: python3 ctl_summary.py PREFIX [declared.json]
For each PREFIX_NAME.log: the checks that fired (the SUMMARY line), the exit status, stderr size, and, if declared.json is given, whether the set equals the declared one."""
import json
import os
import re
import sys

raw = os.path.dirname(os.path.abspath(__file__))
prefix = sys.argv[1]
declared = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
rows = []
for f in sorted(os.listdir(raw)):
    m = re.fullmatch(prefix + r"_(.+)\.log", f)
    if not m or m.group(1) in ("nominal",):
        continue
    name = m.group(1)
    txt = open(os.path.join(raw, f)).read()
    fired = None
    for line in txt.splitlines():
        if line.startswith("SUMMARY"):
            fired = sorted(x for x in line.split("FAIL:")[1].replace(" ", "").split(",") if x) if "FAIL:" in line else []
    rc = open(os.path.join(raw, f"{prefix}_{name}.rc")).read().strip() if os.path.exists(os.path.join(raw, f"{prefix}_{name}.rc")) else "?"
    err = os.path.getsize(os.path.join(raw, f"{prefix}_{name}.err")) if os.path.exists(os.path.join(raw, f"{prefix}_{name}.err")) else -1
    dec = declared.get(name)
    on = None if dec is None or fired is None else (sorted(dec) == fired)
    rows.append((name, fired, rc, err, dec, on))
for name, fired, rc, err, dec, on in rows:
    print(f"{name:16s} rc={rc} stderr={err:5d} fired={fired} declared={dec} on_target={on}")
if declared:
    n_on = sum(1 for r in rows if r[5])
    print(f"{n_on} of {len(rows)} on target")
