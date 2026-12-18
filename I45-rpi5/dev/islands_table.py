"""Summarize the B = 0 island scans: dispersal points above the first switch, per dx. Usage: islands_table.py DIR"""
import glob, json, sys
d = sys.argv[1]
for f in sorted(glob.glob(d + "/dx*.jsonl"), key=lambda s: -float(s.split("dx")[-1][:-6])):
    rows = [json.loads(l) for l in open(f) if l.strip()]
    disp = [r for r in rows if r["status"] == 0]
    ts = [r["t"] for r in rows if r["status"] in (1, 2)]
    print(f"dx {rows[0]['dx']:g}: {len(rows)} points eps {rows[0]['eps']:.1e} .. {rows[-1]['eps']:.1e}, "
          f"dispersal at eps = {', '.join(f'{r['eps']:.2e}' for r in disp) or 'none'}")
