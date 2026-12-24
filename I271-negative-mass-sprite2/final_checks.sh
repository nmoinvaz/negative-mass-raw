#!/bin/bash
# the commands of record: floor-check on the controls and the real data, then each mutation once on the checks it concerns; every exit code is written
cd /home/sprite/w271/phase2/nonradial || exit 1
R=/home/sprite/out271/raw/I271-negative-mass-sprite2
RAW=/home/sprite/raw271/r
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
C="nice -n 10 /home/sprite/venv/bin/python taylor_drift.py floor-check --dir=$R/jsonl --raw=$RAW --steps=$R/crate_star_steps.jsonl --jtable5=$R/crate_jtable_l5.jsonl --jtable6=$R/crate_jtable_l6.jsonl"
$C > $R/final_none.log 2>&1; echo "exit=$?" >> $R/final_none.log
while read m only; do
  $C --mutate=$m --only=$only > $R/final_mut_$m.log 2>&1; echo "exit=$?" >> $R/final_mut_$m.log
done <<'M'
anchor_shift C_ANCHOR
stat_ddof0 C_STAT
gamma_exp1 C_PRED,PRED
factor10 C_PRED,PRED
min_n1 C_PRED,PRED,STORED
nstd10 C_STORED,STORED
sin_nogamma C_SCALE,SIN
epsy_const C_SCALE,EPS
drop_real C_COMPLETE,COMPLETE
dup_real C_COMPLETE,COMPLETE
idd_drop C_IDD,IDD
ref_tol C_REF
cj_shift C_CJ
repro_scale REPRO
M
