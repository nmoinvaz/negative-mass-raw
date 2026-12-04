#!/bin/bash
# #539 addendum 4: the official runs of the moment fallback (compact_polar_moment539_fallback.py), two queues of at most one process each.
#   bash scripts/run_fb.sh A   planted miss -2.5e-3 i (plain), then its mutations fb_off, start_other and the arm start_raw (first attempt reused from the plain run)
#   bash scripts/run_fb.sh B   planted miss +2.5e-3 i (plain), then the real zero: corrected start, mutation start_other, arm start_raw
# Logs are never overwritten; exit statuses land in done/fb539_*.rc.
set -u
cd "$(dirname "$0")/.." || exit 1
source scripts/env539.sh
cd "$NR" || exit 1
run() {  # name, args...
  n=$1; shift
  [ -e "$R539/logs/$n.log" ] && { echo "exists: logs/$n.log (never overwritten)"; return; }
  nice -n 10 "$PY" -u compact_polar_moment539_fallback.py "$@" --out "$R539/runs/$n.json" > "$R539/logs/$n.log" 2>&1
  echo $? > "$R539/done/$n.rc"; echo "$n rc=$(cat $R539/done/$n.rc)"
}
case ${1:-} in
  A)
    run fb539_plant_down plant --miss=0.0,-2.5e-3
    run fb539_plant_down_fb_off plant --miss=0.0,-2.5e-3 --mutate fb_off --first "$R539/runs/fb539_plant_down.json"
    run fb539_plant_down_start_other plant --miss=0.0,-2.5e-3 --mutate start_other --first "$R539/runs/fb539_plant_down.json"
    run fb539_plant_down_start_raw plant --miss=0.0,-2.5e-3 --mutate start_raw --first "$R539/runs/fb539_plant_down.json";;
  B)
    run fb539_plant_up plant --miss=0.0,2.5e-3
    run fb539_real real
    run fb539_real_start_other real --mutate start_other
    run fb539_real_start_raw real --mutate start_raw;;
  *) echo "usage: run_fb.sh A|B"; exit 2;;
esac
