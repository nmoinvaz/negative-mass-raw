#!/bin/zsh
# run_refine.sh LANE H: the one B-refinement group of #395 (B = 0.1625, the midpoint of the gap where the detached flag changes), at one h. Needs stallscan/B0.1625_h<H>/ (settled_mass_b.py stallscan).
# Same jobs as run_records.sh: edge, gain at ps, gain at edge, second at edge. A log that exists makes its job a skip.
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
DRV=~/Source/negative-mass-i395/notes/wormhole_evolution/settled_mass_prompt_edge.py
HERE=${0:A:h}
cd $HERE; mkdir -p logs
LANE=$1; h=$2; B=0.1625
job() {
  local nm=$1; shift
  local lg=logs/rec_${nm}_B${B}_h${h}.txt
  [[ -e $lg ]] && { echo "$nm B $B h $h skipped (log exists)" >> logs/refine_exit.txt; return; }
  nice -n 10 $PY $DRV "$@" --raw=$HERE --B=$B --h=$h > $lg 2>&1
  echo "$nm B $B h $h exit $? lane $LANE" >> logs/refine_exit.txt
}
job edge edge
job gain_ps gain --center=ps
job gain_edge gain --center=edge
job second_edge second --center=edge
echo "RLANE $LANE h $h DONE" >> logs/refine_exit.txt
