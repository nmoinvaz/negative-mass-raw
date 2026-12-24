#!/bin/bash
# coordinator's Mac review of #290: D = 4 even and D = 5 odd scans, the planted pole, and one control
cd /Users/nathan/Worktrees/negative-mass/wip-i290-second-sheet/notes/wormhole_evolution
P=/Users/nathan/Source/negative-mass/.venv/bin/python
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
job() { n=$1; shift; nice -n 10 $P second_sheet.py run "$@" > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i290/out290/raw/I290-negative-mass-sprite1/mac_review/$n.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite1/i290/out290/raw/I290-negative-mass-sprite1/mac_review/$n.log; }
job ellis_4_even --only=ellis --sector=4,even &
job ellis_5_odd --only=ellis --sector=5,odd &
job sheet_planted --only=sheet,planted &
job mut_first_sheet_4_even --only=ellis --sector=4,even --mutate=first_sheet &
wait
