#!/bin/bash
# run_lane3.sh: resumes B = 0.156 (edge from its stored points, then gain --center=ps) after lane 2 has ended. Lane 1 died at 01:53:56 (kernel OOM kill, see README "Incident"); only one lane runs at a time from then on.
# Waits for "lane 2 DONE" in logs/status.txt. Steps and logs as run_lane.sh (a log is never overwritten; <step>.<k>.log).
set -u
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=~/Source/negative-mass-venv314/bin/python
SRC=~/Source/negative-mass-i397/notes/wormhole_evolution
X=$SRC/settled_mass_prompt_edge0025.py
R=~/Source/negative-mass-raw/I397-dh610
L=$R/logs
H=0.0025
LANE=3
until grep -q "lane 2 DONE" $L/status.txt 2>/dev/null; do sleep 30; done
step() {
  local n=$1; shift
  if cat $L/$n.*.rc 2>/dev/null | grep -qx 0; then echo "$(date +%FT%T) lane $LANE skip $n (rc 0 before)" >> $L/status.txt; return 0; fi
  local k=1; while [ -e $L/$n.$k.log ]; do k=$((k+1)); done
  echo "$(date +%FT%T) lane $LANE start $n.$k" >> $L/status.txt
  /usr/bin/time -v -o $L/$n.$k.time "$@" > $L/$n.$k.log 2> $L/$n.$k.err
  local rc=$?
  echo $rc > $L/$n.$k.rc
  echo "$(date +%FT%T) lane $LANE end $n.$k rc $rc" >> $L/status.txt
  return $rc
}
step edge_B0.156 $PY $X edge --raw=$R --B=0.156 --h=$H --tol=5e-11 && step gain_ps_B0.156 $PY $X gain --raw=$R --B=0.156 --h=$H --center=ps
echo "$(date +%FT%T) lane $LANE DONE" >> $L/status.txt
