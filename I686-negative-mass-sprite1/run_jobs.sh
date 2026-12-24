#!/bin/bash
# the realizations of record: (6, 1000) base and phi e = 0 .. 7, then S5 = (5, 1000, phi) (its planes first), 4 at a time, nice 10; each job limited to 1500 s
cd ~/w686/phase2/nonradial || exit 1
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
R=/home/sprite/out686/raw/I686-negative-mass-sprite1; S=/home/sprite/raw686/r/I271-negative-mass-sprite2
job(){ # l name e
  nice -n 10 ~/venv/bin/python taylor_drift.py floor-run --out-dir=$R/jsonl --steps=$R/inputs/crate_star_steps.jsonl --jtable=$( [ $1 = 6 ] && echo $R/inputs/crate_jtable_l6.jsonl || echo $S/crate_jtable_l5.jsonl ) --l=$1 --gamma=1000 --name=$2 --extra-chunks=$3 --max-seconds=1500 > $R/logs/run_floor_$1_1000_$2_e$3.log 2>&1
}
export -f job; export R S
for e in 0 1 2 3 4 5 6 7; do echo "6 base $e"; echo "6 phi $e"; done | xargs -P 4 -L 1 bash -c 'job $0 $1 $2'
echo stage1 done $(date -u +%FT%TZ)
nice -n 10 ~/venv/bin/python taylor_drift.py floor-cplanes --out-dir=$R/jsonl --l=5 --gamma=1000 --name=phi > $R/logs/run_cplanes_5_1000_phi.log 2>&1
echo cplanes S5 done $(date -u +%FT%TZ)
for e in 0 1 2 3 4 5 6 7; do echo "5 phi $e"; done | xargs -P 4 -L 1 bash -c 'job $0 $1 $2'
echo stage3 done $(date -u +%FT%TZ)
