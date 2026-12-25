#!/usr/bin/env bash
# Coordinator's review rerun of #362 on the Mac: the declared `check --M 3` (Q0-Q4, Q6) and `--mutate=jump_sum`, CLD read
# only from a local clone at 4a0f3829b. Usage: run_review.sh WORKTREE CLD_CLONE
set -u
W=$1; export CLD_CLONE=$2; HERE=$(cd "$(dirname "$0")" && pwd)
PY=${PY:-$HOME/Source/negative-mass/.venv/bin/python}
export RAW34=$HOME/Source/negative-mass-raw/I34-mac PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd "$W"
for f in run_check.jsonl mut_jump_sum.jsonl; do [ -e "$HERE/$f" ] && mv "$HERE/$f" "$HERE/$f.old"; done
( time nice -n 10 $PY notes/wormhole_next/mu_inf_sectors.py check --M 3 --only Q0,Q1,Q2,Q3a,Q4,Q6 --out "$HERE/run_check.jsonl" ) > "$HERE/check_M3.log" 2>&1
echo "check M3 exit $? (expect 0)"
( time nice -n 10 $PY notes/wormhole_next/mu_inf_sectors.py check --M 3 --only Q0,Q1,Q2,Q3a,Q4 --mutate=jump_sum --out "$HERE/mut_jump_sum.jsonl" ) > "$HERE/mut_jump_sum.log" 2>&1
echo "jump_sum exit $? (expect 1)"
