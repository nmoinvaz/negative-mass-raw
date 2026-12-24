#!/bin/bash
# usage: run_jobs.sh JOBLIST   each line "l gamma name e"; 4 at a time, nice 10; a finished job (its jsonl exists) is skipped
cd /home/sprite/w271/phase2/nonradial || exit 1
R=/home/sprite/out271/raw/I271-negative-mass-sprite2
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
xargs -P 4 -L 1 sh -c 'nice -n 10 /home/sprite/venv/bin/python taylor_drift.py floor-run --out-dir='$R'/jsonl --steps='$R'/crate_star_steps.jsonl --jtable='$R'/crate_jtable_l$0.jsonl --l=$0 --gamma=$1 --name=$2 --extra-chunks=$3 --max-seconds=2700 > '$R'/run_floor_$0_$1_$2_e$3.log 2>&1' < "$1"
