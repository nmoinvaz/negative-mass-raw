#!/usr/bin/env python3
"""rows_c03.json: #559's stars (dev/kab_559.json) and this chain's (runs/kab_c03.json), one row per alpha_0 (this chain's where both)."""
import json
rows = {round(r["alpha"], 4): r for r in json.load(open("../dev/kab_559.json"))}
rows.update({round(r["alpha"], 4): r for r in json.load(open("../runs/kab_c03.json"))})
json.dump([rows[k] for k in sorted(rows)], open("rows_c03.json", "w"), indent=1)
print(len(rows), "rows")
