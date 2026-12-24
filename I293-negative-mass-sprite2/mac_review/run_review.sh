#!/bin/bash
# coordinator's Mac review of #293: the record, the flat plant and the zksign control, into a fresh out dir
cd /Users/nathan/Worktrees/negative-mass/wip-i293-zserve/phase2/nonradial
P=/Users/nathan/Source/negative-mass/.venv/bin/python
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
RAW=/Users/nathan/Source/negative-mass-raw
O=/Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i293/out293/raw/I293-negative-mass-sprite2/mac_review/out
mkdir -p $O
nice -n 10 $P recount_i293.py --raw=$RAW --out-dir=$O > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i293/out293/raw/I293-negative-mass-sprite2/mac_review/record.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i293/out293/raw/I293-negative-mass-sprite2/mac_review/record.log
nice -n 10 $P recount_i293.py --raw=$RAW --out-dir=$O --flat > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i293/out293/raw/I293-negative-mass-sprite2/mac_review/flat.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i293/out293/raw/I293-negative-mass-sprite2/mac_review/flat.log
nice -n 10 $P recount_i293.py --raw=$RAW --out-dir=$O --mutate=zksign > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i293/out293/raw/I293-negative-mass-sprite2/mac_review/mut_zksign.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i293/out293/raw/I293-negative-mass-sprite2/mac_review/mut_zksign.log
