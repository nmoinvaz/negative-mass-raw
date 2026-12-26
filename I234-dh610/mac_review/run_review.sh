#!/bin/bash
# Coordinator's review rerun of #234 on the Mac: the eigen checks PE, E1, EG and the eignorm mutation, from copies of the
# stored checkpoints, with a portable (not native) release build of the crate at the branch head.
# Usage: run_review.sh WORKTREE SCRATCH
set -u
W=$1; SC=$2; HERE=$(cd "$(dirname "$0")" && pwd); RAWD=$(dirname "$HERE")
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 TR_NICE=10
export TR_BIN=$W/phase2/radial/taylor_radial/target/release/taylor_radial
PY=$HOME/Source/negative-mass/.venv/bin/python
mkdir -p "$SC/eig" "$SC/eignorm" && cp -R "$RAWD/ckpt" "$SC/ckpt"
cd "$W/phase2/radial" || exit 2
( time $PY -I taylor_radial.py --raw="$SC/eig" --ckpt="$SC/ckpt" --only=PE,E1,EG ) > "$HERE/eig.log" 2> "$HERE/eig.err"; echo "eig exit $?" > "$HERE/exits.txt"
( time $PY -I taylor_radial.py --raw="$SC/eignorm" --ckpt="$SC/ckpt" --only=PE,E1 --mutate=eignorm ) > "$HERE/eignorm.log" 2> "$HERE/eignorm.err"; echo "eignorm exit $?" >> "$HERE/exits.txt"
