#!/bin/bash
# usage: launch_record.sh N [script args]   runs the script of record, never overwrites logs/run_N.log
N=$1; shift
RAW=$HOME/Source/negative-mass-raw/I428-rpi5
PY=$HOME/Source/negative-mass-venv314/bin/python
LOG=$RAW/logs/run_$N.log
[ -e "$LOG" ] && { echo "$LOG exists"; exit 1; }
mkdir -p "$RAW/logs/ctl_$N"
cd $HOME/Source/negative-mass-i428
git rev-parse HEAD > "$RAW/logs/run_$N.sha"
sha256sum notes/warp/conical_closure_eta0_ind2.py notes/warp/conical_closure_eta0_ind.py notes/warp/conical_closure_ind.py >> "$RAW/logs/run_$N.sha"
/usr/bin/time -v -o "$RAW/logs/run_$N.time" nice -n 10 env OMP_NUM_THREADS=1 $PY notes/warp/conical_closure_eta0_ind2.py --logdir="$RAW/logs/ctl_$N" "$@" > "$LOG" 2> "$RAW/logs/run_$N.err"
echo $? > "$RAW/logs/run_$N.rc"
