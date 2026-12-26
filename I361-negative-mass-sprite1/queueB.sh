#!/bin/bash
cd ~/w361/notes/wormhole_next
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
R=$HOME/out361/raw/I361-negative-mass-sprite1
P="nice -n 10 $HOME/venv/bin/python mu_first_order.py"
for m in pgauge omega1x; do
  $HOME/out361/runrec.sh run_mut_${m}_M3 $P check --M 3 --mutate=$m --out $R/run_mut_${m}_M3.jsonl
done
for m in tdc jumpsum; do
  $HOME/out361/runrec.sh run_mut_${m}_M3 $P check --M 3 --k0 --mutate=$m --out $R/run_mut_${m}_M3.jsonl
done
$HOME/out361/runrec.sh run_flat_mut_q1y $P flat --mutate=q1y --out $R/run_flat_mut_q1y.jsonl
$HOME/out361/runrec.sh run_flat_mut_musign $P flat --mutate=musign --out $R/run_flat_mut_musign.jsonl
