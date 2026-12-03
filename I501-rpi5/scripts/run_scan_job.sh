#!/bin/bash
# usage: run_scan_job.sh <tag> <scan script args...> (SCRIPT env selects the script)   log: RAW/logs/noise/<tag>.log (never overwritten), one BLAS thread
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
RAW=$HOME/Source/negative-mass-raw/I501-rpi5
export I501_SNAP=$HOME/Source/negative-mass-raw/I6-mac/stars/snap/star_a1.1000.npz
tag=$1; shift
log=$RAW/logs/noise/$tag.log
[ -e "$log" ] && { echo "exists: $log" >&2; exit 2; }
cd $RAW
echo "# code $(git -C $HOME/Source/negative-mass-i501 rev-parse --short HEAD) script: ${SCRIPT:-noise_eps_scan.py} args: $*" > "$log"
PYTHONPATH=$HOME/Source/negative-mass-i501/phase2/nonradial nice -n 10 $HOME/Source/negative-mass-venv314/bin/python -u scripts/${SCRIPT:-noise_eps_scan.py} "$@" >> "$log" 2>&1
rc=$?
echo "exit $rc" >> "$log"
exit $rc
