#!/bin/bash
# job5.sh BG R1 : M = 5 results (first zero, no boost) for one r1, both rtols
cd ~/w361/notes/wormhole_next
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
R=$HOME/out361/raw/I361-negative-mass-sprite1
nohup $HOME/out361/runrec.sh run_M5_$1_r$2 nice -n 10 $HOME/venv/bin/python mu_first_order.py result --M 5 --bg $1 --r1s $2 --rtols 1e-12,1e-13 --noboost --out $R/run_M5_$1_r$2.jsonl > /dev/null 2>&1 &
