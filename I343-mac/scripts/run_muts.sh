#!/bin/sh
# usage: sh run_muts.sh OUTDIR PART BASELINE_LOG [MUTATION...]   (default: all of MUTLIST); one process at a time, nice 10
# Never edit settled_mass_refit24.py while this runs: every mutation re-reads it at its start.
OUT=$1; PART=$2; BASE=$3; shift 3
PY=$HOME/Source/negative-mass/.venv/bin/python
DRV=$HOME/Source/negative-mass-i343/notes/wormhole_evolution/settled_mass_refit24.py
if [ "$#" -eq 0 ]; then
  set -- coef_c m0_shift no_rscale keep_e12 x_leak route_off1 e12_move sign_res max_skip wj_as_ref v3_off drop_e12_ctrl bar_loose mmx_l2 loo_no_refit
fi
mkdir -p "$OUT"
: > "$OUT/exits.txt"
for m in "$@"; do
  NUMBA_NUM_THREADS=1 nice -n 10 "$PY" "$DRV" analyze --part="$PART" --mutate="$m" --baseline="$BASE" > "$OUT/$m.log" 2>&1
  echo "$m $?" >> "$OUT/exits.txt"
done
touch "$OUT/done"
