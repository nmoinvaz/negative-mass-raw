#!/bin/bash
# the commands of record: a6-check on the controls and the real data, then each mutation once on the checks it concerns; every exit code is written to its log
cd ~/w686/phase2/nonradial || exit 1
R=/home/sprite/out686/raw/I686-negative-mass-sprite1; S=/home/sprite/raw686/r/I271-negative-mass-sprite2
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
C="nice -n 10 $HOME/venv/bin/python taylor_drift.py a6-check --dir=$R/jsonl --dir271=$S/jsonl --repro=$R/repro --s5b=$R/s5b --s12=$R/s12 --steps=$R/inputs/crate_star_steps.jsonl --jtable6=$R/inputs/crate_jtable_l6.jsonl"
$C > $R/final_none.log 2>&1; echo "exit=$?" >> $R/final_none.log
while read m only; do
  $C --mutate=$m --only=$only > $R/final_mut_$m.log 2>&1; echo "exit=$?" >> $R/final_mut_$m.log
done <<'M'
stat_ddof0 C6_STATS
gamma_ratio6 C6_EXPO,C6_EXPO_MC,EXPO,EXPO_A
factor10 C6_A,A6
sin_nogamma C6_SCALE,SIN6
epsy_const C6_SCALE,EPS6
drop_real C6_COMPLETE,COMPLETE6,A6
dup_real C6_COMPLETE,COMPLETE6
dquote_swap C6_DQUOTE
build_l6 C6_BUILD
repro_e1 C6_REPRO
repro_scale C6_REPRO8
cj_shift C6_J6
idd_drop IDD6
pred_l5 C6_PRED
M
