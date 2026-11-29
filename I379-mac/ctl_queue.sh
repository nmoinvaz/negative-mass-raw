#!/bin/bash
# usage: ctl_queue.sh PREFIX JOBFILE   (each line: NAME|PARTS|EXTRA|MUTATION; empty MUTATION = none); runs from notes/wormhole_largeD, NPAR at a time, nice 10
PREFIX=$1; JOBS=$2
RAW=$HOME/Source/negative-mass-raw/I379-mac
PY=$HOME/Source/negative-mass/.venv/bin/python
cd $HOME/Source/negative-mass-i379/notes/wormhole_largeD
run_one() {
  IFS='|' read -r NAME PARTS EXTRA MUT <<< "$1"
  M=""; [ -n "$MUT" ] && M="--mutate=$MUT"
  F=${PREFIX}_$NAME; case "$NAME" in run_*) F=$NAME;; esac            # run_* jobs keep their own names
  nice -n 10 env OMP_NUM_THREADS=1 $PY omega7_g9.py $PARTS $EXTRA $M > $RAW/$F.log 2> $RAW/$F.err
  echo $? > $RAW/$F.rc
}
export -f run_one; export PREFIX RAW PY
cat $JOBS | xargs -P ${NPAR:-2} -I{} bash -c 'run_one "{}"'
echo done > $RAW/${PREFIX}_queue.done
