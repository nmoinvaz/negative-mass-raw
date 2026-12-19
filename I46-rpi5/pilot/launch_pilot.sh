#!/bin/bash
# Pilot of #46: B = 2.0 at three p, dx = 1e-4, one process each. Stop condition (outcome_map.md section 8): the slowest of the three
# takes more than 300 s, or is not done at 900 s (stopped by its exact PID by `timeout`) -> the pair of record is (4e-4, 2e-4).
HERE=$(cd "$(dirname "$0")" && pwd)
A=$HOME/Source/negative-mass-i46/notes/ghost_admixture
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export NUMBA_CACHE_DIR=/tmp/claude-1000/s/245207822336/scratchpad/nbcache_i46
cd "$A" || exit 2
for p in 0.48125 0.6125 0.61875; do
  ( s=$(date +%s.%N); echo "$(date -Is) start B=2.0 p=$p dx=1e-4" >> "$HERE/pilot.log"
    timeout -s TERM 900 nice -n 10 $HOME/Source/negative-mass-venv314/bin/python -I omap.py one --B=2.0 --p=$p --dx=1e-4 \
      --out="$HERE/B2_p${p}_dx1e-4.jsonl" > "$HERE/B2_p${p}_dx1e-4.out" 2>&1
    rc=$?; e=$(date +%s.%N); echo "$rc" > "$HERE/B2_p${p}_dx1e-4.rc"
    echo "$(date -Is) end B=2.0 p=$p rc=$rc elapsed $(echo "$e - $s" | bc) s" >> "$HERE/pilot.log" ) &
done
wait
