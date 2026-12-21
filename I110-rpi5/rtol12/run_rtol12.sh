#!/bin/bash
# rtol 1e-12 rerun of gamma rows 0, 10, 20, 25 at l = 3, 10, 20, 30, 40 (spread over rtol, not an enclosure)
HERE=$(cd "$(dirname "$0")" && pwd)
PY=$HOME/Source/negative-mass-venv314/bin/python
cd $HOME/Source/negative-mass-i110/phase2/ill_posed || exit 2
for l in 3 10 20 30 40; do
  mkdir -p $HERE/l$l
  nice -n 10 /usr/bin/time -v $PY -u kappa_eff_run.py $l --idx=0,10,20,25 --rtol=1e-12 --outdir=$HERE/l$l > $HERE/l$l/out.txt 2> $HERE/l$l/err.txt
  echo "l=$l rc=$? $(date +%T)" >> $HERE/queue.log
done
echo done >> $HERE/queue.log
