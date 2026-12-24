#!/bin/bash
# S5b: (5, 1000, base) e = 8 .. 23 here (information only), 4 at a time, nice 10; starts when run_jobs.sh has finished
cd ~/w686/phase2/nonradial || exit 1
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
R=/home/sprite/out686/raw/I686-negative-mass-sprite1; S=/home/sprite/raw686/r/I271-negative-mass-sprite2
true
job(){ nice -n 10 ~/venv/bin/python taylor_drift.py floor-run --out-dir=$R/s5b --steps=$R/inputs/crate_star_steps.jsonl --jtable=$S/crate_jtable_l5.jsonl --l=5 --gamma=1000 --name=base --extra-chunks=$1 --max-seconds=1500 > $R/logs/s5b_floor_5_1000_base_e$1.log 2>&1; }
export -f job; export R S
seq 8 23 | xargs -P 4 -L 1 bash -c 'job $0'
echo s5b done $(date -u +%FT%TZ) >> $R/logs/run_jobs.out
