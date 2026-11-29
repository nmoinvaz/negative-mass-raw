#!/bin/bash
# Development mutation sweep of settled_mass_projected.py: baseline first, then two lanes. Usage: run_mutations.sh <baseline-log-number>
# Logs: dev/analyze_dev.<n>.log (baseline), dev/mut/<name>.<n>.log
WT=$HOME/Source/negative-mass-i341/notes/wormhole_evolution
RAW=$HOME/Source/negative-mass-raw/I341-mac
PY=$HOME/Source/negative-mass/.venv/bin/python
N=${1:-1}
export NUMBA_NUM_THREADS=1
cd "$WT" || exit 2
BASE="$RAW/dev/analyze_dev.$N.log"
if [ ! -s "$BASE" ]; then
  nice -n 10 "$PY" settled_mass_projected.py analyze --part=dev --raw="$RAW/dev" > "$BASE" 2>&1
  echo "baseline rc $?" >> "$BASE.rc"
fi
lane() {
  for m in "$@"; do
    nice -n 10 "$PY" settled_mass_projected.py analyze --part=dev --raw="$RAW/dev" --mutate="$m" --baseline="$BASE" > "$RAW/dev/mut/$m.$N.log" 2>&1
    echo "$m rc $?" >> "$RAW/dev/mut/rc.$N.txt"
  done
}
lane m1_sign m1_half proj_off locus_off rdot_off rows_off s_off s_sign w_swap w_bias cfg_off &
lane plant_scale plant_kappa m1_plant_scale m1_trend_off m1_lam_off s_fit_radius plant_off plateau_kick rep15_drop rep343_ref rep296_ref &
wait
echo done >> "$RAW/dev/mut/rc.$N.txt"
