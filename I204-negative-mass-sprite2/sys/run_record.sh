#!/bin/bash
# run of record of #204: four stages in parallel (one process each), nice 10, one offgrid at a time per stage
# usage: run_record.sh STAGE ONLY [extra args]
cd ~/w204
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
R=~/out204/raw/I204-negative-mass-sprite2
stage=$1; only=$2; shift 2
t0=$(date +%s)
nice -n 10 ~/venv/bin/python notes/warp/conical_offgrid.py --below --nobuild --no-controls --only=$only --dump=$R/dump_$stage "$@" > $R/run_$stage.log 2>&1
echo $? > $R/run_$stage.rc
echo "$(( $(date +%s) - t0 )) s" > $R/run_$stage.time
