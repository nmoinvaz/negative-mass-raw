#!/bin/bash
cd ~/Source/negative-mass-i12/phase4/radiation
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
PY=/home/nathan/Source/negative-mass-venv314/bin/python; D=/tmp/claude-1000/s/839049337794/scratchpad/ctl
(
 nice -n 10 $PY pn_reaction12_run.py --check=ctl > $D/ctl_base.txt 2>&1; echo $? > $D/ctl_base.rc
 nice -n 10 $PY pn_reaction12_run.py --check=ctl --mutate=react_zero > $D/ctl_react_zero.txt 2>&1; echo $? > $D/ctl_react_zero.rc
 nice -n 10 $PY pn_reaction12_ctl_diag.py > $D/diag_full.txt 2>&1; echo $? > $D/diag_full.rc
) &
(
 nice -n 10 $PY pn_reaction12_run.py --check=pt1 > $D/pt1_base.txt 2>&1; echo $? > $D/pt1_base.rc
 for m in boost_nosim boost_galilean react_zero; do
   nice -n 10 $PY pn_reaction12_run.py --check=pt1 --mutate=$m > $D/pt1_$m.txt 2>&1; echo $? > $D/pt1_$m.rc
 done
 nice -n 10 $PY pn_reaction12_ctl_diag.py --check=schott > $D/schott_base.txt 2>&1; echo $? > $D/schott_base.rc
 nice -n 10 $PY pn_reaction12_ctl_diag.py --check=schott --mutate=schott_coef > $D/schott_schott_coef.txt 2>&1; echo $? > $D/schott_schott_coef.rc
) &
wait
echo done > $D/all.done
