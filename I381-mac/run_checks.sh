#!/bin/zsh
# Planted records and the identity checks of #381 into ./planted and ./checks (run before the real records).
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
DRV=~/Source/negative-mass-i381/notes/wormhole_evolution/settled_mass_prompt_late.py
HERE=${0:A:h}
mkdir -p $HERE/planted $HERE/checks
run() { nice -n 10 /usr/bin/time -l $PY $DRV "$@"; }
for h in 0.01 0.005; do
  run planted --kind=schw --L=4 --h=$h --out=$HERE/planted/schwL4_h$h > $HERE/planted/log_schwL4_h$h.txt 2>&1; echo "schwL4 h=$h exit $?"
  run planted --kind=roberts --h=$h --out=$HERE/planted/roberts_h$h > $HERE/planted/log_roberts_h$h.txt 2>&1; echo "roberts h=$h exit $?"
done
run planted --kind=schw --L=1 --h=0.01 --out=$HERE/planted/schwL1_h0.01 > $HERE/planted/log_schwL1_h0.01.txt 2>&1; echo "schwL1 exit $?"
run cls_test > $HERE/checks/cls_test.txt 2>&1; echo "cls_test exit $?"
run data_id --B=0.2 --h=0.01 > $HERE/checks/data_id.txt 2>&1; echo "data_id exit $?"
run throat_id > $HERE/checks/throat_id.txt 2>&1; echo "throat_id exit $?"
