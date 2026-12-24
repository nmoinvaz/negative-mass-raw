#!/bin/bash
# complex shooting (Re W > 0, real rho) from the complex Chebyshev eigenvalues; usage: run_refine.sh RAWDIR ell c Wre Wim res
export RAW=$1
cd ~/w243/notes/black_universe
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/tmp/nm_i243_numba
nice -n 10 ~/venv/bin/python polar_mads.py refine $2 $3 $4 $5 --res=$6 > $RAW/logs/refine_l$2_c$3_W$4_$5_$6.out 2> $RAW/logs/refine_l$2_c$3_W$4_$5_$6.err
echo "refine l=$2 c=$3 start $4 $5 $6 exit $?" >> $RAW/logs/refine_exits.txt
