#!/bin/bash
# Coordinator's review rerun of #351 on the Mac: the record stage and its flip_source mutation.
# Usage: run_review.sh WORKTREE CACHE_COPY CACHE_COPY_MUT   (copies of ../cache, so the raw cache is never written)
set -u
W=$1; C=$2; CM=$3; HERE=$(cd "$(dirname "$0")" && pwd)
PY=$HOME/Source/negative-mass/.venv/bin/python
cd "$W/notes/wormhole_evolution" || exit 2
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
( time nice -n 10 $PY pulse_response_d6.py record --cache="$C" ) > "$HERE/record.log" 2>&1; echo "record exit $?" >> "$HERE/exits.txt"
( time nice -n 10 $PY pulse_response_d6.py record --cache="$CM" --mutate=flip_source ) > "$HERE/record_flip_source.log" 2>&1; echo "record flip_source exit $?" >> "$HERE/exits.txt"
