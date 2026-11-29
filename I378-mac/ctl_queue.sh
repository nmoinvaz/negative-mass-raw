#!/bin/sh
# usage: NPAR=2 PREFIX=dev MASTERS=<record masters json> MASTERS2=<second record grid json> sh ctl_queue.sh
# the mutation runs of order9_reduce.py (and order9_reduce_num.py for the node mutations), NPAR at a time, nice 10, one log, err and rc per job
RAW="$HOME/Source/negative-mass-raw/I378-mac"
SRC="$HOME/Source/negative-mass-i378/notes/wormhole_largeD"
PY="$HOME/Source/negative-mass/.venv/bin/python"
NPAR=${NPAR:-2}
PREFIX=${PREFIX:-ctl}
MASTERS=${MASTERS:-$RAW/masters_145.json}
MASTERS2=${MASTERS2:-$RAW/masters_150.json}
CTLGRID=${CTLGRID:-30,1,2,14,60}
CTLNQ=${CTLNQ:-20}
EXACT=${EXACT-"base der_P22 der_Q14 val_P22 val_P23 mean beta ibp ab_B4 ab_eta es_f_sign es_S22 es_rho_h5 es_G no_hoffman shuffle_drop stuffle_diag hoffman_sign mid_split sol_perturb"}
NODE=${NODE-"nd_G6 nd_S22"}
PSLQ=${PSLQ-"pslq_value pslq_noz53"}
run_exact() {
  m="$1"
  cd "$SRC" || exit 1
  mut="--mutate=$m"
  if [ "$m" = base ]; then mut=""; fi
  nice -n 10 "$PY" order9_reduce.py exact w7 --nq="$CTLNQ" $mut > "$RAW/${PREFIX}_$m.log" 2> "$RAW/${PREFIX}_$m.err"
  echo $? > "$RAW/${PREFIX}_$m.rc"
}
run_node() {
  m="$1"
  cd "$SRC" || exit 1
  nice -n 10 "$PY" order9_reduce_num.py values --grid=$CTLGRID --mutate="$m" --out="$RAW/${PREFIX}_$m.json" > "$RAW/${PREFIX}_${m}_values.log" 2> "$RAW/${PREFIX}_${m}_values.err"
  nice -n 10 "$PY" order9_reduce.py num --masters="$RAW/${PREFIX}_$m.json" --digits=20 > "$RAW/${PREFIX}_$m.log" 2> "$RAW/${PREFIX}_$m.err"
  echo $? > "$RAW/${PREFIX}_$m.rc"
}
run_pslq() {
  m="$1"
  cd "$SRC" || exit 1
  nice -n 10 "$PY" order9_reduce.py pslq --masters="$MASTERS" --masters2="$MASTERS2" --mutate="$m" > "$RAW/${PREFIX}_$m.log" 2> "$RAW/${PREFIX}_$m.err"
  echo $? > "$RAW/${PREFIX}_$m.rc"
}
n=0
for m in $EXACT; do
  run_exact "$m" &
  n=$((n + 1))
  if [ $((n % NPAR)) -eq 0 ]; then wait; fi
done
for m in $NODE; do
  run_node "$m" &
  n=$((n + 1))
  if [ $((n % NPAR)) -eq 0 ]; then wait; fi
done
for m in $PSLQ; do
  run_pslq "$m" &
  n=$((n + 1))
  if [ $((n % NPAR)) -eq 0 ]; then wait; fi
done
wait
touch "$RAW/${PREFIX}_queue.done"
