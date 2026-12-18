#!/bin/bash
# pilot: one B = 0 bisection at dx = 1e-4, Lg = 0.0125, tol 1e-10, no ladder; wall time stops at 2 h by exact PID (done by hand)
R=/home/nathan/Source/negative-mass-raw/I45-rpi5
A=/home/nathan/Source/negative-mass-i45/notes/ghost_admixture
export OMP_NUM_THREADS=1 NUMBA_CACHE_DIR=/tmp/claude-1000/s/171777348423/scratchpad/nbcache_i45 PYTHONDONTWRITEBYTECODE=1
mkdir -p $NUMBA_CACHE_DIR
cd $A
nice -n 10 /home/nathan/Source/negative-mass-venv314/bin/python admix_bisect.py --n=2 --B=0 --dx=1e-4 --Lg=0.0125 \
  --tol=1e-10 --ladder=0 --out=$R/pilot/pilot_B0_dx1e-4.jsonl > $R/pilot/pilot.log 2>&1
echo $? > $R/pilot/pilot.rc
