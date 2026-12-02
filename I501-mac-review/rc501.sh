#!/bin/bash
# The coordinator's recheck of #501 (criteria in README.md). Usage: bash rc501.sh <review worktree>
WT=${1:?worktree}; HERE=$(cd "$(dirname "$0")" && pwd); PY=${PY:-$HOME/Source/negative-mass/.venv/bin/python}
SNAP=$HOME/Source/negative-mass-raw/I6-mac/stars/snap
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd "$WT/phase2/nonradial" || exit 2
run() { local tag=$1; shift; [ -e "$HERE/$tag.log" ] && { echo "exists: $tag" >&2; return; }; nice -n 10 "$@" > "$HERE/$tag.log" 2>&1; echo "exit $?" >> "$HERE/$tag.log"; }
I501_SNAP=$SNAP/star_a1.3000.npz run rc1 $PY -u indep_polar501.py --case t10 --N 541 --L 60
I501_SNAP=$SNAP/star_a1.1000.npz run rc2 $PY -u indep_polar501.py --case t10 --N 451 --L 50 --s0 1.4415e-4+0.0528j
I501_SNAP=$SNAP/star_a1.3000.npz run rc3 $PY -u indep_polar501.py --case t10 --N 721 --L 70
I501_SNAP=$SNAP/star_a1.3000.npz run rc4_qsign $PY -u indep_polar501.py --case t10 --N 541 --L 60 --mutate=qsign
grep -h '^RESULT\|^exit' "$HERE"/rc*.log
