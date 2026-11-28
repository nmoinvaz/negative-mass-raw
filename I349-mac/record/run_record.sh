#!/bin/bash
# runs of record of notes/warp/conical_closure_eta0.py (commit 06c0c84): the baseline, then the 15 controls on two processes
cd ~/Source/negative-mass-i349 || exit 1
RAW=~/Source/negative-mass-raw/I349-mac/record
PY=~/Source/negative-mass/.venv/bin/python
S=notes/warp/conical_closure_eta0.py
A=n-ysign,bes-sum,bes-ode,ser-dr,ser-trunc,ser-prec,tay-a2,tay-even
B=num-g,eb-cross,norm-scale,trunc-drop,sym-sign,zset-add,coord-u
( /usr/bin/time -l nice -n 10 $PY $S --no-controls > $RAW/run_01.log 2> $RAW/run_01.err; echo $? > $RAW/run_01.rc
  /usr/bin/time -l nice -n 10 $PY $S --controls=$A --skip-baseline --logdir=$RAW/ctl_A > $RAW/ctl_A.out 2> $RAW/ctl_A.err; echo $? > $RAW/ctl_A.rc ) &
( /usr/bin/time -l nice -n 10 $PY $S --controls=$B --skip-baseline --logdir=$RAW/ctl_B > $RAW/ctl_B.out 2> $RAW/ctl_B.err; echo $? > $RAW/ctl_B.rc ) &
wait
echo done > $RAW/ALLDONE
