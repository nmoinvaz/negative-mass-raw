#!/bin/bash
# Queue worker of I505-rpi5 (negative-mass issue 502) on rpi5.   Usage: scripts/launch_I505.sh LISTFILE     (a second copy on another list shares the folders)
# LISTFILE (in this folder's lists/) has one job per line:  name|command.  Each job runs at nice 10 with one thread, log in logs/<name>.log, exit status in
# done/<name>.rc, and is skipped if done/<name>.rc exists or logs/<name>.log exists and is not empty (a log is never overwritten). The next line is taken under flock.
# RAW is left unset on purpose: compact_polar.py reads it as the I6-mac folder (read-only input).
HERE=$(cd "$(dirname "$0")/.." && pwd)
export R505=$HERE NR=$HOME/Source/negative-mass-i505/phase2/nonradial PY=$HOME/Source/negative-mass-venv314/bin/python
export CP_SNAP=$HERE/stars505/snap
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
unset RAW
LIST=$(basename "$1")
cd "$NR" || exit 2
mkdir -p "$R505/done" "$R505/runs" "$R505/logs" "$R505/dev" "$R505/cache"
next() {
  flock "$R505/queue.lock" bash -c '
    cd "$R505"; n=$(cat "qpos.'"$LIST"'" 2>/dev/null || echo 0)
    while line=$(sed -n "$((n+1))p" "lists/'"$LIST"'"); [ -n "$line" ]; do
      n=$((n+1)); name=${line%%|*}
      [ -f "done/$name.rc" ] && continue
      echo $n > "qpos.'"$LIST"'"; echo "$line"; exit 0
    done; echo $n > "qpos.'"$LIST"'"'
}
while job=$(next); [ -n "$job" ]; do
  name=${job%%|*}; cmd=${job#*|}
  if [ -s "$R505/logs/$name.log" ]; then echo "$(date -Is) skip $name: log exists" >> "$R505/queue.log"; echo 3 > "$R505/done/$name.rc"; continue; fi
  echo "$(date -Is) start $name (15-min load $(cut -d' ' -f3 /proc/loadavg))" >> "$R505/queue.log"
  eval "nice -n 10 $cmd" > "$R505/logs/$name.log" 2>&1; rc=$?
  echo $rc > "$R505/done/$name.rc"
  echo "$(date -Is) end $name rc=$rc" >> "$R505/queue.log"
done
