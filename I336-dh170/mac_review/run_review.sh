#!/bin/bash
# Coordinator's review rerun of #336 on the Mac: warm the nine evolutions, then check and check --mutate=J_sign.
# Usage: run_review.sh WORKTREE CACHE
set -u
W=$1; C=$2; HERE=$(cd "$(dirname "$0")" && pwd)
PY=$HOME/Source/negative-mass/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
mkdir -p "$C"; cd "$W/notes/black_universe" || exit 2
( time nice -n 10 $PY planted_yinf.py warm --cache="$C" ) > "$HERE/warm.log" 2>&1; echo "warm exit $?" > "$HERE/exits.txt"
( time nice -n 10 $PY planted_yinf.py check --cache="$C" ) > "$HERE/check.log" 2>&1; echo "check exit $?" >> "$HERE/exits.txt"
( time nice -n 10 $PY planted_yinf.py check --mutate=J_sign --cache="$C" ) > "$HERE/mut_J_sign.log" 2>&1; echo "J_sign exit $?" >> "$HERE/exits.txt"
