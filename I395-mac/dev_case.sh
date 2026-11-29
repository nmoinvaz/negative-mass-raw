#!/bin/zsh
# dev_case.sh TREE MUT SETS: development records of #395 into dev/TREE (MUT = none for the unmutated base); sets: a = B 0.155 and 0.17 at h 0.02, c = the control B 0.175 at h 0.01 from #382's p*_h.
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
DRV=~/Source/negative-mass-i395/notes/wormhole_evolution/settled_mass_prompt_edge.py
HERE=${0:A:h}
T=$HERE/dev/$1; M=$2; SETS=$3
mkdir -p $T/logs
MU=(); [[ $M != none ]] && MU=(--mutate=$M)
run() { nice -n 10 $PY $DRV "$@" $MU; }
rc() { echo "$1 exit $2" >> $T/logs/exit.txt; }
if [[ $SETS == *a* ]]; then
  run edge --raw=$T --B=0.155 --h=0.02 > $T/logs/edge_0.155_0.02.txt 2>&1; rc "edge 0.155 0.02" $?
  run gain --raw=$T --B=0.155 --h=0.02 --center=ps > $T/logs/gain_ps_0.155_0.02.txt 2>&1; rc "gain ps 0.155 0.02" $?
  run gain --raw=$T --B=0.155 --h=0.02 --center=edge > $T/logs/gain_edge_0.155_0.02.txt 2>&1; rc "gain edge 0.155 0.02" $?
  run second --raw=$T --B=0.155 --h=0.02 --center=edge > $T/logs/second_edge_0.155_0.02.txt 2>&1; rc "second edge 0.155 0.02" $?
  run edge --raw=$T --B=0.17 --h=0.02 > $T/logs/edge_0.17_0.02.txt 2>&1; rc "edge 0.17 0.02" $?
fi
if [[ $SETS == *c* ]]; then
  run edge --raw=$T --B=0.175 --h=0.01 --ps=382 > $T/logs/edge_0.175_0.01.txt 2>&1; rc "edge 0.175 0.01" $?
  run gain --raw=$T --B=0.175 --h=0.01 --center=ps > $T/logs/gain_ps_0.175_0.01.txt 2>&1; rc "gain ps 0.175 0.01" $?
  run gain --raw=$T --B=0.175 --h=0.01 --center=edge > $T/logs/gain_edge_0.175_0.01.txt 2>&1; rc "gain edge 0.175 0.01" $?
  run second --raw=$T --B=0.175 --h=0.01 --center=edge --ps=382 > $T/logs/second_edge_0.175_0.01.txt 2>&1; rc "second edge 0.175 0.01" $?
fi
echo DONE >> $T/logs/exit.txt
