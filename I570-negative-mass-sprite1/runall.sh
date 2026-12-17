#!/bin/bash
# usage: runall.sh script mut...   ; runs sequentially, logs exit codes
cd ~/w570/phase2/nonradial
RAW=~/out570/raw/I570-negative-mass-sprite1
script=$1; shift
for m in "$@"; do
  if [ "$m" = nominal ]; then args=""; else args="--mutate=$m"; fi
  start=$(date +%s)
  nice -n 10 ~/venv/bin/python $script.py $( [ $script = energy569_identity ] && echo --cache=/tmp ) $args > $RAW/logs/${script}_${m}.log 2>&1
  rc=$?
  echo "$script $m exit=$rc secs=$(( $(date +%s)-start ))" >> $RAW/logs/exitcodes.txt
done
