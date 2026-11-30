#!/usr/bin/env python3
"""#496: run `ghost_indep_search.py k7 --zero RE IM` on every zero a finished `find` recorded inside its box (coordinator's kit step).

    python k7_after_find.py --find=<raw>/zeros/<tag>.jsonl --raw=<raw> --D=4 --ell=L [--dry]

Run from notes/wormhole_next. Reads the find's jsonl (lines ev = zero, inside = true; it requires the closing ev = done line), then runs k7
for each zero in turn, with the same --D, --ell and --raw, logging through ghost_indep_search's own jsonl. Exit 1 if the find did not finish
or a k7 exits non-zero; exit 0 when the box holds no zero.
"""
import json
import os
import subprocess
import sys

o = dict(a.lstrip("-").split("=", 1) if "=" in a else (a.lstrip("-"), True) for a in sys.argv[1:])
rows = [json.loads(x) for x in open(o["find"]) if x.strip()]
if not any(r.get("ev") == "done" for r in rows):
    print("the find did not finish (no ev = done line)", flush=True)
    sys.exit(1)
zs = [(r["re"], r["im"]) for r in rows if r.get("ev") == "zero" and r.get("inside")]
print(f"{len(zs)} zero(s) inside: {zs}", flush=True)
rc = 0
for re_, im_ in zs:
    cmd = [sys.executable, "ghost_indep_search.py", "k7", f"--D={o['D']}", f"--ell={o['ell']}", "--zero", repr(re_), repr(im_), f"--raw={o['raw']}"]
    print("run:", " ".join(cmd), flush=True)
    if "dry" not in o:
        rc |= subprocess.call(cmd)
sys.exit(1 if rc else 0)
