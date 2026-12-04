#!/bin/bash
# official planted run: the unmutated check and every mutation, one log and one exit status each
source "$(dirname "$0")/env539.sh"
cd "$NR"
for m in none drop_factor change_h reverse z_off corr_off coarse_nodes stride_off; do
  arg=(); [ "$m" != none ] && arg=(--mutate=$m)
  log=$R539/logs/planted539_$m.log
  [ -e "$log" ] && { echo "exists: $log" >&2; continue; }
  nice -n 10 $PY compact_polar_moment539.py planted "${arg[@]}" --json $R539/runs/planted539_$m.json > "$log" 2>&1
  echo $? > $R539/done/planted539_$m.rc
done
