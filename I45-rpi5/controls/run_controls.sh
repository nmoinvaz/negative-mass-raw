#!/bin/bash
# Runs every (check, mutation) of admix.md section 6 once from the committed code, one process at a time, and writes
# <check>__<mutation>.log and .rc here. A pair with an rc file is skipped, so a restart resumes.
# `planted` is not in the list: its record run and both of its mutations are in ../planted.
PY=/home/nathan/Source/negative-mass-venv314/bin/python
CODE=/home/nathan/Source/negative-mass-i45/notes/ghost_admixture
OUT=/home/nathan/Source/negative-mass-raw/I45-rpi5/controls
cd "$CODE" || exit 9
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/tmp/claude-1000/s/171777348423/scratchpad/nbcache_i45
while IFS='|' read -r check mut args; do
  [ -z "$check" ] && continue
  tag="${check}__${mut}"
  [ -f "$OUT/$tag.rc" ] && continue
  a="$check $args"
  [ "$mut" != none ] && a="$a --mutate=$mut"
  start=$(date +%s)
  nice -n 10 $PY -u check_admix.py $a > "$OUT/$tag.log" 2>&1
  rc=$?
  echo "$rc" > "$OUT/$tag.rc"
  echo "$(date -Is) $tag rc=$rc wall=$(( $(date +%s) - start ))s" >> "$OUT/chain.log"
done < "$OUT/matrix.txt"
echo "$(date -Is) chain done" >> "$OUT/chain.log"
