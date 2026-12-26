#!/bin/bash
# Coordinator's review rerun of #116 on the Mac: the collectors on a copy of the raw folder, the rules and alias controls.
# Usage: run_review.sh WORKTREE RAW_ROOT_COPY   (RAW_ROOT_COPY holds a copy of I116-rpi5). The crate binary is not needed.
set -u
W=$1; RC=$2; HERE=$(cd "$(dirname "$0")" && pwd)
PY=$HOME/Source/negative-mass/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
cd "$W/phase2/nonradial" || exit 2
: > "$HERE/exits.txt"
nice -n 10 $PY near_axis_i116.py --raw="$RC" --collect > "$HERE/collect.log" 2>&1; echo "collect exit $?" >> "$HERE/exits.txt"
nice -n 10 $PY near_axis_dense_i116.py --raw="$RC" --summary > "$HERE/dense_summary.log" 2>&1; echo "dense summary exit $?" >> "$HERE/exits.txt"
nice -n 10 $PY near_axis_dense_i116.py --raw="$RC" --rules > "$HERE/rules.log" 2>&1; echo "rules exit $?" >> "$HERE/exits.txt"
nice -n 10 $PY near_axis_dense_i116.py --raw="$RC" --rules --mutate=ignorethin > "$HERE/rules_ignorethin.log" 2>&1; echo "rules ignorethin exit $?" >> "$HERE/exits.txt"
nice -n 10 $PY near_axis_dense_i116.py --raw="$RC" --alias > "$HERE/alias.log" 2>&1; echo "alias exit $?" >> "$HERE/exits.txt"
nice -n 10 $PY near_axis_dense_i116.py --raw="$RC" --alias --mutate=nowindow > "$HERE/alias_nowindow.log" 2>&1; echo "alias nowindow exit $?" >> "$HERE/exits.txt"
# The note's regeneration (RESULTS.md §5.1, "regenerated from the raw folder by"), run as written from phase2/nonradial with
# negative-mass-raw beside the checkout, wrote regenerated_output.txt: byte-identical to near_axis_i116_output.txt.
