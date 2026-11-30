#!/bin/bash
# run_lane.sh LANE: the records of record of #411 and #397 at h = 0.0025, one python process at a time per lane, one thread, nice 10 (the transient unit sets Nice=10).
# The queue is shared by two lanes: a group is claimed by `mkdir logs/claim_<group>` (atomic). Order: B = 0.156, 0.157 (block 1, decisive), 0.155, 0.158, then block 2 (stall scan of
# #286's code, then the edge) at B = 0.175 and 0.2. A cell is: edge (--tol=5e-11), then gain --center=ps. A step is skipped only when an earlier run of it ended with rc 0;
# a log is never overwritten (logs <step>.<k>.log with their .err, .time, .rc). The edge is resumable from its stored points, so a rerun of a step that did not end continues it.
# A scan waits for 25 GB MemAvailable before it starts (the python processes of the edge and gain steps wait inside the script). Nothing is stopped or killed over memory.
set -u
LANE=$1
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=~/Source/negative-mass-venv314/bin/python
SRC=~/Source/negative-mass-i397/notes/wormhole_evolution
X=$SRC/settled_mass_prompt_edge0025.py
R=~/Source/negative-mass-raw/I397-dh610
L=$R/logs
H=0.0025
mkdir -p $L
memwait() { while [ "$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)" -lt 25 ]; do sleep 20; done; }
step() {   # step NAME CMD ARGS...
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
cell() {   # cell B
  step edge_B$1 $PY $X edge --raw=$R --B=$1 --h=$H --tol=5e-11 || return 1
  step gain_ps_B$1 $PY $X gain --raw=$R --B=$1 --h=$H --center=ps || return 1
}
scan_edge() {   # scan_edge B
  printf "%s %s\n" $H $1 > $R/jobs_scan_B$1.txt
  memwait
  step scan_B$1 $PY $SRC/settled_mass_b_stall_jobs.py --raw=$R --jobs=$R/jobs_scan_B$1.txt --lane=0 --nlanes=1 || return 1
  step edge_B$1 $PY $X edge --raw=$R --B=$1 --h=$H --tol=5e-11
}
group() {  # group NAME FUNC B
  mkdir $L/claim_$1 2>/dev/null || return 0
  $2 $3
  echo "$(date +%FT%T) lane $LANE group $1 done rc $?" >> $L/status.txt
}
group cell_B0.156 cell 0.156
group cell_B0.157 cell 0.157
group cell_B0.155 cell 0.155
group cell_B0.158 cell 0.158
group scan_edge_B0.175 scan_edge 0.175
group scan_edge_B0.2 scan_edge 0.2
echo "$(date +%FT%T) lane $LANE DONE" >> $L/status.txt
