#!/usr/bin/env python3
"""declare.py DEVPREFIX OUT.json: writes {control: [checks that FAIL]} from the development logs DEVPREFIX_*.log (the targets of the controls of record; see README, amendments)."""
import glob, json, os, re, sys
d = os.path.dirname(os.path.abspath(__file__))
pre, out = sys.argv[1], sys.argv[2]
res = {}
for f in sorted(glob.glob(os.path.join(d, pre + "_*.log"))):
    name = os.path.basename(f)[len(pre) + 1:-4]
    if name.endswith(".stopped"):
        continue
    res[name] = [m.group(1) for ln in open(f) for m in [re.match(r"FAIL\s+(\S+):", ln)] if m]
json.dump(res, open(os.path.join(d, out), "w"), indent=1)
print(out, {k: v for k, v in res.items()})
