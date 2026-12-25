#!/bin/bash
# Coordinator's review rerun of #361 on the Mac: `check --M 3 --k0` and `check --M 3 --mutate=omega1x`, CLD read only
# from a local clone at 4a0f3829b. Usage: run_review.sh WORKTREE CLD_CLONE
set -u
W=$1; export CLD_CLONE=$2; HERE=$(cd "$(dirname "$0")" && pwd)
PY=$HOME/Source/negative-mass/.venv/bin/python
export RAW34=$HOME/Source/negative-mass-raw/I34-mac PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd "$W/notes/wormhole_next" || exit 2
nice -n 10 $PY mu_first_order.py check --M 3 --k0 --out "$HERE/check_M3.jsonl" > "$HERE/check_M3.log" 2>&1; echo "check M3 exit $?" > "$HERE/exits.txt"
nice -n 10 $PY mu_first_order.py check --M 3 --mutate=omega1x --out "$HERE/mut_omega1x_M3.jsonl" > "$HERE/mut_omega1x_M3.log" 2>&1; echo "omega1x M3 exit $?" >> "$HERE/exits.txt"
