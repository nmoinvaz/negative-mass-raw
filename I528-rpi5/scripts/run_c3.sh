#!/bin/bash
# C3: #501's unmodified Newton (indep_polar501.py) at the (L, N) of each count, from #501's zero; the zero must lie in the box.
# Logs logs/real/C3_*.log, never overwritten. 1.10 uses the 1.10 snapshot.
HERE=$(cd "$(dirname "$0")/.." && pwd); LOG=$HERE/logs/real
NR=$HOME/Source/negative-mass-i528/phase2/nonradial; PY=$HOME/Source/negative-mass-venv314/bin/python; RAWD=$HOME/Source/negative-mass-raw
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd "$NR" || exit 2
run() { tag=$1; shift; [ -e "$LOG/$tag.log" ] && { echo "$tag exists"; return; }
        nice -n 10 $PY indep_polar501.py "$@" > "$LOG/$tag.log" 2>&1; echo "exit $?" >> "$LOG/$tag.log"; }
export I501_SNAP=$RAWD/I6-mac/stars/snap/star_a1.3000.npz
run C3_130_L50_N451 --case t10 --N 451 --L 50 --s0 9.926839e-5+0.01906807j
run C3_130_L60_N541 --case t10 --N 541 --L 60 --s0 9.926839e-5+0.01906807j
export I501_SNAP=$RAWD/I6-mac/stars/snap/star_a1.1000.npz
run C3_110_L50_N451 --case t10 --N 451 --L 50 --s0 1.441502e-4+0.05283095j
run C3_110_L60_N541 --case t10 --N 541 --L 60 --s0 1.441502e-4+0.05283095j
