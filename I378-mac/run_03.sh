#!/bin/sh
# usage: nohup sh run_03.sh > run_03.out 2>&1 &
# rerun of the numeric+PSLQ+table stage and of the two PSLQ controls with PC1's corrected planted coefficients (A11).
# two lanes, nice 10; one log, err and rc per job, never overwritten
RAW="$HOME/Source/negative-mass-raw/I378-mac"
SRC="$HOME/Source/negative-mass-i378/notes/wormhole_largeD"
PY="$HOME/Source/negative-mass/.venv/bin/python"
date -u +%Y-%m-%dT%H:%M:%SZ > "$RAW/run_03_start.txt"
for f in run_03_num.log ctl03_pslq_value.log ctl03_pslq_noz53.log; do
  if [ -e "$RAW/$f" ]; then echo "refusing to overwrite $f"; exit 1; fi
done
(
  cd "$SRC" && nice -n 10 "$PY" order9_reduce.py num pslq table --masters="$RAW/masters_145.json" --masters2="$RAW/masters_150.json" --digits=100 --out="$RAW/table_270_run03.json" --stats="$RAW/stats_270_run03.json" > "$RAW/run_03_num.log" 2> "$RAW/run_03_num.err"
  echo $? > "$RAW/run_03_num.rc"
) &
(
  PREFIX=ctl03 NPAR=1 EXACT="" NODE="" PSLQ="pslq_value pslq_noz53" MASTERS="$RAW/masters_145.json" MASTERS2="$RAW/masters_150.json" sh "$RAW/ctl_queue.sh"
) &
wait
date -u +%Y-%m-%dT%H:%M:%SZ > "$RAW/run_03_end.txt"
