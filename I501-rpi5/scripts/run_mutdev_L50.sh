#!/bin/bash
# dev run of every solver mutation on the planted mini BS (L = 50, N = 351), baseline first
SP=$1
cd /home/nathan/Source/negative-mass-i501/phase2/nonradial
export I501_MINIBS=$SP/run/minibs.npz
PY=~/Source/negative-mass-venv314/bin/python
for m in none qsign moncrief kappa omega lead ell; do
  a=""; [ $m != none ] && a="--mutate=$m"
  nice -n 10 $PY -u indep_polar501.py --case mini --N 351 --L 50 --rfar 2000 $a > $SP/mutdev/mini_$m.log 2>&1
  echo "$m exit $?" >> $SP/mutdev/summary.log
done
