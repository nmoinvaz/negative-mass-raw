#!/bin/bash
# The coordinator's recheck of #533 (criteria in README.md). Usage: bash rc533.sh <review worktree>
WT=${1:?worktree}; HERE=$(cd "$(dirname "$0")" && pwd); PY=${PY:-$HOME/Source/negative-mass/.venv/bin/python}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
SNAPD=$HOME/Source/negative-mass-raw/I6-mac/stars/snap
R130=$($PY -c "import numpy as np; print(repr(float(np.load('$SNAPD/star_a1.3000.npz')['R'])))")
cd "$WT/phase2/nonradial" || exit 2; mkdir -p "$HERE/data"
run() { local tag=$1; shift; nice -n 10 "$@" > "$HERE/$tag.log" 2>&1; echo "exit $?" >> "$HERE/$tag.log"; }
run build130 $PY indep_ownbg533.py build --alpha 1.30 --R $R130 --out-dir $HERE/data --name own130 &
run build130_lameps $PY indep_ownbg533.py build --alpha 1.30 --R $R130 --out-dir $HERE/data --name own130_lameps --mutate lameps &
wait
run rc1 $PY indep_ownbg533.py zero --bg $HERE/data/own130.npz --N 541 --L 60 --s0 9.926839e-5+0.01906807j --json $HERE/data/rc1.json &
run rc2_lameps $PY indep_ownbg533.py zero --bg $HERE/data/own130_lameps.npz --N 541 --L 60 --s0 9.926839e-5+0.01906807j --json $HERE/data/rc2.json &
wait
grep -h '^RESULT\|^exit' "$HERE"/build130*.log "$HERE"/rc*.log | cut -c1-200
