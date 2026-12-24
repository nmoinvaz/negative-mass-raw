#!/bin/bash
# the crate's D and planes at r_m for the six ensembles of #271 (4 at a time, nice 10)
cd /home/sprite/w271/phase2/nonradial || exit 1
R=/home/sprite/out271/raw/I271-negative-mass-sprite2
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
printf '%s\n' "6 12000 tol" "6 12000 base" "5 6000 base" "5 6000 tol" "6 12000 phi" "5 6000 phi" | \
  xargs -P 4 -L 1 sh -c 'nice -n 10 /home/sprite/venv/bin/python taylor_drift.py floor-cplanes --out-dir='$R'/jsonl --l=$0 --gamma=$1 --name=$2 > '$R'/run_cplanes_$0_$1_$2.log 2>&1'
