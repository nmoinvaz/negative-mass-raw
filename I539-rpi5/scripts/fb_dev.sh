#!/bin/bash
# #539 step 4 development runs (effects of the mutations and of the planted miss, computed before the declaration); logs never overwritten
set -u
cd "$(dirname "$0")/.." || exit 1
source scripts/env539.sh
cd "$NR" || exit 1
run() {  # name, args...
  n=$1; shift
  [ -e "$R539/dev/fb539_dev_$n.log" ] && { echo "exists: $n"; return; }
  nice -n 10 "$PY" -u compact_polar_moment539_fallback.py "$@" --out "$R539/dev/fb539_dev_$n.json" > "$R539/dev/fb539_dev_$n.log" 2>&1
  echo "$n rc=$?"
}
for job in "$@"; do
  case $job in
    real) run real real;;
    real_raw) run real_raw real --mutate start_raw;;
    real_other) run real_other real --mutate start_other;;
    plant) run plant plant;;
    plant_fboff) run plant_fboff plant --mutate fb_off --first $R539/dev/fb539_dev_plant_down.json;;
    plant_raw) run plant_raw plant --mutate start_raw --first $R539/dev/fb539_dev_plant_down.json;;
    plant_other) run plant_other plant --mutate start_other --first $R539/dev/fb539_dev_plant_down.json;;
    plant_down) run plant_down plant --miss=0.0,-2.5e-3;;
    plant_up) run plant_up plant --miss=0.0,2.5e-3;;
  esac
done
