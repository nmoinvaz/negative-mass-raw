#!/bin/bash
# usage: run_jobs.sh JOBFILE [gate]   each line: NAME|command (uses $PY, $R, $SNAP13, $SNAP11); runs in the worktree's phase2/nonradial.
# Skips a job whose runs/NAME.rc exists. With `gate` a job starts only when the 15-minute load is below 4 (the second slot).
R=$HOME/Source/negative-mass-raw/I555-rpi5
PY=$HOME/Source/negative-mass-venv314/bin/python
SNAP13=$HOME/Source/negative-mass-raw/I6-mac/stars/snap/star_a1.3000.npz
SNAP11=$HOME/Source/negative-mass-raw/I6-mac/stars/snap/star_a1.1000.npz
export PY R SNAP13 SNAP11
cd $HOME/Source/negative-mass-i555/phase2/nonradial || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
while IFS='|' read -r NAME CMD; do
  [ -z "$NAME" ] && continue
  exec 9>$R/runs/queue.lock; flock 9
  [ -e $R/runs/$NAME.rc ] || [ -e $R/runs/$NAME.start ] && { flock -u 9; continue; }
  if [ "$2" = gate ]; then
    while [ "$(cut -d' ' -f3 /proc/loadavg | cut -d. -f1)" -ge 4 ]; do flock -u 9; sleep 60; flock 9; done
  fi
  date +%FT%T > $R/runs/$NAME.start
  flock -u 9
  nice -n 10 bash -c "timeout 7200 $CMD" >> $R/logs/$NAME.log 2>&1
  echo $? > $R/runs/$NAME.rc
  echo "$NAME exit $(cat $R/runs/$NAME.rc)" >> $R/logs/$NAME.log
done < "$1"
touch "$1.done.$$"
