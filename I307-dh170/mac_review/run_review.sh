#!/bin/bash
# Coordinator's rerun on the Mac: plants, the 14 traced points and the state scan without the controls, then the control im-zero.
cd ~/Worktrees/negative-mass/wip-i307-pair-check/notes/warp
R=~/Source/negative-mass-raw/I307-dh170
OUT=$R/mac_review
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
U="uv run --no-project --python $HOME/Source/negative-mass/.venv/bin/python --with gmpy2==2.3.2 --with mpmath==1.3.0 --with sympy --with numpy python"
s=$(date +%s); nice -n 10 $U pair_check.py --raw=$R --jobs=2 --no-controls --dump=$OUT/full --graph=$OUT/pair_check.svg > $OUT/pair_check_output.txt 2> $OUT/full.err; e=$?
echo "full --no-controls exit $e, $(( $(date +%s) - s )) s" | tee $OUT/exits.txt
s=$(date +%s); nice -n 10 $U pair_check.py --raw=$R --jobs=2 --mutate=im-zero > $OUT/mut_im-zero.txt 2> $OUT/mut_im-zero.err; e=$?
echo "mutate=im-zero exit $e, $(( $(date +%s) - s )) s" | tee -a $OUT/exits.txt
