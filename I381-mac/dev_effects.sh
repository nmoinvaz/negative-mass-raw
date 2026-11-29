#!/bin/zsh
# Development runs of #381: the baseline planted and real-member trees (real member at B = 0.2, h = 0.02 and 0.01, to x+ = 10) and the effect of every --mutate=.
# Run from anywhere; the code checkout is ~/Source/negative-mass-i381 (branch wip/i381-prompt-late), output goes to ./dev beside this script.
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
DRV=~/Source/negative-mass-i381/notes/wormhole_evolution/settled_mass_prompt_late.py
HERE=${0:A:h}
DEV=$HERE/dev
run() { nice -n 10 $PY $DRV "$@"; }
tree() {  # tree DIR MUTATION|none HS...   planted (schwL4, roberts, schwL1 at h = 0.01 unless baseline) and real runs
  R=$1; M=$2; shift 2; mm=(); [[ $M != none ]] && mm=(--mutate=$M)
  mkdir -p $R/planted $R/runs
  for h in "$@"; do
    run planted --kind=schw --L=4 --h=$h --out=$R/planted/schwL4_h$h $mm > $R/log_planted_schwL4_h$h.txt 2>&1
    run planted --kind=roberts --h=$h --out=$R/planted/roberts_h$h $mm > $R/log_planted_roberts_h$h.txt 2>&1
  done
  run planted --kind=schw --L=1 --h=0.01 --out=$R/planted/schwL1_h0.01 $mm > $R/log_planted_schwL1.txt 2>&1
  for h in 0.02 0.01; do for sd in m p; do
    run run --B=0.2 --h=$h --side=$sd --X=10 --out=$R/runs/G_B0.2_h${h}_$sd $mm > $R/log_run_${h}_$sd.txt 2>&1
  done; done
}
mkdir -p $DEV/logs
tree $DEV/base none 0.01 0.005
run analyze --raw=$DEV/base --bs=0.2 --hs=0.02,0.01 > $DEV/logs/analyze_base.txt 2>&1; echo "base: exit $?"
for M in rm_sign rp_sign alive_off xp_scale side_swap rm_onesided rm_order1; do
  tree $DEV/mut_$M $M 0.01 0.005
  run analyze --raw=$DEV/mut_$M --bs=0.2 --hs=0.02,0.01 --mutate=$M > $DEV/logs/analyze_$M.txt 2>&1; echo "$M: exit $?"
done
for M in ha_shift ha_cls; do
  run analyze --raw=$DEV/base --bs=0.2 --hs=0.02,0.01 --noplanted --mutate=$M > $DEV/logs/analyze_$M.txt 2>&1; echo "$M: exit $?"
done
run cls_test > $DEV/logs/cls_test_base.txt 2>&1; echo "cls_test: exit $?"
for M in cls_sign cls_gap0; do run cls_test --mutate=$M > $DEV/logs/cls_test_$M.txt 2>&1; echo "cls_test $M: exit $?"; done
run throat_id > $DEV/logs/throat_id_base.txt 2>&1; echo "throat_id: exit $?"
for M in throat_nodead throat_max; do run throat_id --mutate=$M > $DEV/logs/throat_id_$M.txt 2>&1; echo "throat_id $M: exit $?"; done
run data_id --B=0.2 --h=0.01 > $DEV/logs/data_id_base.txt 2>&1; echo "data_id: exit $?"
for M in family_B ps_off side_swap; do run data_id --B=0.2 --h=0.01 --mutate=$M > $DEV/logs/data_id_$M.txt 2>&1; echo "data_id $M: exit $?"; done
