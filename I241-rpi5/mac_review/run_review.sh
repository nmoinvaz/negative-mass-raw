#!/bin/bash
# Coordinator's review rerun of #241 on the Mac: record, and controls --only=K1 --mutate=shift, on a copy of the
# raw folder (record reuses and may add stored products, so the raw folder itself is not passed).
# Usage: run_review.sh WORKTREE RAW_COPY
set -u
W=$1; RC=$2; HERE=$(cd "$(dirname "$0")" && pwd); RAWROOT=$(cd "$HERE/../.." && pwd)
PY=$HOME/Source/negative-mass/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd "$W/notes/black_universe" || exit 2
( time nice -n 10 $PY evolve_endstate.py record --raw="$RC" --raw217="$RAWROOT/I217-mac/runs" ) > "$HERE/record.log" 2>&1; echo "record exit $?" > "$HERE/exits.txt"
( time nice -n 10 $PY evolve_endstate.py controls --raw="$RC" --raw217="$RAWROOT/I217-mac/runs" --only=K1 --mutate=shift ) > "$HERE/K1_shift.log" 2>&1; echo "K1 shift exit $?" >> "$HERE/exits.txt"
