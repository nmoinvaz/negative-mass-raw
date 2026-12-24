#!/bin/bash
# supplementary members (not in the design): where the l = 2 growing mode first appears between c = 5 and 10; R1 only
export RAW=$1
cd ~/w243/notes/black_universe
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/tmp/nm_i243_numba
for c in 6.0 7.0 8.0 9.0; do
  nice -n 10 ~/venv/bin/python polar_mads.py count 2 $c --res=R1 --out=$RAW/results/extra_l2_${c}_R1.json > $RAW/logs/extra_l2_${c}_R1.out 2> $RAW/logs/extra_l2_${c}_R1.log; echo "extra l=2 c=$c R1 exit $?" >> $RAW/logs/extra_exits.txt
done
