#!/bin/bash
PY=~/Source/negative-mass-venv314/bin/python; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
D=/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/1df88c80-6dc4-4a87-9315-42bdce921560/scratchpad/dev
cd /home/nathan/Source/negative-mass-i535/phase2/nonradial
for m in msign nok; do
 for L in 20 25 30 35 40 45 50; do
  N=$((9*L)); [ $((N%2)) = 0 ] && N=$((N+1))
  nice -n 10 $PY indep_ownbg533.py zero --bg ~/Source/negative-mass-raw/I533-rpi5/data/dev/mini_R60.npz --const mini --N $N --L $L --s0 -5.35e-5+0.11952j --robin true1 --tmut $m --json $D/true1${m}_L$L.json > $D/true1${m}_L$L.log 2>&1
 done
done
echo done > $D/scanM_done
