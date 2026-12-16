#!/usr/bin/env python3
"""lists B (T at every key, C at the keys below 1 - omega) and C (E at those keys, after C) of I567-rpi5 from runs/keys_k567.json.  Usage: scripts/make_lists567.py [keys.json]"""
import json
import os
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
keys = json.load(open(sys.argv[1] if len(sys.argv) > 1 else f"{R}/runs/keys_k567.json"))
env = "env C559_KEYS=$R567/runs/keys_k567.json C559_RUNS=$R567/runs C559_RUNS554=$R567/runs554"
B, C = [], []
for key in sorted(keys, key=lambda k: -keys[k]["alpha"]):
    B.append(f"T_{key}|{env} $PY -u chain559_real.py run554 --key={key}")
    if keys[key]["below"]:
        B.append(f"C_{key}|{env} $PY -u chain559_real.py cand --key={key} --out=$R567/runs/R1_{key}.json")
        C.append(f"E_{key}|afterok:C_{key} {env} $PY -u mut568_energy.py --key={key} --settled=0.01 --out=$R567/runs/E_{key}")
open(f"{R}/lists/B.txt", "w").write("\n".join(B) + "\n")
open(f"{R}/lists/C.txt", "w").write("\n".join(C) + "\n")
print(f"{len(keys)} keys, {sum(1 for k in keys.values() if k['below'])} below 1 - omega: {len(B)} jobs in B, {len(C)} in C")
