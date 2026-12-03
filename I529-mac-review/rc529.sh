#!/bin/bash
# The coordinator's recheck of #529 (criteria in README.md). Usage: bash rc529.sh <review worktree>
WT=${1:?worktree}; HERE=$(cd "$(dirname "$0")" && pwd); PY=${PY:-$HOME/Source/negative-mass/.venv/bin/python}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd "$WT/phase2/nonradial" || exit 2
D="--log-dir=$HERE/logs --out-dir=$HERE/data"; mkdir -p "$HERE/logs" "$HERE/data"
run() { local tag=$1; shift; nice -n 10 "$@" > "$HERE/$tag.out" 2>&1; echo "exit $?" >> "$HERE/$tag.out"; }
run rc1 $PY -u indep_star529_run.py --run=real --alpha=1.30 $D &
run rc3_qeps $PY -u indep_star529_run.py --run=real --alpha=1.30 --mutate=qeps $D &
wait
run rc2 $PY -u indep_star529_run.py --run=compare --alpha=1.30 $D
tail -n 4 "$HERE"/rc*.out
