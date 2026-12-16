#!/bin/bash
# Runs the A2 refit and its shuffle mutation when fewer than two miss561 python processes are running.
R=/home/nathan/Source/negative-mass-raw/I561-rpi5
PY=/home/nathan/Source/negative-mass-venv314/bin/python
cd /home/nathan/Source/negative-mass-i561/phase2/nonradial || exit 2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 I561_RAW=$R
for job in REFIT REFIT_shuffle; do
  until [ "$(ps -eo args | grep -c '^/home/nathan/Source/negative-mass-venv314/bin/python miss561_')" -lt 2 ]; do sleep 3; done
  mut=""; [ "$job" = REFIT_shuffle ] && mut="--mutate=shuffle"
  date +%s > $R/runs/$job.start
  nice -n 10 $PY miss561_refit.py --ds=$R/runs/DS.json $mut --out=$R/runs/$job.json > $R/logs/$job.log 2>&1
  echo $? > $R/runs/$job.rc
done
