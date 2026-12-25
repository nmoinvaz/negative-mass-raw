#!/bin/bash
# wave.sh BG : M = 5 results, one job per r1, both rtol, first zero only
cd ~/w361/notes/wormhole_next
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
R=$HOME/out361/raw/I361-negative-mass-sprite1
bg=$1
for r in 0.18 0.2 0.22; do
  nohup $HOME/out361/runrec.sh run_M5_${bg}_r$r nice -n 10 $HOME/venv/bin/python mu_first_order.py result --M 5 --bg $bg --r1s $r --rtols 1e-12,1e-13 --noboost --out $R/run_M5_${bg}_r$r.jsonl > /dev/null 2>&1 &
done
