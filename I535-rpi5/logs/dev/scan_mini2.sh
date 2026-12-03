#!/bin/bash
PY=~/Source/negative-mass-venv314/bin/python; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
D=/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/1df88c80-6dc4-4a87-9315-42bdce921560/scratchpad/dev
BG=~/Source/negative-mass-raw/I533-rpi5/data/dev/mini_R60.npz
cd /home/nathan/Source/negative-mass-i535/phase2/nonradial
for L in 25 35 45; do
  N=$((9*L))
  for t in yukawa true1 true2; do
    mv $D/${t}_L$L.log $D/${t}_L${L}_evenN.log 2>/dev/null
    nice -n 10 $PY indep_ownbg533.py zero --bg $BG --const mini --N $N --L $L --s0 -5.35e-5+0.11952j --robin $t --json $D/${t}_L$L.json > $D/${t}_L$L.log 2>&1
  done
done
echo done > $D/scan2_done
