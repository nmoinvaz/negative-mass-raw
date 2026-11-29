#!/bin/sh
# Run every mutation of settled_mass_eps_below.py, two at a time, one log per mutation.
# usage (from notes/wormhole_evolution of the worktree): sh run_muts.sh <outdir> <part> <baseline log> [python]
out=$1
part=$2
base=$3
py=${4:-$HOME/Source/negative-mass/.venv/bin/python}
mkdir -p "$out"
run() {
  for m in "$@"; do
    NUMBA_NUM_THREADS=1 nice -n 10 "$py" settled_mass_eps_below.py analyze --part="$part" --mutate="$m" --baseline="$base" > "$out/$m.log" 2>&1
    echo "$m exit $?" >> "$out/exits.txt"
  done
}
run dep_eps eps_swap speed_t1 wj_swap coef_c m0_shift no_rscale &
run drop_pt e12_keep v3_sign b0_stale moves_never rows_cut b0_scale &
wait
echo done >> "$out/exits.txt"
