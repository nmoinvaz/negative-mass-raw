#!/bin/bash
# usage: run_jobs.sh JOBFILE [gate]
# Each line: NAME|command   or   NAME@DEP1,DEP2=N|command: waits until runs/DEP.rc exist; DEP=N also requires that exit status
# (a failed requirement writes runs/NAME.rc = 99 and skips the job). The driver reads a dependency's json itself.
# The command may use $PY, $R, $OUT (= runs/NAME.json). Runs in the worktree's phase2/nonradial. A job whose runs/NAME.rc or
# runs/NAME.start exists is skipped. A log is appended to, never overwritten; its last line is `NAME exit N`.
# With `gate` a job starts only when the 5-minute load average is below 4 (the second slot of the shared machine).
R=${I560_RAW:-$HOME/Source/negative-mass-raw/I560-rpi5}
PY=$HOME/Source/negative-mass-venv314/bin/python
export PY R I560_RAW=$R
cd $HOME/Source/negative-mass-i560/phase2/nonradial || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
while IFS='|' read -r HEAD CMD; do
  [ -z "$HEAD" ] && continue
  case "$HEAD" in \#*) continue;; esac
  NAME=${HEAD%%@*}; DEPS=""; [ "$HEAD" != "$NAME" ] && DEPS=${HEAD#*@}
  exec 9>$R/runs/queue.lock; flock 9
  if [ -e $R/runs/$NAME.rc ] || [ -e $R/runs/$NAME.start ]; then flock -u 9; continue; fi
  date +%FT%T > $R/runs/$NAME.start
  flock -u 9
  SKIP=""
  for D in ${DEPS//,/ }; do
    DN=${D%%=*}; WANT=""; [ "$D" != "$DN" ] && WANT=${D#*=}
    while [ ! -e $R/runs/$DN.rc ]; do sleep 30; done
    if [ -n "$WANT" ] && [ "$(cat $R/runs/$DN.rc)" != "$WANT" ]; then SKIP="$DN exit $(cat $R/runs/$DN.rc), wanted $WANT"; fi
  done
  if [ -n "$SKIP" ]; then echo 99 > $R/runs/$NAME.rc; echo "$NAME skipped: $SKIP" >> $R/logs/$NAME.log; echo "$NAME exit 99" >> $R/logs/$NAME.log; continue; fi
  if [ "$2" = gate ]; then
    while [ "$(cut -d' ' -f2 /proc/loadavg | cut -d. -f1)" -ge 4 ]; do sleep 60; done
  fi
  export OUT=$R/runs/$NAME.json
  nice -n 10 bash -c "timeout 7200 $CMD" < /dev/null >> $R/logs/$NAME.log 2>&1
  echo $? > $R/runs/$NAME.rc
  echo "$NAME exit $(cat $R/runs/$NAME.rc)" >> $R/logs/$NAME.log
done < "$1"
touch "$1.done.$$"
