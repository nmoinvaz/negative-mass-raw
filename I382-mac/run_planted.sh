#!/bin/zsh
# Planted records of #382 into planted/ (same commands as the development trees).
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
DRV=~/Source/negative-mass-i382/notes/wormhole_evolution/settled_mass_prompt_fate.py
HERE=${0:A:h}
cd $HERE; mkdir -p planted logs
run() { nice -n 10 $PY $DRV "$@"; }
for h in 0.01 0.005; do
  run planted --kind=schw --L=4 --h=$h --out=$HERE/planted/schwL4_h$h > logs/planted_schwL4_h$h.txt 2>&1; echo "schwL4 h $h exit $?" >> logs/planted_exit.txt
  run planted --kind=roberts --h=$h --out=$HERE/planted/roberts_h$h > logs/planted_roberts_h$h.txt 2>&1; echo "roberts h $h exit $?" >> logs/planted_exit.txt
done
run planted --kind=schw --L=1 --h=0.01 --out=$HERE/planted/schwL1_h0.01 > logs/planted_schwL1.txt 2>&1; echo "schwL1 exit $?" >> logs/planted_exit.txt
for k in up dn none dn_d; do
  run planted_fam --kind=$k --h=0.02 --out=$HERE/planted/fam_${k}_h0.02 > logs/planted_fam_${k}_h0.02.txt 2>&1; echo "fam $k h 0.02 exit $?" >> logs/planted_exit.txt
done
run planted_fam --kind=dn --h=0.01 --out=$HERE/planted/fam_dn_h0.01 > logs/planted_fam_dn_h0.01.txt 2>&1; echo "fam dn h 0.01 exit $?" >> logs/planted_exit.txt
echo PLANTED_DONE >> logs/planted_exit.txt
