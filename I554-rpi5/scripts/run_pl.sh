#!/bin/bash
# usage: run_pl.sh [mutation] [tag] ; log and json go to the raw folder. tag v2 = after the spread gate was added to PL1.
R=$HOME/Source/negative-mass-raw/I554-rpi5
cd $HOME/Source/negative-mass-i554/phase2/nonradial
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
M=${1:-none}
T=${2:+_$2}
if [ "$M" = none ]; then A=""; else A="--mutate=$M"; fi
$HOME/Source/negative-mass-venv314/bin/python realaxis554_pl.py $A --out=$R/runs/pl${T}_$M.json > $R/logs/pl${T}_$M.log 2>&1
RC=$?
echo "pl${T}_$M exit $RC" >> $R/logs/pl${T}_$M.log
echo $RC > $R/runs/pl${T}_$M.rc
