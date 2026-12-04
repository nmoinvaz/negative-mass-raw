#!/bin/bash
# usage: run_job.sh <logdir> <tag> <script.py in phase2/nonradial> <args...>   log <logdir>/<tag>.log, exit code on the last line.
# Never overwrites a log. Runs nice 10, one BLAS thread, from the i547 worktree.
LOG=$(realpath "${1:?}"); TAG=${2:?}; SCR=${3:?}; shift 3
NR=${NR:-$HOME/Source/negative-mass-i547/phase2/nonradial}
PY=${PY:-$HOME/Source/negative-mass-venv314/bin/python}
RAWD=${RAWD:-$HOME/Source/negative-mass-raw}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export I501_MINIBS=${I501_MINIBS:-$RAWD/I501-rpi5/data/minibs_own_star.npz}
export I501_SNAP=${I501_SNAP:-$RAWD/I6-mac/stars/snap/star_a1.3000.npz}
cd "$NR" || exit 2
[ -e "$LOG/$TAG.log" ] && { echo "$LOG/$TAG.log exists, not overwriting"; exit 3; }
{ echo "# $(date -u +%FT%TZ) $(git rev-parse --short=7 HEAD) $SCR $*"; } > "$LOG/$TAG.log"
nice -n 10 ${TMO:+timeout $TMO} $PY "$SCR" "$@" >> "$LOG/$TAG.log" 2>&1
rc=$?
echo "exit $rc" >> "$LOG/$TAG.log"
exit $rc
