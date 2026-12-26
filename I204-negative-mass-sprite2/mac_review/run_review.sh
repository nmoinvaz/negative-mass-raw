#!/bin/bash
# Coordinator's review rerun of #204 on the Mac: stage a's nine declared checks, then the control
# locator-side on plant_9 alone. Usage: run_review.sh WORKTREE (crate already built there)
set -u
W=$1; HERE=$(cd "$(dirname "$0")" && pwd)
PY=$HOME/Source/negative-mass/.venv/bin/python
R183=$HOME/Source/negative-mass-raw/I183-rpi5/dump_run_04a
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$W" || exit 2
nice -n 10 $PY notes/warp/conical_offgrid.py --below --nobuild --no-controls --raw183=$R183 \
  --only=inputs,repro183,plant_9,flat_test,lanes,next_lane,halving,map1pct,xlane > "$HERE/stage_a.log" 2>&1
echo "stage a exit $?" > "$HERE/exits.txt"
nice -n 10 $PY notes/warp/conical_offgrid.py --below --nobuild --mutate=locator-side --raw183=$R183 \
  --only=plant_9 > "$HERE/mut_locator_side.log" 2>&1
echo "locator-side plant_9 exit $?" >> "$HERE/exits.txt"
