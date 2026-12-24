#!/bin/bash
# lane.sh ROOT LANE NAME K [NAME K ...]: run the jobs one after the other under nice, one thread
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
R=$1; L=$2; shift 2
cd ~/w254/notes/wormhole_evolution
mkdir -p $R/logs
while [ $# -gt 0 ]; do
  nice -n 10 ~/venv/bin/python static_member.py job $1 $2 $R >> $R/logs/lane_$L.log 2>&1
  echo "$1 $2 rc=$?" >> $R/logs/lane_$L.rc
  shift 2
done
