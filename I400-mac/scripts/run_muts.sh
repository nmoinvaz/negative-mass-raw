#!/bin/zsh
# usage: run_muts.sh DEVSET "name1 name2 ..." [CODEDIR]
# The run-level mutations in the development set DEVSET (I400-mac/dev/<DEVSET>, h = 0.02): for each name a fresh I400-mac/dev/mut/<name> with the departure reads and chains of t_dep = 38 and 42 and REPC2
# under DEVSET's committed prediction, then the analysis (planted cases included) against DEVSET's baseline. Analysis-level mutations need no rerun: scripts/verify_muts.sh.
RAW=~/Source/negative-mass-raw; ME=$RAW/I400-mac; SET=$ME/dev/$1; NAMES=(${=2}); CD=${3:-~/Source/negative-mass-i400/notes/wormhole_evolution}
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
CM=$(grep -o 'prediction commit [0-9a-f]*' $SET/logs/h0.02/cmds.log | tail -1 | awk '{print $3}')
for N in $NAMES; do
  D=$ME/dev/mut/$N; mkdir -p $D/logs
  $ME/scripts/run_depart.sh $D 0.02 $RAW/I388-mac/dev/set_a $RAW/I284-mac/dev $N $CD 38 42
  $ME/scripts/run_chain.sh $D 0.02 $RAW/I388-mac/dev/set_a $RAW/I284-mac/dev $RAW/I387-mac/dev $SET/blind/prediction.json $CM $N $CD 38 42
  (cd $CD && nice -n 10 $PY settled_mass_restart_chain2.py analyze --raw=$D --hs=0.02 --ts=38,42 --i387=$RAW/I387-mac/dev --i388=$RAW/I388-mac/dev/set_a --pred_file=$SET/blind/prediction.json --mutate=$N --baseline=$SET/baseline_fail_38_42.json > $D/analyze.log 2>&1)
  echo "$N: $(grep -E '^mutation ' $D/analyze.log | cut -c1-400)" | tee -a $ME/dev/mut/summary.log
done
