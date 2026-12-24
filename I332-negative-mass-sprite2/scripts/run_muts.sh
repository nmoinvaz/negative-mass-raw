#!/bin/bash
# usage: run_muts.sh PART OUTDIR BASELINE_LOG   (runs the 18 mutations, 3 at a time, each under nice; exit codes in OUTDIR/NAME.log's last line)
PART=$1; OUT=$2; BASE=$3
cd ~/w332/notes/wormhole_evolution || exit 1
mkdir -p "$OUT"
run() {
  n=$1
  PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 10 ~/venv/bin/python -I settled_mass_trajectory.py analyze --raw=$HOME/raw332/r --part=$PART --mutate=$n --baseline=$BASE > "$OUT/$n.log" 2> "$OUT/$n.err"
  echo "exit $?" >> "$OUT/$n.log"
}
export -f run; export PART OUT BASE
printf '%s\n' no_run sub_off b0_stale fit_fixed sign_flip keep_e12 m0_shift test_swap rd_eps_swap rd_dep_eps rms_scale rho_signed rho_shuffle bar_spread bar_factor bar_rho no_abs pair_drop | xargs -P 3 -I{} bash -c 'run {}'
