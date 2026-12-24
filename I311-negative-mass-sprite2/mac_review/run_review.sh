#!/bin/bash
# coordinator's Mac review of #311: derive, the marches from scratch, check, and the n_nodisp control
cd /Users/nathan/Worktrees/negative-mass/wip-i311-eh-area/notes/black_universe
P=/Users/nathan/Source/negative-mass/.venv/bin/python
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
C=/Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i311/out311/raw/I311-negative-mass-sprite2/mac_review/cache
nice -n 10 $P eh_area.py derive > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i311/out311/raw/I311-negative-mass-sprite2/mac_review/derive.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i311/out311/raw/I311-negative-mass-sprite2/mac_review/derive.log
( nice -n 10 $P eh_area.py march mode gam mode+gam --cache=$C > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i311/out311/raw/I311-negative-mass-sprite2/mac_review/march_1.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i311/out311/raw/I311-negative-mass-sprite2/mac_review/march_1.log ) &
( nice -n 10 $P eh_area.py march A0 A0+gam A1R A1R+gam --cache=$C > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i311/out311/raw/I311-negative-mass-sprite2/mac_review/march_2.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i311/out311/raw/I311-negative-mass-sprite2/mac_review/march_2.log ) &
( nice -n 10 $P eh_area.py march A1L A1L+gam G G+gam --cache=$C > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i311/out311/raw/I311-negative-mass-sprite2/mac_review/march_3.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i311/out311/raw/I311-negative-mass-sprite2/mac_review/march_3.log ) &
wait
nice -n 10 $P eh_area.py check --cache=$C > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i311/out311/raw/I311-negative-mass-sprite2/mac_review/check.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i311/out311/raw/I311-negative-mass-sprite2/mac_review/check.log
nice -n 10 $P eh_area.py check --cache=$C --mutate=n_nodisp > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i311/out311/raw/I311-negative-mass-sprite2/mac_review/mut_n_nodisp.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i311/out311/raw/I311-negative-mass-sprite2/mac_review/mut_n_nodisp.log
