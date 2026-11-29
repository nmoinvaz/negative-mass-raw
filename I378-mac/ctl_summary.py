"""Summarize the mutation runs: python3 ctl_summary.py PREFIX [declared_sets.json]
For each PREFIX_NAME.log: the checks that fired (the SUMMARY line), exit status, stderr size and, with declared_sets.json,
whether every declared check fired (declared must be a subset of fired; `base` must fire nothing)."""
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
    if not m or m.group(1).endswith("_values"):
        continue
    name = m.group(1)
    txt = open(os.path.join(raw, f)).read()
    fired = None
    for line in txt.splitlines():
        if line.startswith("SUMMARY"):
            fired = sorted(x for x in line.split("FAIL:")[1].replace(" ", "").split(",") if x) if "FAIL:" in line else []
    rcf, errf = os.path.join(raw, f"{prefix}_{name}.rc"), os.path.join(raw, f"{prefix}_{name}.err")
    rc = open(rcf).read().strip() if os.path.exists(rcf) else "?"
    err = os.path.getsize(errf) if os.path.exists(errf) else -1
    dec = declared.get(name)
    if dec is None or fired is None:
        on = None
    elif name == "base":
        on = fired == []
    else:
        on = all(any(d == x or x.startswith(d + ":") for x in fired) for d in dec) and rc == "1"
    extra = None if dec is None or fired is None else sorted(set(fired) - set(dec))
    rows.append((name, fired, rc, err, dec, on, extra))
for name, fired, rc, err, dec, on, extra in rows:
    print(f"{name:14s} rc={rc} stderr={err:5d} fired={fired} declared={dec} on_target={on} also_fired={extra}")
if declared:
    n_on = sum(1 for r in rows if r[5])
    print(f"{n_on} of {len(rows)} on target")
