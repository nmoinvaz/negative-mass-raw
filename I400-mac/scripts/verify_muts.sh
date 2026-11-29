#!/bin/zsh
# usage: verify_muts.sh DEVSET "run-level names" "analysis-level names" [CODEDIR]
# The analyses of the mutated development runs (run-level: I400-mac/dev/mut/<name>, written by run_muts.sh) and of the unmutated set with the mutation applied to the analysis (analysis-level), each
# against DEVSET's baseline (baseline_fail_38_42.json); prints the newly failing checks. Output: I400-mac/dev/mut/verify.log.
RAW=~/Source/negative-mass-raw; ME=$RAW/I400-mac; SET=$ME/dev/$1; RUN=(${=2}); ANA=(${=3}); CD=${4:-~/Source/negative-mass-i400/notes/wormhole_evolution}
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
OUT=$ME/dev/mut/verify.log; : >> $OUT
echo "== $(date) code $(git -C $CD rev-parse --short HEAD) run-level $RUN; analysis-level $ANA" >> $OUT
for N in $RUN $ANA; do
  if [[ " $RUN " == *" $N "* ]]; then D=$ME/dev/mut/$N; else D=$SET; fi
  (cd $CD && nice -n 10 $PY settled_mass_restart_chain2.py analyze --raw=$D --hs=0.02,0.02 --ts=38,42 --i387=$RAW/I387-mac/dev --i388=$RAW/I388-mac/dev/set_a --pred_file=$SET/blind/prediction.json --mutate=$N --baseline=$SET/baseline_fail_38_42.json > $ME/dev/mut/analyze_$N.log 2>&1)
  echo "$N: $(grep -E '^mutation ' $ME/dev/mut/analyze_$N.log | cut -c1-500)" | tee -a $OUT
done
