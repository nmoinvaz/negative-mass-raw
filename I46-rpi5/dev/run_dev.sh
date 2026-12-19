#!/bin/bash
# Dev scan at dx = 2e-3 (not a run of record). Usage: run_dev.sh B1 B2 B3 ...   one B after the other in this process.
HERE=$(cd "$(dirname "$0")" && pwd)
A=$HOME/Source/negative-mass-i46/notes/ghost_admixture
PY=$HOME/Source/negative-mass-venv314/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export NUMBA_CACHE_DIR=/tmp/claude-1000/s/245207822336/scratchpad/nbcache_i46
PS=${PS:-0.05,0.1,0.15,0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.6,0.7,0.8,1.0,1.2}
DX=${DX:-2e-3}
cd "$A" || exit 2
for B in "$@"; do
  nice -n 10 "$PY" -u omap.py job --B=$B --dx=$DX --ps=$PS --tol=${TOL:-1e-3} --cap=${CAP:-24} \
    --out="$HERE/B${B}_dx${DX}.jsonl" > "$HERE/B${B}_dx${DX}.log" 2>&1
  echo $? > "$HERE/B${B}_dx${DX}.rc"
done
