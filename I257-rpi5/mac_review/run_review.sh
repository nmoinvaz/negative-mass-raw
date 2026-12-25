#!/bin/bash
# Coordinator's review rerun of #257 on the Mac: analyze on the stored runs, and analyze --mutate=flux_sign.
# Usage: run_review.sh WORKTREE
set -u
W=$1; HERE=$(cd "$(dirname "$0")" && pwd); RAWROOT=$(cd "$HERE/../.." && pwd)
PY=$HOME/Source/negative-mass/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd "$W/notes/wormhole_evolution" || exit 2
nice -n 10 $PY constraint_flux.py analyze --i226="$RAWROOT/I226-rpi5" --raw="$RAWROOT/I257-rpi5/runs" > "$HERE/analyze.log" 2>&1; echo "analyze exit $?" > "$HERE/exits.txt"
nice -n 10 $PY constraint_flux.py analyze --i226="$RAWROOT/I226-rpi5" --raw="$RAWROOT/I257-rpi5/runs" --mutate=flux_sign > "$HERE/analyze_flux_sign.log" 2>&1; echo "flux_sign exit $?" >> "$HERE/exits.txt"
