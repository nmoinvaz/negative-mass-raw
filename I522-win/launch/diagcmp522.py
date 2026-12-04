"""diagcmp522.py: fields of the two diagnostic runs that differ from the default `small` run at h = 0.0003125.

Usage: python -I -X utf8 diagcmp522.py <I522-win folder>
"""
import json
import os
import sys

raw = sys.argv[1]
files = [
    os.path.join(raw, "runs", "v_small_h0.0003125.json"),
    os.path.join(raw, "diag", "v_small_h0.0003125_XP14.json"),
    os.path.join(raw, "diag", "v_small_h0.0003125_rcut0.005.json"),
]
docs = [json.load(open(f, encoding="utf-8")) for f in files]
base = docs[0]
print("default run fields: %s" % ", ".join(sorted(base)))
for f, d in zip(files[1:], docs[1:]):
    print("--- %s: fields that differ from the default run" % os.path.basename(f))
    for k in sorted(set(base) | set(d)):
        if base.get(k) != d.get(k):
            print("  %s: default %s | this %s" % (k, json.dumps(base.get(k))[:100], json.dumps(d.get(k))[:100]))
