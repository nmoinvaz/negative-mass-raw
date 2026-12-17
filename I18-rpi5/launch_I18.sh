#!/bin/bash
# usage: launch_I18.sh "t1 t2 ..." ; runs the search for each target, nice 10, one thread
RAW=/home/nathan/Source/negative-mass-raw/I18-rpi5
PH=/home/nathan/Source/negative-mass-i18/phase4
PY=/home/nathan/Source/negative-mass-venv314/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd $PH
for t in $1; do
  [ -f $RAW/done/search_$t.rc ] && continue
  echo "$(date -Is) start search_$t" >> $RAW/queue.log
  nice -n 10 $PY scalar_shell18_search.py $t 1 --maxiter=40 --out=$RAW/search_$t.jsonl > $RAW/search_$t.log 2>&1
  echo $? > $RAW/done/search_$t.rc
  echo "$(date -Is) end search_$t rc=$(cat $RAW/done/search_$t.rc)" >> $RAW/queue.log
done
