#!/bin/bash
# planted operator of record: unmutated, then each mutation (each must exit 1)
R=$HOME/Source/negative-mass-raw/I555-rpi5
PY=$HOME/Source/negative-mass-venv314/bin/python
cd $HOME/Source/negative-mass-i555/phase2/nonradial || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for m in none drop epsflip onewall tol50 need2 tau conj scale; do
  A=; [ $m != none ] && A=--mutate=$m
  nice -n 10 $PY count555_planted.py $A --out=$R/runs/planted_$m.json > $R/logs/planted_$m.log 2>&1
  echo $? > $R/runs/planted_$m.rc
  echo "planted_$m exit $(cat $R/runs/planted_$m.rc)" | tee -a $R/logs/planted_$m.log
done
