#!/bin/bash
# usage: ctl_queue.sh PREFIX JOBFILE  (each line: NAME|PARTS|EXTRA) ; runs from notes/wormhole_largeD, two at a time, nice 10
PREFIX=$1; JOBS=$2
RAW=$HOME/Source/negative-mass-raw/I316-mac
PY=$HOME/Source/negative-mass/.venv/bin/python
cd $HOME/Source/negative-mass-i316/notes/wormhole_largeD
run_one() {
  IFS='|' read -r NAME PARTS EXTRA <<< "$1"
  MUT=""; [ "$NAME" != "nominal" ] && MUT="--mutate=$NAME"
  nice -n 10 env OMP_NUM_THREADS=1 $PY order8_reduce.py $PARTS $EXTRA $MUT > $RAW/${PREFIX}_$NAME.log 2> $RAW/${PREFIX}_$NAME.err
  echo $? > $RAW/${PREFIX}_$NAME.rc
}
export -f run_one; export PREFIX RAW PY
cat $JOBS | xargs -P ${NPAR:-2} -I{} bash -c 'run_one "{}"'
echo done > $RAW/${PREFIX}_queue.done
