#!/bin/bash
# Queue worker with the compute budget of I567-rpi5 (negative-mass issue 567) on rpi5.   Usage: scripts/launch_I567.sh LISTFILE     (a second copy on another list shares the folders)
# LISTFILE (in this folder's lists/) has one job per line:  name|command.  Each job runs at nice 10 with one thread, log in logs/<name>.log, exit status in
# done/<name>.rc, and is skipped if done/<name>.rc exists or logs/<name>.log exists and is not empty (a log is never overwritten). The next line is taken under flock.
# A job whose first token is `after:NAME1,NAME2` waits (at most 6 h) until done/NAME1.rc and done/NAME2.rc exist; `afterok:` also needs every rc to be 0, otherwise the job is not run and gets rc 4 and a log saying so.
# A job starts only while the 1-minute load is below 4 (the machine is shared); nothing is stopped or killed because of load or memory.
# RAW is left unset on purpose: compact_polar.py reads it as the I6-mac folder (read-only input).
HERE=$(cd "$(dirname "$0")/.." && pwd)
export R567=$HERE R559=$HERE NR=$HOME/Source/negative-mass-i567/phase2/nonradial PY=$HOME/Source/negative-mass-venv314/bin/python
export R527=$HERE R520=$HERE R517=$HERE R518=$HERE R552=$HERE R512=$HERE R505=$HERE I556_RAW=$HERE R558=$HERE
export CP_SNAP=$HERE/stars559/snap
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
unset RAW
LIST=$(basename "$1")
cd "$NR" || exit 2
mkdir -p "$R567/done" "$R567/runs" "$R567/runs554" "$R567/logs" "$R567/dev" "$R567/cache"
next() {
  flock "$R567/queue.lock" bash -c '
    cd "$R567"; n=$(cat "qpos.'"$LIST"'" 2>/dev/null || echo 0)
    while line=$(sed -n "$((n+1))p" "lists/'"$LIST"'"); [ -n "$line" ]; do
      n=$((n+1)); name=${line%%|*}
      [ -f "done/$name.rc" ] && continue
      echo $n > "qpos.'"$LIST"'"; echo "$line"; exit 0
    done; echo $n > "qpos.'"$LIST"'"'
}
while job=$(next); [ -n "$job" ]; do
  name=${job%%|*}; cmd=${job#*|}
  case $cmd in
  after:*)
    deps=${cmd%% *}; deps=${deps#after:}; cmd=${cmd#* }; n=0
    for d in ${deps//,/ }; do until [ -f "$R567/done/$d.rc" ]; do n=$((n+1)); [ $n -gt 1080 ] && break; sleep 20; done; done;;
  afterok:*)
    deps=${cmd%% *}; deps=${deps#afterok:}; cmd=${cmd#* }; n=0; blocked=
    for d in ${deps//,/ }; do
      until [ -f "$R567/done/$d.rc" ]; do n=$((n+1)); [ $n -gt 1080 ] && break; sleep 20; done
      [ "$(cat "$R567/done/$d.rc" 2>/dev/null)" = 0 ] || blocked="$blocked $d"
    done
    if [ -n "$blocked" ]; then
      echo "blocked: dependency did not exit 0:$blocked" > "$R567/logs/$name.log"; echo 4 > "$R567/done/$name.rc"
      echo "$(date -Is) blocked $name by$blocked" >> "$R567/queue.log"; continue
    fi;;
  esac
  if [ -s "$R567/logs/$name.log" ]; then echo "$(date -Is) skip $name: log exists" >> "$R567/queue.log"; echo 3 > "$R567/done/$name.rc"; continue; fi
  until [ "$(cut -d' ' -f1 /proc/loadavg | cut -d. -f1)" -lt 4 ]; do sleep 30; done
  case $name in
  verdict_*|keys_*|gate*|sgate*|final_*) ;;                      # closing jobs of seconds are not starved by the budget
  *) used=$(python3 "$R567/scripts/compute_used.py" "$R567/queue.log" | tail -1 | awk '{print $3}')
     if awk -v u="$used" 'BEGIN{exit !(u+2.0>=8.0)}'; then
       echo "budget: counted compute $used h + 2.0 h dev bound >= 8.0 h; job not started" > "$R567/logs/$name.log"; echo 5 > "$R567/done/$name.rc"
       echo "$(date -Is) budget-skip $name (counted $used h)" >> "$R567/queue.log"; continue
     fi;;
  esac
  echo "$(date -Is) start $name (1-min load $(cut -d' ' -f1 /proc/loadavg))" >> "$R567/queue.log"
  eval "nice -n 10 $cmd" > "$R567/logs/$name.log" 2>&1; rc=$?
  echo $rc > "$R567/done/$name.rc"; echo "$name exit $rc" >> "$R567/logs/$name.log"
  echo "$(date -Is) end $name rc=$rc" >> "$R567/queue.log"
done
