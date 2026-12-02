#!/bin/bash
# Queue worker of I517-rpi5 (negative-mass issue 517) on rpi5.   Usage: scripts/launch_I517.sh LISTFILE     (a second copy on another list shares the folders)
# LISTFILE (in this folder's lists/) has one job per line:  name|command.  Each job runs at nice 10 with one thread, log in logs/<name>.log, exit status in
# done/<name>.rc, and is skipped if done/<name>.rc exists or logs/<name>.log exists and is not empty (a log is never overwritten). The next line is taken under flock.
# RAW is left unset on purpose: compact_polar.py reads it as the I6-mac folder (read-only input).
HERE=$(cd "$(dirname "$0")/.." && pwd)
export R517=$HERE NR=$HOME/Source/negative-mass-i517/phase2/nonradial PY=$HOME/Source/negative-mass-venv314/bin/python
export CP_SNAP=$HERE/stars517/snap
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
unset RAW
LIST=$(basename "$1")
cd "$NR" || exit 2
mkdir -p "$R517/done" "$R517/runs" "$R517/logs" "$R517/dev" "$R517/cache"
next() {
  flock "$R517/queue.lock" bash -c '
    cd "$R517"; n=$(cat "qpos.'"$LIST"'" 2>/dev/null || echo 0)
    while line=$(sed -n "$((n+1))p" "lists/'"$LIST"'"); [ -n "$line" ]; do
      n=$((n+1)); name=${line%%|*}
      [ -f "done/$name.rc" ] && continue
      echo $n > "qpos.'"$LIST"'"; echo "$line"; exit 0
    done; echo $n > "qpos.'"$LIST"'"'
}
while job=$(next); [ -n "$job" ]; do
  name=${job%%|*}; cmd=${job#*|}
  if [ -s "$R517/logs/$name.log" ]; then echo "$(date -Is) skip $name: log exists" >> "$R517/queue.log"; echo 3 > "$R517/done/$name.rc"; continue; fi
  echo "$(date -Is) start $name (15-min load $(cut -d' ' -f3 /proc/loadavg))" >> "$R517/queue.log"
  eval "nice -n 10 $cmd" > "$R517/logs/$name.log" 2>&1; rc=$?
  echo $rc > "$R517/done/$name.rc"
  echo "$(date -Is) end $name rc=$rc" >> "$R517/queue.log"
done
