#!/bin/zsh
# usage: run_record.sh WORKTREE RAWDIR SIDE N   (SIDE = plus or minus): the member-sides of one side, resumable
WT=$1; RAW=$2; SIDE=$3; N=$4
PY=$HOME/Source/negative-mass/.venv/bin/python
cd $WT
nice -n 10 $PY -u notes/warp/conical_degeneration.py --run-sides=$SIDE --out=$RAW/record/sides_${SIDE}_$N.jsonl > $RAW/record/run_${SIDE}_$N.log 2> $RAW/record/run_${SIDE}_$N.err
echo $? > $RAW/record/run_${SIDE}_$N.rc
