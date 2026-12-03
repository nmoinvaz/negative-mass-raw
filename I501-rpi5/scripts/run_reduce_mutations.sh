#!/bin/bash
SP=$1
cd /home/nathan/Source/negative-mass-i501/phase2/nonradial
for m in pp ttrow cdrift nofs uscale; do
  nice -n 10 ~/Source/negative-mass-venv314/bin/python -u indep_polar501_reduce.py $SP/der2/eqs.pkl --mutate=$m > $SP/der2/reduce_mut_$m.log 2>&1
  echo "$m exit $?" >> $SP/der2/reduce_mut_summary.log
done
