#!/bin/bash
# #539 addendum 3: run 2 of the P-X checks with the composite integrator (`--quad comp`): X0 planted, then `real --px --quad comp` plain and each mutation.
# Cached values only.  Logs are never overwritten.  Exit statuses land in done/*539y_*.rc.
set -u
cd "$(dirname "$0")/.." || exit 1
source scripts/env539.sh
cd "$NR" || exit 1
for m in none x_sign; do
  arg=(); [ "$m" != none ] && arg=(--mutate="$m")
  [ -e "$R539/logs/planted539y_$m.log" ] && { echo "exists: logs/planted539y_$m.log (never overwritten)"; continue; }
  nice -n 10 "$PY" compact_polar_moment539.py planted_x --quad comp "${arg[@]}" --json "$R539/runs/planted539y_$m.json" > "$R539/logs/planted539y_$m.log" 2>&1
  echo $? > "$R539/done/planted539y_$m.rc"; echo "planted539y_$m rc=$(cat $R539/done/planted539y_$m.rc)"
done
for m in none x_off x_sign x_c80 corr_off quad_coarse; do
  arg=(); [ "$m" != none ] && arg=(--mutate="$m")
  [ -e "$R539/logs/real539y_$m.log" ] && { echo "exists: logs/real539y_$m.log (never overwritten)"; continue; }
  nice -n 10 "$PY" compact_polar_moment539.py real --px --quad comp "${arg[@]}" --json "$R539/runs/real539y_$m.json" > "$R539/logs/real539y_$m.log" 2>&1
  echo $? > "$R539/done/real539y_$m.rc"; echo "real539y_$m rc=$(cat $R539/done/real539y_$m.rc)"
done
