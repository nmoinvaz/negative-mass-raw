#!/bin/bash
# development chain at h = 0.02, B = 0.2 (the same commands as the real lanes). Stand-in X = 30 rows: the A of I394-mac/dev/real_h0.02's 26 rows, read again with the current code.
# usage: dev_chain.sh [first step]
set -u
cd ~/Source/negative-mass-i481/notes/wormhole_evolution
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1 PROMPT_GAP_EXTRA=I481dev       # a symlink ~/Source/negative-mass-raw/I481dev -> I481-dh610/dev (the reader names a profile file by its source folder: no slash allowed)
PY=~/Source/negative-mass-venv314/bin/python
RAW=~/Source/negative-mass-raw
D=$RAW/I481-dh610/dev
L=$RAW/I481-dh610/logs
ts=$(date +%Y%m%dT%H%M%S)
S=settled_mass_prompt_x60h005.py
FROM=${1:-standin}; go=0
step() { n=$1; shift; [ "$n" = "$FROM" ] && go=1; [ $go = 1 ] || return 0; echo "== $n: $*"; /usr/bin/time -v -o $L/dev_${n}_$ts.time "$@" > $L/dev_${n}_$ts.log 2>&1; rc=$?; echo "$n rc $rc ($(tail -1 $L/dev_${n}_$ts.log | cut -c1-150))"; [ $rc -eq 0 ] || exit $rc; }
step standin $PY $S x60 standin --raw=$D --B=0.2 --h=0.02 --As=$(cat $D/standin_As.txt)
step fine30 $PY $S x60 fine30 --raw=$D --B=0.2 --h=0.02 --i382=$D/x30in --fine=1e-14
step root $PY $S root --out=$D/x30root --B=0.2 --h=0.02 --pts=$D/points/B0.2_h0.02.jsonl,$D/points/X30_B0.2_h0.02.jsonl --bracket=$D/bisect/X30_B0.2_h0.02_fine.json
step bisect $PY $S x60 bisect --raw=$D --B=0.2 --h=0.02 --i382=$D/x30root --tol=1e-10 --fine=1e-14
step ladder $PY $S x60 ladder --raw=$D --B=0.2 --h=0.02 --i382=$D/x30root
step reads $PY $S x60 reads --raw=$D --B=0.2 --h=0.02 --i382=$D/x30root --tier=all
step read60 $PY $S gap read --raw=$D --B=0.2 --h=0.02 --X=60
step fill60 $PY $S gap read --raw=$D --B=0.2 --h=0.02 --X=60 --fill
step read30 $PY $S gap read --raw=$D --B=0.2 --h=0.02 --X=30
step fill30 $PY $S gap read --raw=$D --B=0.2 --h=0.02 --X=30 --fill
echo done
