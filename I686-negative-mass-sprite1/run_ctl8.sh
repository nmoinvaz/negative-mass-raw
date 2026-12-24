#!/bin/bash
# C6_REPRO8: (5, 1000, base) e = 3 .. 7 here (e = 0, 1, 2 ran before); 4 at a time, nice 10
cd ~/w686/phase2/nonradial || exit 1
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
R=/home/sprite/out686/raw/I686-negative-mass-sprite1; S=/home/sprite/raw686/r/I271-negative-mass-sprite2
printf '%s\n' 3 4 5 6 7 | xargs -P 4 -L 1 sh -c 'nice -n 10 ~/venv/bin/python taylor_drift.py floor-run --out-dir='$R'/repro --steps='$R'/inputs/crate_star_steps.jsonl --jtable='$S'/crate_jtable_l5.jsonl --l=5 --gamma=1000 --name=base --extra-chunks=$0 --max-seconds=1500 > '$R'/logs/ctl_floor_5_1000_base_e$0.log 2>&1'
