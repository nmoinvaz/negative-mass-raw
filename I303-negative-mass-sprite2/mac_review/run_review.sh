#!/bin/bash
# coordinator's Mac review of #303: derive, the marches from scratch, check, and the n_noN control
cd /Users/nathan/Worktrees/negative-mass/wip-i303-c1-off-s/notes/black_universe
P=/Users/nathan/Source/negative-mass/.venv/bin/python
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
C=/Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i303/out303/raw/I303-negative-mass-sprite2/mac_review/cache
nice -n 10 $P c1_off_s.py derive > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i303/out303/raw/I303-negative-mass-sprite2/mac_review/derive.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i303/out303/raw/I303-negative-mass-sprite2/mac_review/derive.log
( nice -n 10 $P c1_off_s.py march G L --cache=$C > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i303/out303/raw/I303-negative-mass-sprite2/mac_review/march_GL.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i303/out303/raw/I303-negative-mass-sprite2/mac_review/march_GL.log ) &
( nice -n 10 $P c1_off_s.py march mode A0 A1R --cache=$C > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i303/out303/raw/I303-negative-mass-sprite2/mac_review/march_mode.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i303/out303/raw/I303-negative-mass-sprite2/mac_review/march_mode.log ) &
( nice -n 10 $P c1_off_s.py march R A1L --cache=$C > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i303/out303/raw/I303-negative-mass-sprite2/mac_review/march_R.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i303/out303/raw/I303-negative-mass-sprite2/mac_review/march_R.log ) &
wait
nice -n 10 $P c1_off_s.py check --cache=$C > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i303/out303/raw/I303-negative-mass-sprite2/mac_review/check.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i303/out303/raw/I303-negative-mass-sprite2/mac_review/check.log
nice -n 10 $P c1_off_s.py check --cache=$C --mutate=n_noN > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i303/out303/raw/I303-negative-mass-sprite2/mac_review/mut_n_noN.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i303/out303/raw/I303-negative-mass-sprite2/mac_review/mut_n_noN.log
