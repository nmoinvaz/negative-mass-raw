#!/bin/bash
# coordinator's Mac review of #288: the default checks but TS in one invocation, then --mutate=wide_table
cd /Users/nathan/Worktrees/negative-mass/wip-i288-lib-table/phase2/nonradial
P=/Users/nathan/Source/negative-mass/.venv/bin/python
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
nice -n 10 $P taylor_polar.py --features=none --only=T1,T2,R1,P1,P0,P2,S1,S2,S3,T3,A2,A6,A4,A5,L1,V1,V2,V3,V4 > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i288/out288/raw/I288-negative-mass-sprite2/mac_review/checks.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i288/out288/raw/I288-negative-mass-sprite2/mac_review/checks.log
nice -n 10 $P taylor_polar.py --features=none --mutate=wide_table > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i288/out288/raw/I288-negative-mass-sprite2/mac_review/mut_wide_table.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i288/out288/raw/I288-negative-mass-sprite2/mac_review/mut_wide_table.log
