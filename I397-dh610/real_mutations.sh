#!/bin/bash
# real_mutations.sh: `analyze` of the records of record under each analysis-time mutation (logs/real_<MUT>.log, never overwritten) and the unmutated record (logs/analyze_record.log).
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=~/Source/negative-mass-venv314/bin/python
X=~/Source/negative-mass-i397/notes/wormhole_evolution/settled_mass_prompt_edge0025.py
R=~/Source/negative-mass-raw/I397-dh610
for M in none shift_e det_one_h det_noD e3_swap runs_bar cls_swap gr1_T ctrl_T ps_next; do
  MU=(); lg=$R/logs/real_$M.log; [ $M = none ] && lg=$R/logs/analyze_record.log || MU=(--mutate=$M)
  [ -e $lg ] && { echo "$M skipped (log exists)" >> $R/logs/real_mutations_exit.txt; continue; }
  nice -n 10 $PY $X analyze --raw=$R "${MU[@]}" > $lg 2>&1
  echo "$M exit $?" >> $R/logs/real_mutations_exit.txt
done
