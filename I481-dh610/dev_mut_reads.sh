#!/bin/bash
# development effect of the reading mutations of #394's driver on the tier-1 re-reads (K6, K7), h = 0.02, B = 0.2: reads --tier=1 --mutate=M into dev/mut_M, then the x394 part of analyze on it
set -u
cd ~/Source/negative-mass-i481/notes/wormhole_evolution
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1 PROMPT_GAP_EXTRA=I481dev
PY=~/Source/negative-mass-venv314/bin/python
RAW=~/Source/negative-mass-raw
D=$RAW/I481-dh610/dev
L=$RAW/I481-dh610/logs
ts=$(date +%Y%m%dT%H%M%S)
S=settled_mass_prompt_x60h005.py
for m in "$@"; do
  $PY $S x60 reads --raw=$D/mut_$m --B=0.2 --h=0.02 --i382=$D/x30root --tier=1 --mutate=$m > $L/dev_mutreads_${m}_$ts.log 2>&1; rc=$?
  $PY $S analyze --dev --extra=I481dev --raw=I481-dh610/dev/mut_$m --h=0.02 --i382=$D/x30root --parts=x394 --noplanted > $L/dev_mutreads_${m}_analyze_$ts.log 2>&1
  echo "$m: reads rc $rc; analyze rc $?; FAIL: $(grep '^\[FAIL\]' $L/dev_mutreads_${m}_analyze_$ts.log | sed -E 's/^\[FAIL\]( \(supplementary\))? ([A-Za-z0-9._]+):.*/\2\1/' | tr '\n' ' ')"
done
