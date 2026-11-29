#!/bin/zsh
# dev_analyze.sh LANE TREE:MUT ...: `analyze --noplanted` of the development records (B 0.155, 0.17 at h 0.02; B 0.175 at h 0.01) under a mutation.
# TREE is a dev tree (base for the analysis-time mutations); the log is dev/TREE/logs/analyze_MUT.txt, never overwritten (a log that exists is a skip).
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
DRV=~/Source/negative-mass-i395/notes/wormhole_evolution/settled_mass_prompt_edge.py
HERE=${0:A:h}
LANE=$1; shift
for tm in "$@"; do
  T=${tm%%:*}; M=${tm##*:}
  lg=$HERE/dev/$T/logs/analyze_${M}${SUF}.txt
  [[ -e $lg ]] && { echo "$T $M skipped" >> $HERE/logs/dev_analyze_exit.txt; continue; }
  nice -n 10 $PY $DRV analyze --raw=$HERE/dev/$T --noplanted --mutate=$M --bs=0.155,0.17 --hs=0.02,0.01 > $lg 2>&1
  echo "$T $M exit $? lane $LANE" >> $HERE/logs/dev_analyze_exit.txt
done
echo "ALANE $LANE DONE" >> $HERE/logs/dev_analyze_exit.txt
