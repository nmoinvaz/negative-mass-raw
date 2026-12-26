#!/bin/bash
cd ~/Source/negative-mass-i720/phase2/nonradial || exit 1
SP=/tmp/claude-1000/-home-nathan-Source-negative-mass/e77fd7e7-9b2f-4fee-9058-0f0f264380ce/scratchpad/res
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
RAW=$HOME/Source/negative-mass-raw
for m in none boot8 ratio_inv l_swap mix_blas kernel_swap prior_l6 drop_real idd_drop repro_e1 crate_l; do
  f=$SP/real_$m.txt; [ $m = none ] && a="" || a="--mutate=$m"
  nice -n 10 $HOME/Source/negative-mass-venv314/bin/python taylor_drift.py blas-check --raw $RAW --dir $RAW/I720-dh170 --mac $RAW/I720-mac --pin $a > $f 2>&1
  echo "exit=$?" >> $f
done
echo done > $SP/real_done
