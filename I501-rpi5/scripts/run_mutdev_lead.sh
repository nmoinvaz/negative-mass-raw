#!/bin/bash
SP=$1
cd /home/nathan/Source/negative-mass-i501/phase2/nonradial
export I501_MINIBS=$SP/run/minibs.npz
PY=~/Source/negative-mass-venv314/bin/python
for rf in 100 300; do for m in none lead; do
  a=""; [ $m != none ] && a="--mutate=$m"
  nice -n 10 $PY -u indep_polar501.py --case mini --N 351 --L 50 --rfar $rf $a > $SP/mutdevlead/mini_${m}_rfar$rf.log 2>&1
  echo "$m rfar $rf exit $?" >> $SP/mutdevlead/summary.log
done; done
