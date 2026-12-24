#!/bin/bash
# coordinator's Mac review of #281: the reader on the stored runs, one member rerun from scratch, one mutation
cd /Users/nathan/Worktrees/negative-mass/wip-i281-asym-throat/notes/wormhole_evolution
P=/Users/nathan/Source/negative-mass/.venv/bin/python
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
RW=/Users/nathan/Source/negative-mass-raw
( nice -n 10 $P asym_throat.py job --D=5 --bR=0.3 --bL=0.1 --h=0.01 --X=200 --out=/Users/nathan/Source/negative-mass-raw/I281-dh170/mac_review/job > /Users/nathan/Source/negative-mass-raw/I281-dh170/mac_review/job_M9.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-raw/I281-dh170/mac_review/job_M9.log ) &
nice -n 10 $P asym_throat.py all --runs=$RW/I281-dh170/runs --i230=$RW/I230-dh610 > /Users/nathan/Source/negative-mass-raw/I281-dh170/mac_review/all.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-raw/I281-dh170/mac_review/all.log
nice -n 10 $P asym_throat.py all --runs=$RW/I281-dh170/runs --i230=$RW/I230-dh610 --mutate=offset_in > /Users/nathan/Source/negative-mass-raw/I281-dh170/mac_review/mut_offset_in.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-raw/I281-dh170/mac_review/mut_offset_in.log
wait
