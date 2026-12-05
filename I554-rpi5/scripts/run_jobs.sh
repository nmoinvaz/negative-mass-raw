#!/bin/bash
# usage: run_jobs.sh JOBFILE ; each line: NAME|driver args. Skips a job whose runs/res_NAME.json exists. Waits while the 1-min load is above 3.5.
R=$HOME/Source/negative-mass-raw/I554-rpi5
cd $HOME/Source/negative-mass-i554/phase2/nonradial
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
while IFS='|' read -r NAME ARGS; do
  [ -z "$NAME" ] && continue
  [ -e $R/runs/res_$NAME.json ] && continue
  while [ "$(cut -d' ' -f1 /proc/loadavg | cut -d. -f1)" -ge 4 ]; do sleep 30; done
  timeout 1800 $HOME/Source/negative-mass-venv314/bin/python realaxis554_run.py $ARGS --label=$NAME --out=$R/runs/res_$NAME.json >> $R/logs/res_$NAME.log 2>&1
  echo "res_$NAME exit $?" >> $R/logs/res_$NAME.log
done < "$1"
touch "$1.done"
