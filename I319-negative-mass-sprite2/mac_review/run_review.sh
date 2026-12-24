#!/bin/bash
# coordinator's Mac review of #319: analyze on the raw folders, and the no_gamma control
cd /Users/nathan/Worktrees/negative-mass/wip-i319-fitq-rms/notes/wormhole_evolution
P=/Users/nathan/Source/negative-mass/.venv/bin/python
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
RAW=/Users/nathan/Source/negative-mass-raw
( nice -n 10 $P fitq_rms.py analyze --raw=$RAW > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i319/out319/raw/I319-negative-mass-sprite2/mac_review/analyze.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i319/out319/raw/I319-negative-mass-sprite2/mac_review/analyze.log ) &
( nice -n 10 $P fitq_rms.py analyze --raw=$RAW --mutate=no_gamma > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i319/out319/raw/I319-negative-mass-sprite2/mac_review/mut_no_gamma.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i319/out319/raw/I319-negative-mass-sprite2/mac_review/mut_no_gamma.log ) &
wait
