#!/bin/bash
# Coordinator's review rerun of #720 on the Mac: blas-check as quoted in taylor_drift.md (#720 section), and with --mutate=mix_blas.
# Usage: run_review.sh WORKTREE   (negative-mass-raw is the folder two levels above this one)
set -u
W=$1; HERE=$(cd "$(dirname "$0")" && pwd); RAW=$(cd "$HERE/../.." && pwd)
PY=$HOME/Source/negative-mass/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd "$W/phase2/nonradial" || exit 2
nice -n 10 $PY taylor_drift.py blas-check --raw=$RAW --dir=$RAW/I720-dh170 --mac=$RAW/I720-mac --pin > "$HERE/blas_check.log" 2>&1; echo "blas-check exit $?" > "$HERE/exits.txt"
nice -n 10 $PY taylor_drift.py blas-check --raw=$RAW --dir=$RAW/I720-dh170 --mac=$RAW/I720-mac --pin --mutate=mix_blas > "$HERE/blas_check_mix_blas.log" 2>&1; echo "blas-check mix_blas exit $?" >> "$HERE/exits.txt"
# B_PIN asks a fresh process which OpenBLAS kernel it loads, so it fails on the Mac (Accelerate). Run without --pin as well:
cd "$W/phase2/nonradial" && VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 $PY taylor_drift.py blas-check --raw=$RAW --dir=$RAW/I720-dh170 --mac=$RAW/I720-mac > "$HERE/blas_check_nopin.log" 2>&1; echo "blas-check without --pin exit $?" >> "$HERE/exits.txt"
