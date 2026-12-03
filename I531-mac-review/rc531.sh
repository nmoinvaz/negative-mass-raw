#!/bin/bash
# The coordinator's recheck of #531 (criteria in README.md). Usage: bash rc531.sh <review worktree>
WT=${1:?worktree}; HERE=$(cd "$(dirname "$0")" && pwd); PY=${PY:-$HOME/Source/negative-mass/.venv/bin/python}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 I501_SNAP=$HOME/Source/negative-mass-raw/I6-mac/stars/snap/star_a1.3000.npz
cd "$WT/phase2/nonradial" || exit 2
run() { local tag=$1; shift; [ -e "$HERE/$tag.log" ] && { echo "exists: $tag" >&2; return; }; nice -n 10 "$@" > "$HERE/$tag.log" 2>&1; echo "exit $?" >> "$HERE/$tag.log"; }
run rc1 $PY -u indep_polar501.py --case t10 --N 541 --L 60 &
run rc2 $PY -u indep_polar501.py --case t10 --N 541 --L 60 --equil &
wait
run rc3_eqcol $PY -u indep_polar501.py --case t10 --N 541 --L 60 --equil --mutate=eqcol &
run rc4 $PY -u indep_polar501.py --case mini --ell 3 --N 631 --L 70 --equil --s0=-1.062289865e-07+0.133217383804j &
wait
grep -h '^RESULT\|NOT CONVERGED\|not converged\|^exit' "$HERE"/rc*.log | cut -c1-200
