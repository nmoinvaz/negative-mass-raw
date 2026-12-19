#!/bin/bash
# Gated queue worker of the CFL reruns of the outcome map (#46).   Usage: ./launch_map_gated.sh LISTFILE    (LISTFILE in this folder: one job name per line)
# jobs.txt has one `name|arguments of omap.py job` per line. Before each job, under one lock shared by all workers, the worker:
#   stops the queue (writes STOP_W, starts nothing more) if a stored run of the map classifies W;
#   counts this task's omap.py / check_omap.py processes ("mine") and reads the 1-minute load average ("load1"):
#     mine = 0                                 start at once;
#     mine < 3 and load1 - mine < 1            start (choptuik-large-d and the other runners are idle);
#     otherwise                                wait (checked once a minute).
# Log in <name>.log, exit status in done/<name>.rc (a job with an rc is skipped), starts and ends in queue.log.
HERE=$(cd "$(dirname "$0")" && pwd)
export PY=$HOME/Source/negative-mass-venv314/bin/python
export A=$HOME/Source/negative-mass-i46/notes/ghost_admixture
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export NUMBA_CACHE_DIR=/tmp/claude-1000/s/245207822336/scratchpad/nbcache_i46
export LIST=$(basename "$1") HERE
cd "$A" || exit 2
next() {
  flock "$HERE/queue.lock" bash -c '
    cd "$HERE"; n=$(cat "qpos.$LIST" 2>/dev/null || echo 0)
    while name=$(sed -n "$((n+1))p" "$LIST"); [ -n "$name" ]; do
      n=$((n+1))
      [ -f "done/$name.rc" ] && continue
      echo $n > "qpos.$LIST"; echo "$name"; exit 0
    done; echo $n > "qpos.$LIST"'
}
while name=$(next); [ -n "$name" ]; do
  line=$(grep "^$name|" "$HERE/jobs.txt") || { echo "$(date -Is) no job $name in jobs.txt" >> "$HERE/queue.log"; continue; }
  args=$(echo "$line" | cut -d'|' -f2)
  exec 9> "$HERE/gate.lock"; waited=0
  while true; do
    flock 9
    if [ -f "$HERE/STOP_W" ]; then echo "$(date -Is) STOP_W present, not starting $name" >> "$HERE/queue.log"; exit 3; fi
    w=$(ls "$HERE"/B*_dx*.jsonl 2>/dev/null | xargs -r "$PY" -I omap.py cls | awk '$6=="W"' | head -3)
    if [ -n "$w" ]; then echo "$(date -Is) a stored run classifies W: $w" >> "$HERE/queue.log"; echo "$w" > "$HERE/STOP_W"; exit 3; fi
    mine=$(pgrep -fc "^$PY (-u |-I )?(omap|check_omap)\.py"); load1=$(cut -d' ' -f1 /proc/loadavg)
    if [ "$mine" -eq 0 ]; then why=""; break
    elif [ "$mine" -lt 3 ] && awk -v l="$load1" -v m="$mine" 'BEGIN{exit !(l - m < 1)}'; then why="load1 $load1 - $mine of mine < 1: "; break; fi
    flock -u 9
    [ $waited -eq 0 ] && echo "$(date -Is) waiting to start $name: $mine of mine running, load1 $load1" >> "$HERE/queue.log"
    waited=1; sleep 60
  done
  echo "$(date -Is) ${why}start $name: omap.py $args" >> "$HERE/queue.log"
  eval "nice -n 10 \"$PY\" -I omap.py $args" > "$HERE/$name.log" 2>&1 9>&- &
  pid=$!; sleep 5; flock -u 9; exec 9>&-
  wait $pid; rc=$?
  echo $rc > "$HERE/done/$name.rc"
  echo "$(date -Is) end $name rc=$rc" >> "$HERE/queue.log"
done
