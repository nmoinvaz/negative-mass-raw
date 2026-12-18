#!/usr/bin/env python3
"""Summary of planted/ulp_<mut>.jsonl: largest ghost-vs-normal differences and their ratio to the one-ulp change.

    python3 ulp_summary.py ../planted/ulp_none.jsonl ../planted/ulp_wrongmap.jsonl
"""
import json
import sys

for path in sys.argv[1:]:
    rows = [json.loads(x) for x in open(path) if x.strip()]
    rt = [r["dt_ghost"] / r["dt_ulp"] for r in rows]
    rp = [r["dpeak_ghost"] / r["dpeak_ulp"] for r in rows]
    print(f"{path}: {len(rows)} pairs, ok {sum(r['ok'] for r in rows)}; max |dt| ghost {max(r['dt_ghost'] for r in rows):.2e} "
          f"(ratio to ulp change max {max(rt):.2f}), max |dpeak| ghost {max(r['dpeak_ghost'] for r in rows):.2e} "
          f"(ratio max {max(rp):.2f}), steps equal in {sum(len(set(r['steps'])) == 1 for r in rows)}")
