#!/bin/zsh
# run_records.sh LANE: the records of record of #395 into this folder (edge, gains, second-run reads). Groups are claimed by `mkdir logs/claim_<group>` (atomic),
# so two lanes share the queue; the most expensive group (h = 0.005, B = 0.17) goes first. A group is: edge, gain at ps, gain at edge, [gain at edge382], second at edge.
# B = 0.175 (control) uses --ps=382 (#382's p*_h). Logs are never overwritten: a log that exists makes its job a skip.
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
DRV=~/Source/negative-mass-i395/notes/wormhole_evolution/settled_mass_prompt_edge.py
HERE=${0:A:h}
cd $HERE; mkdir -p logs
LANE=$1
run() { nice -n 10 $PY $DRV "$@"; }
job() {   # job NAME B H ARGS...
  local nm=$1 B=$2 h=$3; shift 3
  local lg=logs/rec_${nm}_B${B}_h${h}.txt
  [[ -e $lg ]] && { echo "$nm B $B h $h skipped (log exists)" >> logs/records_exit.txt; return; }
  run "$@" --raw=$HERE --B=$B --h=$h > $lg 2>&1
  echo "$nm B $B h $h exit $? lane $LANE" >> logs/records_exit.txt
}
group() {  # group B H [ctl]
  local B=$1 h=$2 ctl=$3 X=()
  [[ -n $ctl ]] && X=(--ps=382)
  mkdir logs/claim_B${B}_h${h} 2>/dev/null || return
  job edge $B $h edge $X
  job gain_ps $B $h gain --center=ps
  job gain_edge $B $h gain --center=edge
  [[ -n $ctl ]] && job gain_edge382 $B $h gain --center=edge382
  job second_edge $B $h second --center=edge $X
  echo "group B $B h $h done lane $LANE" >> logs/records_exit.txt
}
for h in 0.005 0.01; do
  for B in 0.17 0.165 0.16 0.155; do group $B $h; done
  group 0.175 $h ctl
done
echo "LANE $LANE DONE" >> logs/records_exit.txt
