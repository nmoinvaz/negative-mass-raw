#!/bin/bash
# The coordinator's recheck of #528 (criteria in README.md). Usage: bash rc528.sh <review worktree>
WT=${1:?worktree}; HERE=$(cd "$(dirname "$0")" && pwd); PY=${PY:-$HOME/Source/negative-mass/.venv/bin/python}
SNAP=$HOME/Source/negative-mass-raw/I6-mac/stars/snap
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd "$WT/phase2/nonradial" || exit 2
run() { local tag=$1; shift; [ -e "$HERE/$tag.log" ] && { echo "exists: $tag" >&2; return; }; nice -n 10 "$@" > "$HERE/$tag.log" 2>&1; echo "exit $?" >> "$HERE/$tag.log"; }
C=indep_polar501_count.py
I501_SNAP=$SNAP/star_a1.3000.npz run rc1 $PY -u $C --case t10 --N 541 --L 60 --box 5e-5,1.5e-4,0.018,0.020 --expect 1 --tag rc1 &
I501_SNAP=$SNAP/star_a1.1000.npz run rc2 $PY -u $C --case t10 --N 451 --L 50 --box 9.4e-5,1.94e-4,0.0518,0.0538 --expect 1 --tag rc2 &
wait
I501_SNAP=$SNAP/star_a1.3000.npz run rc3 $PY -u $C --case t10 --N 451 --L 50 --box 1e-5,5e-4,0.010,0.030 --expect 1 --tag rc3 &
I501_SNAP=$SNAP/star_a1.3000.npz run rc4_qsign $PY -u $C --case t10 --N 451 --L 50 --box 5e-5,1.5e-4,0.018,0.020 --expect 1 --mutate=qsign --tag rc4 &
wait
grep -h '^COUNT\|^FAIL\|^exit' "$HERE"/rc*.log | cut -c1-230
