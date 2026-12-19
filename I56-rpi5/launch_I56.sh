#!/bin/bash
# Queue worker of I56-rpi5.   Usage: ./launch_I56.sh LISTFILE     (jobs are lines name|command in jobs.txt)
# Takes the next job of LISTFILE under a lock and starts it when
#   none of this task's scan_canonical / crossing / strongfield processes run (the first process), or
#   fewer than three run and no process whose directory or command line names choptuik runs.
# A wait is logged once in queue.log, the start line gives the load. Checked once a minute. Nothing is ever stopped.
HERE=$(cd "$(dirname "$0")" && pwd)
export RAW=$HERE PY=$HOME/Source/negative-mass-venv314/bin/python
export NR=$HOME/Source/negative-mass-i56/phase2/radial
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export LIST=$(basename -- "$1")
cd "$NR" || exit 2
next() {
  flock "$RAW/queue.lock" bash -c '
    cd "$RAW"; n=$(cat "qpos.$LIST" 2>/dev/null || echo 0)
    while name=$(sed -n "$((n+1))p" "$LIST"); [ -n "$name" ]; do
      n=$((n+1))
      [ -f "done/$name.rc" ] && continue
      echo $n > "qpos.$LIST"; echo "$name"; exit 0
    done; echo $n > "qpos.$LIST"'
}
chop() {  # number of processes that look like choptuik-large-d work
  local p c a n=0
  for p in /proc/[0-9]*; do
    c=$(readlink "$p/cwd" 2>/dev/null) || continue
    a=$(tr '\0' ' ' < "$p/cmdline" 2>/dev/null)
    case "$c $a" in *choptuik*) ;; *) continue;; esac
    case "$(cat "$p/comm" 2>/dev/null)" in claude|node|bash|sh|zsh|sleep|tail|hc|herdr*|ssh*|sshd*|tmux*|screen*) continue;; esac
    n=$((n+1))
  done
  echo $n
}
[ "$1" = "--chop" ] && { chop; exit 0; }
while name=$(next); [ -n "$name" ]; do
  cmd=$(grep "^$name|" "$RAW/jobs.txt" | cut -d'|' -f2-) || true
  [ -n "$cmd" ] || { echo "$(date -Is) no job $name in jobs.txt" >> "$RAW/queue.log"; continue; }
  exec 9> "$RAW/gate.lock"; waited=0
  while true; do
    flock 9
    mine=$(pgrep -fc "^$PY -u (scan_canonical|crossing|strongfield)\.py"); l15=$(cut -d' ' -f3 /proc/loadavg)
    if [ "$mine" -eq 0 ]; then why=""; break; fi
    if [ "$mine" -lt 3 ] && [ "$(chop)" -eq 0 ]; then why="no choptuik process, $mine of mine running, 15-min load $l15: "; break; fi
    flock -u 9
    [ $waited -eq 0 ] && echo "$(date -Is) waiting to start $name: $mine of mine running, choptuik processes $(chop), 15-min load $l15" >> "$RAW/queue.log"
    waited=1; sleep 60
  done
  echo "$(date -Is) ${why}start $name" >> "$RAW/queue.log"
  nice -n 10 bash -c "$cmd" 9>&- &
  pid=$!; sleep 5; flock -u 9; exec 9>&-
  wait $pid; rc=$?
  echo $rc > "$RAW/done/$name.rc"
  echo "$(date -Is) end $name rc=$rc" >> "$RAW/queue.log"
done
