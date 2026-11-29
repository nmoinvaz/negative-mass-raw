#!/bin/zsh
# usage: run_controls.sh WORKTREE RAWDIR TAG NAME1,NAME2,... [CTLDIR]: the controls by name on the control subset, logs in record/CTLDIR (default ctl_01)
WT=$1; RAW=$2; TAG=$3; NAMES=$4; CD=${5:-ctl_01}
PY=$HOME/Source/negative-mass/.venv/bin/python
mkdir -p $RAW/record/$CD
cd $WT
nice -n 10 $PY -u notes/warp/conical_degeneration.py --skip-baseline --controls=$NAMES --logdir=$RAW/record/$CD > $RAW/record/$CD/controls_$TAG.log 2> $RAW/record/$CD/controls_$TAG.err
echo $? > $RAW/record/$CD/controls_$TAG.rc
