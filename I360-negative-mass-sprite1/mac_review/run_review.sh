#!/bin/bash
# Coordinator's review rerun of #360 on the Mac: the M = 3 controls and the coef34 mutation, on #34's refined M = 3
# background as the sprite copied it. CLD read only, a local clone at 4a0f3829b.
# Usage: run_review.sh WORKTREE CLD_CLONE
set -u
W=$1; export CLD_CLONE=$2; HERE=$(cd "$(dirname "$0")" && pwd); RAWD=$(dirname "$HERE")
PY=$HOME/Source/negative-mass/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd "$W/notes/wormhole_next" || exit 2
nice -n 10 $PY mu_inf_stokes7.py check --M 3 --bg "$RAWD/bg_M3_from_I34.json" --r1 0.2 --rtol 1e-12 > "$HERE/check_M3.log" 2>&1; echo "check M3 exit $?" > "$HERE/exits.txt"
nice -n 10 $PY mu_inf_stokes7.py check --M 3 --bg "$RAWD/bg_M3_from_I34.json" --r1 0.2 --rtol 1e-12 --mutate=coef34 > "$HERE/mut_coef34_M3.log" 2>&1; echo "coef34 M3 exit $?" >> "$HERE/exits.txt"
