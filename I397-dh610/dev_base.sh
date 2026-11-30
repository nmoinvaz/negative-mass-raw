#!/bin/bash
# dev_base.sh LANE: the development records of #411/#397 at h = 0.02 into dev/base (the stand-in for h = 0.0025): stall scans of B = 0.161, 0.175, 0.2 (settled_mass_b_stall_jobs.py, #286's code),
# edge (--tol=5e-11) and gain --center=ps at B = 0.158, 0.159, 0.16, 0.161 (block 1), edge at B = 0.175, 0.2 (block 2), the planted edges. Logs are never overwritten (a log that exists is a skip).
# lane 1: scans 0.175, 0.2, edges 0.175, 0.2, planted; lane 2: scan 0.161, edges and gains of block 1.
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=~/Source/negative-mass-venv314/bin/python
SRC=~/Source/negative-mass-i397/notes/wormhole_evolution
D=~/Source/negative-mass-raw/I397-dh610/dev/base
mkdir -p $D/logs
LANE=$1
job() {  # job NAME CMD ARGS...
  local nm=$1; shift
  local lg=$D/logs/${nm}.txt
  [ -e $lg ] && { echo "$nm skipped (log exists)" >> $D/logs/exit.txt; return; }
  nice -n 10 "$@" > $lg 2>&1
  echo "$nm exit $? lane $LANE" >> $D/logs/exit.txt
}
X=$SRC/settled_mass_prompt_edge0025.py
scan() { printf "0.02 %s\n" "$1" > $D/jobs_$1.txt; job scan_B$1 $PY $SRC/settled_mass_b_stall_jobs.py --raw=$D --jobs=$D/jobs_$1.txt --lane=0 --nlanes=1; }
if [ $LANE = 1 ]; then
  scan 0.175; scan 0.2
  job edge_B0.175 $PY $X edge --raw=$D --B=0.175 --h=0.02 --tol=5e-11
  job edge_B0.2 $PY $X edge --raw=$D --B=0.2 --h=0.02 --tol=5e-11
  for k in at det nonmono; do job planted_edge_$k $PY $X planted_edge --kind=$k --h=0.02 --out=$D/planted/edge_${k}_h0.02; done
else
  scan 0.161
  for B in 0.158 0.159 0.16 0.161; do
    job edge_B$B $PY $X edge --raw=$D --B=$B --h=0.02 --tol=5e-11
    job gain_ps_B$B $PY $X gain --raw=$D --B=$B --h=0.02 --center=ps
  done
fi
echo "LANE $LANE DONE" >> $D/logs/exit.txt
