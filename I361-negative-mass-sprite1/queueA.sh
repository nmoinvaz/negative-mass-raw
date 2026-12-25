#!/bin/bash
cd ~/w361/notes/wormhole_next
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
R=$HOME/out361/raw/I361-negative-mass-sprite1
P="nice -n 10 $HOME/venv/bin/python mu_first_order.py"
$HOME/out361/runrec.sh run_check_M3 $P check --M 3 --k0 --out $R/run_check_M3.jsonl
$HOME/out361/runrec.sh run_flat $P flat --out $R/run_flat.jsonl
for m in q1y gauge; do
  $HOME/out361/runrec.sh run_mut_${m}_M3 $P check --M 3 --mutate=$m --out $R/run_mut_${m}_M3.jsonl
done
