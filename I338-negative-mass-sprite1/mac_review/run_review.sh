#!/bin/bash
# Coordinator's rerun on the Mac: the classes stage at the five members with a fresh cache, then s_shift at c = -0.5.
cd ~/Worktrees/negative-mass/wip-i338-classes/notes/black_universe
OUT=~/Source/negative-mass-raw/I338-negative-mass-sprite1/mac_review
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=$TMPDIR/i338_numba
P="nice -n 10 $HOME/Source/negative-mass/.venv/bin/python static_c1_classes.py"
mkdir -p $TMPDIR/i338_cache
s=$(date +%s)
for c in -10 -3 -0.5 -0.1 -0.01; do $P check --stage=classes --members=$c --cache=$TMPDIR/i338_cache > $OUT/classes_$c.log 2> $OUT/classes_$c.err & done; wait
echo "classes done, $(( $(date +%s) - s )) s; exits: $(for c in -10 -3 -0.5 -0.1 -0.01; do grep -c '^\[FAIL' $OUT/classes_$c.log; done | tr '\n' ' ')(FAIL lines per member)" | tee $OUT/exits.txt
$P check --stage=classes --members=-0.5 --cache=$TMPDIR/i338_cache --mutate=s_shift --keep-going > $OUT/mut_s_shift.log 2> $OUT/mut_s_shift.err; echo "s_shift exit $?" | tee -a $OUT/exits.txt
