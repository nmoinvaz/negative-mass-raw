#!/bin/bash
# the planted edges of #395 (at, det, nonmono) at h = 0.02 through the same code as the real edges, into planted/ (PL). Logs never overwritten.
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
R=~/Source/negative-mass-raw/I397-dh610
for k in at det nonmono; do
  lg=$R/logs/planted_edge_$k.log; [ -e $lg ] && continue
  nice -n 10 ~/Source/negative-mass-venv314/bin/python ~/Source/negative-mass-i397/notes/wormhole_evolution/settled_mass_prompt_edge0025.py planted_edge --kind=$k --h=0.02 --out=$R/planted/edge_${k}_h0.02 > $lg 2>&1
  echo "planted_edge $k exit $?" >> $R/logs/planted_exit.txt
done
