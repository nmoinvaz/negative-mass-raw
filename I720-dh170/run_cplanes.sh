#!/bin/bash
# floor-cplanes once per l (l = 5 into hsw_l5, then copied into repro, nhm_l5; l = 6 into hsw_l6, then copied into nhm_l6)
cd ~/Source/negative-mass-i720/phase2/nonradial || exit 1
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
R=~/Source/negative-mass-raw/I720-dh170
PY=~/Source/negative-mass-venv314/bin/python
cp_l() { nice -n 10 $PY taylor_drift.py floor-cplanes --out-dir=$R/hsw_l$1 --l=$1 --gamma=1000 --name=base > $R/logs/cplanes_l$1.log 2>&1; }
cp_l 5 & cp_l 6 & wait
for d in repro nhm_l5; do cp $R/hsw_l5/cplanes_l5_g1000_base.json $R/$d/; done
cp $R/hsw_l6/cplanes_l6_g1000_base.json $R/nhm_l6/
echo cplanes done $(date -u +%FT%TZ) >> $R/logs/run.out
