#!/bin/bash
# real-data mutations: each analysis-side mutation of the README table on the real series (analysis_<mutation>.json in analysis/), then #396's rm_sign read on three X = 60 points.
# Logs in logs/real_analyze_<mutation>_<ts>.log, logs/real_rm_sign_<ts>.log; summary in logs/real_mutations_summary_<ts>.txt
set -u
cd ~/Source/negative-mass-i481/notes/wormhole_evolution
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
export TMPDIR=${TMPDIR:-/tmp/claude-1000/-home-nathan-Source-negative-mass-i298/74c30918-0231-4b7d-947b-93534a2a74eb/scratchpad}
PY=~/Source/negative-mass-venv314/bin/python
RAW=~/Source/negative-mass-raw
R=$RAW/I481-dh610
L=$R/logs
ts=$(date +%Y%m%dT%H%M%S)
S=settled_mass_prompt_x60h005.py
SUM=$L/real_mutations_summary_$ts.txt
for m in hx_shift h_shift depth_x10 win_min no_mgap lab_flip drop_dec x60_shift x60_flip fate_swap edge_flip bracket_swap shift_sign; do
  $PY $S analyze --raw=I481-dh610 --i382=$R/x30root --out=$R/analysis --mutate=$m > $L/real_analyze_${m}_$ts.log 2>&1
  rc=$?
  echo "$m: rc $rc; $(grep -c '^\[pass\]' $L/real_analyze_${m}_$ts.log) pass; FAIL: $(grep '^\[FAIL\]' $L/real_analyze_${m}_$ts.log | sed -E 's/^\[FAIL\]( \(supplementary\))? ([A-Za-z0-9._]+):.*/\2\1/' | tr '\n' ' ')" >> $SUM
done
PROMPT_GAP_EXTRA=I481-dh610,I470-win $PY $S gap read --raw=I481-dh610/mut_rm_sign --B=0.2 --h=0.005 --X=60 --mutate=rm_sign --limit=3 > $L/real_rm_sign_$ts.log 2>&1
echo "rm_sign read (3 X = 60 points, B = 0.2): rc $?" >> $SUM
echo "batch done" >> $SUM
