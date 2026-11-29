#!/bin/bash
# usage: launch_record.sh N [script args]   runs the script of record, never overwrites logs/run_N.log
N=$1; shift
RAW=$HOME/Source/negative-mass-raw/I375-rpi5
PY=$HOME/Source/negative-mass-venv314/bin/python
LOG=$RAW/logs/run_$N.log
[ -e "$LOG" ] && { echo "$LOG exists"; exit 1; }
cd $HOME/Source/negative-mass-i375
git rev-parse HEAD > "$RAW/logs/run_$N.sha"
git status --short notes/warp/conical_series_radius.py >> "$RAW/logs/run_$N.sha"
sha256sum notes/warp/conical_series_radius.py notes/warp/det_classify.py >> "$RAW/logs/run_$N.sha"
/usr/bin/time -v -o "$RAW/logs/run_$N.time" nice -n 10 env OMP_NUM_THREADS=1 $PY notes/warp/conical_series_radius.py "$@" > "$LOG" 2> "$RAW/logs/run_$N.err"
echo $? > "$RAW/logs/run_$N.rc"
