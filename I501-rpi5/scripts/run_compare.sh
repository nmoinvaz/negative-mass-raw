#!/bin/bash
SP=$1
cd /home/nathan/Source/negative-mass-i501/phase2/nonradial
PY=~/Source/negative-mass-venv314/bin/python
for m in none qsign gsign; do
  a=""; [ $m != none ] && a="--mutate=$m"
  nice -n 10 $PY -u indep_polar501_compare.py $SP/der2/eqs.pkl $SP/dn/polar_eqs.pkl $a > $SP/cmp/compare_$m.log 2>&1
  echo "$m exit $?" >> $SP/cmp/summary.log
done
