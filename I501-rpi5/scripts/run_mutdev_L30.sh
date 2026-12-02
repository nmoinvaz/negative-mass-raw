#!/bin/bash
SP=$1
cd /home/nathan/Source/negative-mass-i501/phase2/nonradial
export I501_MINIBS=$SP/run/minibs.npz
PY=~/Source/negative-mass-venv314/bin/python
for m in none moncrief kappa lead; do
  a=""; [ $m != none ] && a="--mutate=$m"
  nice -n 10 $PY -u indep_polar501.py --case mini --N 281 --L 30 --rfar 2000 $a > $SP/mutdev30/mini_$m.log 2>&1
  echo "$m exit $?" >> $SP/mutdev30/summary.log
done
