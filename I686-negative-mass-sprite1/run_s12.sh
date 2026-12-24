#!/bin/bash
# S12 (information): (6, 12000, base) e = 0 .. 7 on this machine; the crate's planes file is #271's (the build reproduces it, C6_BUILD); 4 at a time, nice 10; each job limited to 1500 s
cd ~/w686/phase2/nonradial || exit 1
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
R=/home/sprite/out686/raw/I686-negative-mass-sprite1; S=/home/sprite/raw686/r/I271-negative-mass-sprite2
job(){ nice -n 10 ~/venv/bin/python taylor_drift.py floor-run --out-dir=$R/s12 --steps=$R/inputs/crate_star_steps.jsonl --jtable=$R/inputs/crate_jtable_l6.jsonl --l=6 --gamma=12000 --name=base --extra-chunks=$1 --max-seconds=1500 > $R/logs/s12_floor_6_12000_base_e$1.log 2>&1; }
export -f job; export R S
seq 0 7 | xargs -P 4 -L 1 bash -c 'job $0'
echo s12 done $(date -u +%FT%TZ) >> $R/logs/run_jobs.out
