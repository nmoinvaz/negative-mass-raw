#!/bin/bash
# diagnostic evolutions with throat_scaling.py job (unchanged): args D A h X b
cd ~/w280/notes/wormhole_evolution
D=$1; A=$2; h=$3; X=$4; b=$5
OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/venv/bin/python throat_scaling.py job --D=$D --A=$A --h=$h --X=$X --b=$b --out=$HOME/out280/raw/I280-negative-mass-sprite2/diag/runs > $HOME/out280/raw/I280-negative-mass-sprite2/diag/logs/job_D${D}_b${b}_h${h}_X${X}.log 2>&1
echo "exit $?" >> $HOME/out280/raw/I280-negative-mass-sprite2/diag/logs/job_D${D}_b${b}_h${h}_X${X}.log
