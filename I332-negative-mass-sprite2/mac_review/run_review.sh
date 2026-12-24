#!/bin/bash
# Coordinator's rerun on the Mac: the analysis of record and one mutation, from notes/wormhole_evolution of the #332 branch.
cd ~/Worktrees/negative-mass/wip-i332-trajectory/notes/wormhole_evolution
P=~/Source/negative-mass/.venv/bin/python
RAW=~/Source/negative-mass-raw
OUT=$RAW/I332-negative-mass-sprite2/mac_review
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
nice -n 10 $P -I settled_mass_trajectory.py analyze --raw=$RAW --part=record > $OUT/analyze_record.log 2>&1; echo "analyze record exit $?" | tee $OUT/exits.txt
nice -n 10 $P -I settled_mass_trajectory.py analyze --raw=$RAW --part=controls --mutate=sign_flip --baseline=$RAW/I332-negative-mass-sprite2/dev/controls_base.2.log > $OUT/mut_sign_flip.log 2>&1; echo "sign_flip exit $?" | tee -a $OUT/exits.txt
