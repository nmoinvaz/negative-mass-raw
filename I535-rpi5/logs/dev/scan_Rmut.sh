#!/bin/bash
PY=~/Source/negative-mass-venv314/bin/python; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
D=/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/1df88c80-6dc4-4a87-9315-42bdce921560/scratchpad/dev
cd /home/nathan/Source/negative-mass-i535/phase2/nonradial
mkdir -p $D/rsm
for m in msign nok; do
 for R in 30 35 40 45 50 55 60; do
    nice -n 10 $PY indep_ownbg533.py build-mini --R $R --tail true1 --tmut $m --out-dir $D/rsm --name mini_R${R}_$m > $D/rsm/build_R${R}_$m.log 2>&1
    nice -n 10 $PY indep_ownbg533.py zero --bg $D/rsm/mini_R${R}_$m.npz --const mini --N 451 --L 50 --s0 -5.35e-5+0.11952j --robin true1 --ext true1 --tmut $m --json $D/rsm/true1${m}_R$R.json > $D/rsm/true1${m}_R$R.log 2>&1
 done
done
echo done > $D/scanRm_done
