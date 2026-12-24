#!/bin/bash
# usage: runlog.sh <logname> <command...>   runs the command from $RUNDIR (default: ~/lib256/multishoot), logs to <logname>.log
# with its command line first, and the exit code and wall seconds last
name=$1; shift
cd "${RUNDIR:-$HOME/lib256/multishoot}" || exit 99
log="$(dirname "$(readlink -f "$0")")/$name.log"
{ echo "# cwd: $PWD"; echo "# cmd: $*"; echo "# start: $(date -u +%FT%TZ)"; } > "$log"
t0=$(date +%s)
OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 "$@" >> "$log" 2>&1
rc=$?
echo "# exit=$rc seconds=$(( $(date +%s) - t0 ))" >> "$log"
exit $rc
