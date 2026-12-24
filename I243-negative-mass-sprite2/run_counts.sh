#!/bin/bash
# usage: run_counts.sh RAWDIR  (3 workers, nice 10); jobs: l c res, R1 first then R2
export RAW=$1
cd ~/w243/notes/black_universe
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/tmp/nm_i243_numba
for res in R1 R2; do for c in 1e-4 1e-3 0.01 0.03 0.1 0.2 0.5 1.0 2.0 3.0 5.0 10.0; do for l in 2 1; do echo "$l $c $res"; done; done; done | \
  xargs -P 3 -L 1 bash -c 'l=$0; c=$1; res=$2; f=$RAW/results/mads_l${l}_${c}_${res}.json; nice -n 10 ~/venv/bin/python polar_mads.py count $l $c --res=$res --out=$f > $RAW/logs/count_l${l}_${c}_${res}.out 2> $RAW/logs/count_l${l}_${c}_${res}.log; echo "l=$l c=$c $res exit $?" >> $RAW/logs/exits.txt'
