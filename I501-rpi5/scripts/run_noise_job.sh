#!/bin/bash
# usage: run_noise_job.sh <tag> <noise script args...>   log: RAW/logs/noise/<tag>.log (never overwritten), one BLAS thread
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
RAW=$HOME/Source/negative-mass-raw/I501-rpi5
export I501_MINIBS=$RAW/data/minibs_own_star.npz
tag=$1; shift
log=$RAW/logs/noise/$tag.log
[ -e "$log" ] && { echo "exists: $log" >&2; exit 2; }
cd $HOME/Source/negative-mass-i501/phase2/nonradial
echo "# code $(git rev-parse --short HEAD)$(git diff --quiet HEAD -- indep_polar501_noise.py indep_polar501.py || echo '+uncommitted') args: $*" > "$log"
nice -n 10 $HOME/Source/negative-mass-venv314/bin/python -u indep_polar501_noise.py "$@" >> "$log" 2>&1
rc=$?
echo "exit $rc" >> "$log"
exit $rc
