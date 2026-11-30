#!/bin/bash
# run_lane4.sh: block 2 (#397) after lane 3 has ended: #286's stall scan of B = 0.175 and 0.2 at h = 0.0025, then the edge (--tol=5e-11) of each. One lane at a time (coordinator, 2026-11-30).
# Reordered from run_lane.sh so that B = 0.156 (resumed by lane 3) is read before block 2: the claims of the two block-2 groups were made by hand so lane 2 ended after B = 0.158.
set -u
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=~/Source/negative-mass-venv314/bin/python
SRC=~/Source/negative-mass-i397/notes/wormhole_evolution
X=$SRC/settled_mass_prompt_edge0025.py
R=~/Source/negative-mass-raw/I397-dh610
L=$R/logs
H=0.0025
LANE=4
until grep -q "lane 3 DONE" $L/status.txt 2>/dev/null; do sleep 30; done
memwait() { while [ "$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)" -lt 25 ]; do sleep 20; done; }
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
scan_edge() {
  printf "%s %s\n" $H $1 > $R/jobs_scan_B$1.txt
  memwait
  step scan_B$1 $PY $SRC/settled_mass_b_stall_jobs.py --raw=$R --jobs=$R/jobs_scan_B$1.txt --lane=0 --nlanes=1 || return 1
  step edge_B$1 $PY $X edge --raw=$R --B=$1 --h=$H --tol=5e-11 || return 1
}
scan_edge 0.175
echo "$(date +%FT%T) lane $LANE group scan_edge_B0.175 done" >> $L/status.txt
scan_edge 0.2
echo "$(date +%FT%T) lane $LANE group scan_edge_B0.2 done" >> $L/status.txt
echo "$(date +%FT%T) lane $LANE DONE" >> $L/status.txt
