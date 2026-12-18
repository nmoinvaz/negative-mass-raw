#!/bin/bash
# one-ulp sensitivity of the same-p' pairs (post hoc), then its control on the wrong-map pairs (must fail)
PY=/home/nathan/Source/negative-mass-venv314/bin/python
RAW=/home/nathan/Source/negative-mass-raw/I45-rpi5
cd "$RAW/dev" || exit 9
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/tmp/claude-1000/s/171777348423/scratchpad/nbcache_i45
for m in none wrongmap; do
  nice -n 10 $PY -u ulp_sensitivity.py "$RAW/planted/same_pprime_$m.jsonl" --out="$RAW/planted/ulp_$m.jsonl" > "$RAW/planted/ulp_$m.log" 2>&1
  echo $? > "$RAW/planted/ulp_$m.rc"
done
