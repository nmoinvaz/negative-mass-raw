#!/bin/bash
# Queue B of #113: alpha 1.5 ladder, the two mutations, the selftest. Run from phase2/radial/ of the worktree.
R=$HOME/Source/negative-mass-raw/I113-rpi5
I10=$HOME/Source/negative-mass-raw/I10-rpi5
PY=$HOME/Source/negative-mass-venv314/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
run() { name=$1; shift; /usr/bin/time -v nice -n 10 $PY phantom_fd.py "$@" > $R/$name.log 2> $R/$name.time; echo "$name exit $?" >> $R/exit_codes.txt; }
run ladder_1.5 $I10/snap $I10/modes.jsonl $R/ladder_1.5.json --alphas 1.5 --ns 250,400,550,800 --cache=$R/fd_wall.jsonl
run mutate_eps $I10/snap $I10/modes.jsonl $R/mutate_eps.json --alphas 2.0,3.0 --ns 250,400,550 --mutate=eps --cache=$R/fd_wall.jsonl
run mutate_oldgrid $I10/snap $I10/modes.jsonl $R/mutate_oldgrid.json --alphas 2.0,3.0 --ns 250,400,550 --mutate=oldgrid --cache=$R/fd_wall.jsonl
run selftest --selftest --snap $I10/snap
