#!/bin/bash
# the realizations of record: e = 0 .. 23 at l = 5 and 6 under Haswell and Nehalem (OPENBLAS_CORETYPE pinned), 4 at a time, nice 10; each job limited to 1500 s
cd ~/Source/negative-mass-i720/phase2/nonradial || exit 1
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
R=~/Source/negative-mass-raw/I720-dh170; S=~/Source/negative-mass-raw/I271-negative-mass-sprite2
PY=~/Source/negative-mass-venv314/bin/python
for k in Haswell Nehalem; do OPENBLAS_CORETYPE=$k $PY -c "import numpy as np; np.show_runtime()" > $R/logs/numpy_show_runtime_$k.txt 2>&1; done
job() { # tag kernel l e
  OPENBLAS_CORETYPE=$2 nice -n 10 $PY taylor_drift.py floor-run --out-dir=$R/$1_l$3 --steps=$S/crate_star_steps.jsonl --jtable=$S/crate_jtable_l$3.jsonl --l=$3 --gamma=1000 --name=base \
    --extra-chunks=$4 --max-seconds=1500 --record-blas > $R/logs/floor_$1_l$3_e$4.log 2>&1
}
export -f job; export R S PY
for e in $(seq 0 23); do for l in 5 6; do echo "hsw Haswell $l $e"; echo "nhm Nehalem $l $e"; done; done | xargs -P 4 -L 1 bash -c 'job $0 $1 $2 $3'
echo "jobs done $(date -u +%FT%TZ)" >> $R/logs/run.out
