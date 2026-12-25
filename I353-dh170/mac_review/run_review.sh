#!/bin/bash
# Coordinator's review rerun of #353 on the Mac: the l = 5 replay from a read-only copy of the stored record,
# the notag mutation on it, and check_i353.py on the branch's four outputs.
# Usage: run_review.sh WORKTREE SCRATCH
set -u
W=$1; SC=$2; HERE=$(cd "$(dirname "$0")" && pwd); RAWD=$(dirname "$HERE")
PY=$HOME/Source/negative-mass/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
mkdir -p "$SC" && cp "$RAWD/../I114-win/convergence_l5_w0.7603.partial.csv" "$SC/" && chmod a-w "$SC/convergence_l5_w0.7603.partial.csv"
shasum -a 256 "$SC/convergence_l5_w0.7603.partial.csv" > "$HERE/l5_sha_before.txt"
cd "$W/phase2/nonradial" || exit 2
PARTIAL_DIR=$SC GAMS=0.001,0.03,0.3,1,3,10,40,137,300,1000,6000 nice -n 10 $PY -I convergence.py 5 --replay > "$HERE/replay_l5.out" 2> "$HERE/replay_l5.err"; echo "replay l5 exit $?" > "$HERE/exits.txt"
PARTIAL_DIR=$SC GAMS=0.001,0.03,0.3,1,3,10,40,137,300,1000,6000 nice -n 10 $PY -I convergence.py 5 --replay --mutate=notag > "$HERE/replay_l5_notag.out" 2> "$HERE/replay_l5_notag.err"; echo "replay l5 notag exit $?" >> "$HERE/exits.txt"
shasum -a 256 "$SC/convergence_l5_w0.7603.partial.csv" > "$HERE/l5_sha_after.txt"
cd "$RAWD" && NEW="$W/phase2/nonradial" $PY -I check_i353.py check > "$HERE/check.out" 2>&1; echo "check exit $?" >> "$HERE/exits.txt"
