#!/bin/bash
# one lane of #481 (one B): the X = 30 edge and rows on this machine, the X = 60 edge at h = 0.005, the ladder, the tier-2 re-reads, the series and its fill. One python process at a time, one thread, resumable.
# usage: run_lane.sh B     (started as a transient unit nm-i481-lane<B>; stops at the first step with rc != 0)
set -u
B=$1
cd ~/Source/negative-mass-i481/notes/wormhole_evolution
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1 PROMPT_GAP_EXTRA=I481-dh610,I470-win
PY=~/Source/negative-mass-venv314/bin/python
R=~/Source/negative-mass-raw/I481-dh610
L=$R/logs
S=settled_mass_prompt_x60h005.py
ts=$(date +%Y%m%dT%H%M%S)
step() {
  n=$1; shift
  echo "$(date +%FT%T) start $n" >> $L/lane_B${B}_status.txt
  /usr/bin/time -v -o $L/lane_B${B}_${n}_$ts.time "$@" > $L/lane_B${B}_${n}_$ts.log 2> $L/lane_B${B}_${n}_$ts.err
  rc=$?
  echo "$(date +%FT%T) end $n rc $rc" >> $L/lane_B${B}_status.txt
  [ $rc -eq 0 ] || exit $rc
}
RR=~/Source/negative-mass-raw
step fine30 $PY $S x60 fine30 --raw=$R --B=$B --h=0.005 --i382=$RR/I382-mac --fine=1e-14
step x30 $PY $S x30 --raw=$R --B=$B --h=0.005 --from=$RR/I382-mac/points/B${B}_h0.005.jsonl
step root $PY $S root --out=$R/x30root --B=$B --h=0.005 --pts=$R/points/B${B}_h0.005.jsonl,$R/points/X30_B${B}_h0.005.jsonl --bracket=$R/bisect/X30_B${B}_h0.005_fine.json
step xm $PY $S xm --raw=$R --B=$B --h=0.005 --other=$RR/I382-mac/points/B${B}_h0.005.jsonl,$RR/I470-win/points/X30_B${B}_h0.005.jsonl
step bisect $PY $S x60 bisect --raw=$R --B=$B --h=0.005 --i382=$R/x30root --tol=1e-10 --fine=1e-14
step ladder $PY $S x60 ladder --raw=$R --B=$B --h=0.005 --i382=$R/x30root
step reads $PY $S x60 reads --raw=$R --B=$B --h=0.005 --i382=$R/x30root --tier=all
step read60 $PY $S gap read --raw=$R --B=$B --h=0.005 --X=60
step fill60 $PY $S gap read --raw=$R --B=$B --h=0.005 --X=60 --fill
echo "$(date +%FT%T) lane done" >> $L/lane_B${B}_status.txt
