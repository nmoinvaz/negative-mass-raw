#!/bin/bash
# After the planted check (PID given) ends: its two mutations (each must be able to fire), then queue worker B.
# Usage: ./launch_mut_then_b.sh PLANTED_PID
HERE=$(cd "$(dirname "$0")" && pwd)
export PY=$HOME/Source/negative-mass-venv314/bin/python OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export NUMBA_CACHE_DIR=/tmp/claude-1000/s/171777348423/scratchpad/nbcache_i45
A=$HOME/Source/negative-mass-i45/notes/ghost_admixture
timeout 36000 tail --pid="$1" -f /dev/null
cd "$A" || exit 2
for m in ghostsign_ham ghostdrop_slice; do
  echo "$(date -Is) start planted mutation $m" >> "$HERE/queue.log"
  nice -n 10 "$PY" -u check_admix.py planted --dx=1e-4 --Lg=0.0125 --Bs=0.10 --outdir="$HERE/planted/dx1e-4" \
      --mutate=$m > "$HERE/planted/mut_$m.log" 2>&1
  echo $? > "$HERE/planted/mut_$m.rc"
  echo "$(date -Is) end planted mutation $m rc=$(cat "$HERE/planted/mut_$m.rc")" >> "$HERE/queue.log"
done
exec "$HERE/launch_I45_gated.sh" list_rest_b.txt
