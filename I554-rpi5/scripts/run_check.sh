#!/bin/bash
# usage: run_check.sh [mutation]
R=$HOME/Source/negative-mass-raw/I554-rpi5
cd $HOME/Source/negative-mass-i554/phase2/nonradial
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
M=${1:-none}
if [ "$M" = none ]; then A=""; else A="--mutate=$M"; fi
$HOME/Source/negative-mass-venv314/bin/python realaxis554_check.py $A --out=$R/runs/check_$M.json > $R/logs/check_$M.log 2>&1
RC=$?
echo "check_$M exit $RC" >> $R/logs/check_$M.log
echo $RC > $R/runs/check_$M.rc
