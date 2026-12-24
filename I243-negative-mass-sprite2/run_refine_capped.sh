#!/bin/bash
# like run_refine.sh with a 420 s cap per start value (large |Im W| is slow); usage: run_refine_capped.sh RAWDIR ell c Wre Wim res
export RAW=$1
cd ~/w243/notes/black_universe
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/tmp/nm_i243_numba
timeout 420 nice -n 10 ~/venv/bin/python polar_mads.py refine $2 $3 $4 $5 --res=$6 > $RAW/logs/refine_l$2_c$3_W$4_$5_$6.out 2> $RAW/logs/refine_l$2_c$3_W$4_$5_$6.err
echo "refine l=$2 c=$3 start $4 $5 $6 exit $? (420 s cap; 124 = cap reached)" >> $RAW/logs/refine_exits.txt
