#!/bin/bash
# usage: run_jobs.sh JOBFILE   (one "name|command" per line; commands run in the worktree's general/ with $PY)
# each job: output in rerun/<name>.out, last line "exit <rc>, <seconds> s"; a job with rerun/<name>.rc is skipped
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
RAW=$HOME/Source/negative-mass-raw/I28-rpi5
GEN=$HOME/Source/negative-mass-i28/notes/wormhole_largeD/general
PY=$HOME/Source/negative-mass-venv314/bin/python
cd "$GEN" || exit 2
while IFS='|' read -r name cmd; do
  [ -z "$name" ] && continue
  case "$name" in \#*) continue;; esac
  [ -f "$RAW/rerun/$name.rc" ] && continue
  s=$(date +%s)
  echo "$(date +%T) start $name" >> "$RAW/queue.log"
  ( eval "nice -n 10 $cmd" ) > "$RAW/rerun/$name.out" 2>&1
  rc=$?
  echo "exit $rc, $(( $(date +%s) - s )) s" >> "$RAW/rerun/$name.out"
  echo $rc > "$RAW/rerun/$name.rc"
  echo "$(date +%T) end $name rc=$rc" >> "$RAW/queue.log"
done < "$1"
echo "$(date +%T) queue done: $1" >> "$RAW/queue.log"
