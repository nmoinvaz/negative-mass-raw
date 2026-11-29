#!/bin/zsh
# usage: run_scatter.sh ROOT H
# POST HOC (after the runs of record failed PLANT-SHIFT at h = 0.005): the base pair planted at p*_h + c for a dense set of c, tuned on the grid arm only
# (the resolve arm's A* differs from the grid arm's by a constant, as in the runs of record). ROOT/runs/h<H>/scat/c<c>. Two lanes, nice 10.
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
S=~/Source/negative-mass-i284/notes/wormhole_evolution/settled_mass_restart.py
ROOT=$1; H=$2
R=$ROOT/runs/h$H/scat; LG=$ROOT/logs/h$H; mkdir -p $R $LG
one() { local c=$1; nice -n 10 $PY $S base --h=$H --e=11 --t1=18 --c=$c --out=$R/c$c > $LG/scat_c${c}_base.log 2>&1 && nice -n 10 $PY $S tune --base=$R/c$c --out=$R/c$c/tune_grid --rays=grid > $LG/scat_c${c}_tune.log 2>&1; echo "$(date +%H:%M:%S) exit $? scat c$c" >> $LG/cmds.log; }
lane1() { for c in 1e-14 -1e-14 3e-14 -3e-14 1e-13 -1e-13; do one $c; done }
lane2() { for c in 3e-13 -3e-13 1e-12 -1e-12 6e-12 -6e-12; do one $c; done }
lane1 & lane2 & wait
echo "$(date +%H:%M:%S) scatter done" >> $LG/cmds.log
