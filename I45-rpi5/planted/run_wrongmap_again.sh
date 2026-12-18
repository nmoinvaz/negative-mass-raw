#!/bin/bash
# wrong-map control of the same-p' check, rerun after the script skips points with p'^2 <= 0; then the ulp check on it
PY=/home/nathan/Source/negative-mass-venv314/bin/python
RAW=/home/nathan/Source/negative-mass-raw/I45-rpi5
cd "$RAW/dev" || exit 9
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/tmp/claude-1000/s/171777348423/scratchpad/nbcache_i45
nice -n 10 $PY -u same_pprime_planted.py --mutate=wrongmap --out="$RAW/planted/same_pprime_wrongmap.jsonl" > "$RAW/planted/same_pprime_wrongmap.log" 2>&1
echo $? > "$RAW/planted/same_pprime_wrongmap.rc"
nice -n 10 $PY -u ulp_sensitivity.py "$RAW/planted/same_pprime_wrongmap.jsonl" --out="$RAW/planted/ulp_wrongmap.jsonl" > "$RAW/planted/ulp_wrongmap.log" 2>&1
echo $? > "$RAW/planted/ulp_wrongmap.rc"
