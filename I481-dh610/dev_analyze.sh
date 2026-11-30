#!/bin/bash
# development analysis at h = 0.02 (B = 0.2): unmutated, then each analysis mutation (the reading mutations: dev_mut_reads.sh). Logs in logs/dev_analyze_<mutation>_<ts>.log
set -u
cd ~/Source/negative-mass-i481/notes/wormhole_evolution
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=~/Source/negative-mass-venv314/bin/python
RAW=~/Source/negative-mass-raw
D=$RAW/I481-dh610/dev
L=$RAW/I481-dh610/logs
ts=$(date +%Y%m%dT%H%M%S)
S=settled_mass_prompt_x60h005.py
OUT=${TMPDIR:-/tmp}/x60h005_devout_$ts
for m in none "$@"; do
  mm=""; [ "$m" = none ] || mm="--mutate=$m"
  $PY $S analyze --dev --extra=I481dev --raw=I481-dh610/dev --h=0.02 --i382=$D/x30root --out=$OUT $mm > $L/dev_analyze_${m}_$ts.log 2>&1
  rc=$?
  echo "$m: rc $rc; $(grep -c '^\[pass\]' $L/dev_analyze_${m}_$ts.log) pass; FAIL: $(grep '^\[FAIL\]' $L/dev_analyze_${m}_$ts.log | sed -E 's/^\[FAIL\]( \(supplementary\))? ([A-Za-z0-9._]+):.*/\2\1/' | tr '\n' ' ')"
done
