#!/bin/bash
# coordinator's Mac review of #327: series, check N at beta = 0.3, check M, and the K101 control on N
cd /Users/nathan/Worktrees/negative-mass/wip-i327-log-beta/notes/black_universe
P=/Users/nathan/Source/negative-mass/.venv/bin/python
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
job() { n=$1; shift; nice -n 10 $P log_at_S_beta.py "$@" > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i327/out327/raw/I327-negative-mass-sprite1/mac_review/$n.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i327/out327/raw/I327-negative-mass-sprite1/mac_review/$n.log; }
job series series &
job check_N_b0.3 check N --beta=0.3 &
job check_M check M &
job mut_K101_N check N --beta=0.3 --mutate=K101 &
wait
