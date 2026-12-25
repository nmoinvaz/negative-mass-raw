#!/bin/bash
# Coordinator's review rerun of #335 on the Mac: check and check --mutate=f0_W on a copy of the stored lines.
# Usage: run_review.sh WORKTREE LINES_COPY
set -u
W=$1; L=$2; HERE=$(cd "$(dirname "$0")" && pwd)
PY=$HOME/Source/negative-mass/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
cd "$W/notes/black_universe" || exit 2
( time nice -n 10 $PY -u static_amplitude.py check --cache="$L" ) > "$HERE/check.log" 2>&1; echo "check exit $?" > "$HERE/exits.txt"
( time nice -n 10 $PY -u static_amplitude.py check --cache="$L" --mutate=f0_W ) > "$HERE/mut_f0_W.log" 2>&1; echo "f0_W exit $?" >> "$HERE/exits.txt"
