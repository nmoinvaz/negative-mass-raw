#!/bin/bash
# coordinator's Mac review of #328: plant, series, and the qscale control
cd /Users/nathan/Worktrees/negative-mass/wip-i328-mode-energy/notes/black_universe
P=/Users/nathan/Source/negative-mass/.venv/bin/python
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
job() { n=$1; shift; nice -n 10 $P mode_energy.py "$@" > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i328/out328/raw/I328-negative-mass-sprite1/mac_review/$n.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i328/out328/raw/I328-negative-mass-sprite1/mac_review/$n.log; }
job plant plant &
job series series &
job mut_qscale series --mutate=qscale &
wait
