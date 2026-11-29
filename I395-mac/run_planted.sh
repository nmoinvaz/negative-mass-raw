#!/bin/zsh
# Planted records of #395 into planted/ (#381's exact solutions through the same reader, then the planted edges).
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
DRV=~/Source/negative-mass-i395/notes/wormhole_evolution/settled_mass_prompt_edge.py
HERE=${0:A:h}
cd $HERE; mkdir -p planted logs
run() { nice -n 10 $PY $DRV "$@"; }
for h in 0.01 0.005; do
  run planted --kind=schw --L=4 --h=$h --out=$HERE/planted/schwL4_h$h > logs/planted_schwL4_h$h.txt 2>&1; echo "schwL4 h $h exit $?" >> logs/planted_exit.txt
  run planted --kind=roberts --h=$h --out=$HERE/planted/roberts_h$h > logs/planted_roberts_h$h.txt 2>&1; echo "roberts h $h exit $?" >> logs/planted_exit.txt
done
run planted --kind=schw --L=1 --h=0.01 --out=$HERE/planted/schwL1_h0.01 > logs/planted_schwL1.txt 2>&1; echo "schwL1 exit $?" >> logs/planted_exit.txt
for k in at det nonmono; do
  run planted_edge --kind=$k --h=0.02 --out=$HERE/planted/edge_${k}_h0.02 > logs/planted_edge_${k}_h0.02.txt 2>&1; echo "edge $k h 0.02 exit $?" >> logs/planted_exit.txt
done
echo PLANTED_DONE >> logs/planted_exit.txt
