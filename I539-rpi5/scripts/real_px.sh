#!/bin/bash
# #539 addendum 2: the official `real --px` run (P-X checks X0b, X5, X1, X2, X4) on every recorded box, the plain run and each P-X mutation.
# Cached values only.  Logs are never overwritten.  Exit statuses land in done/real539x_<mut>.rc.
set -u
cd "$(dirname "$0")/.." || exit 1
source scripts/env539.sh
cd "$NR" || exit 1
for m in none x_off x_sign x_c80 corr_off; do
  arg=(); [ "$m" != none ] && arg=(--mutate="$m")
  [ -e "$R539/logs/real539x_$m.log" ] && { echo "exists: logs/real539x_$m.log (never overwritten)"; continue; }
  nice -n 10 "$PY" compact_polar_moment539.py real --px "${arg[@]}" --json "$R539/runs/real539x_$m.json" > "$R539/logs/real539x_$m.log" 2>&1
  echo $? > "$R539/done/real539x_$m.rc"
  echo "real539x_$m rc=$(cat $R539/done/real539x_$m.rc)"
done
