#!/bin/bash
# dev_analyze.sh TREE MUT... (env BS = block-1 B list, default 0.158,0.159,0.16; B2 = block-2 list, default 0.175,0.2, may be empty; EXTRA = more options): `analyze` of the development records (h = 0.02 stands in for 0.0025; block 1 = B 0.158, 0.159, 0.16 (0.161 only in the gap run) with #286's stall end at h = 0.02, 0.159; block 2 = B 0.175, 0.2 with
# E3's triple (0.005, 0.01, 0.02)) under each mutation (none = the unmutated base). Logs dev/TREE/logs/analyze_<MUT>[.k].log, never overwritten; exit codes in logs/analyze_exit.txt.
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=~/Source/negative-mass-venv314/bin/python
X=~/Source/negative-mass-i397/notes/wormhole_evolution/settled_mass_prompt_edge0025.py
TREE=$1; D=~/Source/negative-mass-raw/I397-dh610/dev/$1; shift
for M in "$@"; do
  MU=(); [ $M != none ] && MU=(--mutate=$M)
  k=1; lg=$D/logs/analyze_$M.log; while [ -e $lg ]; do k=$((k+1)); lg=$D/logs/analyze_$M.$k.log; done
  nice -n 10 $PY $X analyze --raw=$D --h=0.02 --bs=${BS:-0.158,0.159,0.16} --stall_end=0.159 --b2=${B2-0.175,0.2} --triple=0.005,0.01,0.02 $EXTRA "${MU[@]}" > $lg 2>&1
  echo "$TREE $M exit $? $(basename $lg)" >> $D/logs/analyze_exit.txt
done
