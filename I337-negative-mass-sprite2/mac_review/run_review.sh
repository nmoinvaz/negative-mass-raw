#!/bin/bash
# Coordinator's review rerun of #337 on the Mac: chart_anchor.py check, and check --mutate=guard_off.
# Usage: run_review.sh WORKTREE
set -u
W=$1; HERE=$(cd "$(dirname "$0")" && pwd)
PY=$HOME/Source/negative-mass/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
cd "$W/notes/black_universe" || exit 2
nice -n 10 $PY chart_anchor.py check > "$HERE/check.log" 2>&1; echo "check exit $?" > "$HERE/exits.txt"
nice -n 10 $PY chart_anchor.py check --mutate=guard_off > "$HERE/mut_guard_off.log" 2>&1; echo "guard_off exit $?" >> "$HERE/exits.txt"
