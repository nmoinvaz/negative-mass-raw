#!/bin/bash
PY=~/Source/negative-mass-venv314/bin/python; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
D=/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/1df88c80-6dc4-4a87-9315-42bdce921560/scratchpad/dev
cd /home/nathan/Source/negative-mass-i535/phase2/nonradial
for R in 30 35 40 45 50 55 60; do
  for t in yukawa true1 true2; do
    nice -n 10 $PY indep_ownbg533.py build-mini --R $R --tail $t --out-dir $D/rs --name mini_R${R}_$t > $D/rs/build_R${R}_$t.log 2>&1
    nice -n 10 $PY indep_ownbg533.py zero --bg $D/rs/mini_R${R}_$t.npz --const mini --N 451 --L 50 --s0 -5.35e-5+0.11952j --robin $t --ext $t --json $D/rs/${t}_R$R.json > $D/rs/${t}_R$R.log 2>&1
  done
done
echo done > $D/scanR_done
