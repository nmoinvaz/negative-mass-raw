#!/bin/bash
# the reproduction: (5, 1000, base, e = 0), default kernel (OPENBLAS_CORETYPE unset)
cd ~/Source/negative-mass-i720/phase2/nonradial || exit 1
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
unset OPENBLAS_CORETYPE
R=~/Source/negative-mass-raw/I720-dh170; S=~/Source/negative-mass-raw/I271-negative-mass-sprite2
PY=~/Source/negative-mass-venv314/bin/python
$PY -c "import numpy as np; np.show_runtime()" > $R/logs/numpy_show_runtime_default.txt 2>&1
nice -n 10 $PY taylor_drift.py floor-run --out-dir=$R/repro --steps=$S/crate_star_steps.jsonl --jtable=$S/crate_jtable_l5.jsonl --l=5 --gamma=1000 --name=base --extra-chunks=0 --max-seconds=1500 --record-blas > $R/logs/repro_floor_5_1000_base_e0.log 2>&1
echo "repro done exit $? $(date -u +%FT%TZ)" >> $R/logs/run.out
