#!/bin/sh
# usage: NPAR=2 PREFIX=dev sh ctl_queue.sh   (run from anywhere; the mutation runs of order8_masters.py, NPAR at a time, nice 10)
RAW="$HOME/Source/negative-mass-raw/I377-mac"
SRC="$HOME/Source/negative-mass-i377/notes/wormhole_largeD"
PY="$HOME/Source/negative-mass/.venv/bin/python"
NPAR=${NPAR:-2}
PREFIX=${PREFIX:-ctl}
JOBS=${JOBS:-"beta_sign an_fL2 an_S12 an_fS12 rho_h3 G_coef beta_moment stuffle_diag conv_stuffle shuffle_drop hoffman_sign no_hoffman mid_split zeta_closed mv_coef xr_term assemble_third"}
run_one() {
  m="$1"
  cd "$SRC" || exit 1
  nice -n 10 "$PY" order8_masters.py --mutate="$m" > "$RAW/${PREFIX}_$m.log" 2> "$RAW/${PREFIX}_$m.err"
  echo $? > "$RAW/${PREFIX}_$m.rc"
}
n=0
for m in $JOBS; do
  run_one "$m" &
  n=$((n + 1))
  if [ $((n % NPAR)) -eq 0 ]; then wait; fi
done
wait
touch "$RAW/${PREFIX}_queue.done"
