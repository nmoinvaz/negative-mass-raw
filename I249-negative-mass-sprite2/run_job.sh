#!/bin/bash
# usage: run_job.sh LOGNAME cmd args...   (cwd: notes/black_universe; logs the command line and the exit code)
cd ~/w249/notes/black_universe
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
name=$1; shift
log=$HOME/out249/runs/$name.log
echo "# $(date -u +%FT%TZ) nice -n 10 ~/venv/bin/python horizon_recount.py $*" > $log
nice -n 10 ~/venv/bin/python horizon_recount.py "$@" >> $log 2>&1
echo "exit $?" >> $log
