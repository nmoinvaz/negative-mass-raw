#!/bin/bash
# coordinator's Mac review of #279: fresh warm of the five items, check, and the t_unit mutation
cd /Users/nathan/Worktrees/negative-mass/wip-i279-late-growth
P=/Users/nathan/Source/negative-mass/.venv/bin/python
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for nm in G R O1 mode gauge; do
  ( nice -n 10 $P notes/black_universe/late_growth.py warm --cache=/Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i279/out279/raw/I279-negative-mass-sprite1/mac_review/cache --items=$nm > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i279/out279/raw/I279-negative-mass-sprite1/mac_review/warm_$nm.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i279/out279/raw/I279-negative-mass-sprite1/mac_review/warm_$nm.log ) &
done
wait
nice -n 10 $P notes/black_universe/late_growth.py check --cache=/Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i279/out279/raw/I279-negative-mass-sprite1/mac_review/cache > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i279/out279/raw/I279-negative-mass-sprite1/mac_review/check.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i279/out279/raw/I279-negative-mass-sprite1/mac_review/check.log
nice -n 10 $P notes/black_universe/late_growth.py check --cache=/Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i279/out279/raw/I279-negative-mass-sprite1/mac_review/cache --hs=0.005,0.0025,0.00125 --mutate=t_unit > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i279/out279/raw/I279-negative-mass-sprite1/mac_review/mut_t_unit.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i279/out279/raw/I279-negative-mass-sprite1/mac_review/mut_t_unit.log
