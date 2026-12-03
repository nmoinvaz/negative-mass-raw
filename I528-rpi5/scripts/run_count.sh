#!/bin/bash
# usage: run_count.sh <logdir> <tag> <indep_polar501_count.py args...>   (log <logdir>/<tag>.log, csv <logdir>/<tag>.csv, exit code on the last line)
LOG=$(realpath "${1:?}"); TAG=${2:?}; shift 2
NR=${NR:-$HOME/Source/negative-mass-i528/phase2/nonradial}
PY=${PY:-$HOME/Source/negative-mass-venv314/bin/python}
RAWD=${RAWD:-$HOME/Source/negative-mass-raw}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export I501_MINIBS=${I501_MINIBS:-$RAWD/I501-rpi5/data/minibs_own_star.npz}
export I501_SNAP=${I501_SNAP:-$RAWD/I6-mac/stars/snap/star_a1.3000.npz}
cd "$NR" || exit 2
[ -e "$LOG/$TAG.log" ] && { echo "$LOG/$TAG.log exists, not overwriting"; exit 3; }
nice -n 10 $PY indep_polar501_count.py "$@" --tag "$TAG" --csv "$LOG/$TAG.csv" > "$LOG/$TAG.log" 2>&1
rc=$?
echo "exit $rc" >> "$LOG/$TAG.log"
exit $rc
