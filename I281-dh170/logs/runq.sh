#!/bin/bash
# usage: runq.sh LABEL "D bR bL h X" ...   one job after the other, each job's log in logs/
# a job whose log already exists is skipped, so two queues can share a list from opposite ends
R=$HOME/Source/negative-mass-raw/I281-dh170
cd ~/Source/negative-mass-i281/notes/wormhole_evolution
label=$1; shift
for spec in "$@"; do
  set -- $spec
  log=$R/logs/job_D$1_R$2_L$3_h$4_X$5.log
  if ! ( set -o noclobber; : > "$log" ) 2>/dev/null; then
    echo "$(date +%T) $label D$1 ($2,$3) h=$4 X=$5 skipped, log exists" >> $R/logs/queue_$label.txt
    continue
  fi
  OMP_NUM_THREADS=1 nice -n 19 ~/Source/negative-mass-venv314/bin/python -u asym_throat.py job --D=$1 --bR=$2 --bL=$3 --h=$4 --X=$5 --out=$R/runs > "$log" 2>&1
  echo "$(date +%T) $label D$1 ($2,$3) h=$4 X=$5 exit $?" >> $R/logs/queue_$label.txt
done
