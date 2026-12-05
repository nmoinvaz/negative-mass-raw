#!/bin/bash
# Queue worker of I552-rpi5 (negative-mass issue 552) on rpi5.   Usage: scripts/launch_I552.sh LISTFILE     (a second copy on another list shares the folders)
# LISTFILE (in this folder's lists/) has one job per line:  name|command.  Each job runs at nice 10 with one thread, log in logs/<name>.log, exit status in
# done/<name>.rc, and is skipped if done/<name>.rc exists or logs/<name>.log exists and is not empty (a log is never overwritten). The next line is taken under flock.
# A job whose first token is `after:NAME1,NAME2` waits (at most 6 h) until done/NAME1.rc and done/NAME2.rc exist.
# RAW is left unset on purpose: compact_polar.py reads it as the I6-mac folder (read-only input).
HERE=$(cd "$(dirname "$0")/.." && pwd)
export R552=$HERE R518=$HERE NR=$HOME/Source/negative-mass-i552/phase2/nonradial PY=$HOME/Source/negative-mass-venv314/bin/python
export CP_SNAP=$HERE/stars552/snap
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
unset RAW
LIST=$(basename "$1")
cd "$NR" || exit 2
mkdir -p "$R552/done" "$R552/runs" "$R552/logs" "$R552/dev" "$R552/cache"
next() {
  flock "$R552/queue.lock" bash -c '
    cd "$R552"; n=$(cat "qpos.'"$LIST"'" 2>/dev/null || echo 0)
    while line=$(sed -n "$((n+1))p" "lists/'"$LIST"'"); [ -n "$line" ]; do
      n=$((n+1)); name=${line%%|*}
      [ -f "done/$name.rc" ] && continue
      echo $n > "qpos.'"$LIST"'"; echo "$line"; exit 0
    done; echo $n > "qpos.'"$LIST"'"'
}
while job=$(next); [ -n "$job" ]; do
  name=${job%%|*}; cmd=${job#*|}
  case $cmd in after:*)
    deps=${cmd%% *}; deps=${deps#after:}; cmd=${cmd#* }; n=0
    for d in ${deps//,/ }; do until [ -f "$R552/done/$d.rc" ]; do n=$((n+1)); [ $n -gt 1080 ] && break; sleep 20; done; done;;
  esac
  if [ -s "$R552/logs/$name.log" ]; then echo "$(date -Is) skip $name: log exists" >> "$R552/queue.log"; echo 3 > "$R552/done/$name.rc"; continue; fi
  echo "$(date -Is) start $name (15-min load $(cut -d' ' -f3 /proc/loadavg))" >> "$R552/queue.log"
  eval "nice -n 10 $cmd" > "$R552/logs/$name.log" 2>&1; rc=$?
  echo $rc > "$R552/done/$name.rc"; echo "$name exit $rc" >> "$R552/logs/$name.log"
  echo "$(date -Is) end $name rc=$rc" >> "$R552/queue.log"
done
