#!/bin/bash
# #539: the official `real` run on every recorded box (default list), the plain run and each mutation.  Cached values only; run after every contour is recorded.
set -u
cd "$(dirname "$0")/.." || exit 1
source scripts/env539.sh
cd "$NR" || exit 1
for m in none rate_off g_const old_off lg_off lg_90 z0_off reverse stride_off corr_off; do
  arg=(); [ "$m" != none ] && arg=(--mutate="$m")
  [ -e "$R539/logs/real539_$m.log" ] && { echo "exists: logs/real539_$m.log (never overwritten)"; continue; }
  nice -n 10 "$PY" compact_polar_moment539.py real "${arg[@]}" --json "$R539/runs/real539_$m.json" > "$R539/logs/real539_$m.log" 2>&1
  echo $? > "$R539/done/real539_$m.rc"
  echo "real539_$m rc=$(cat $R539/done/real539_$m.rc)"
done
