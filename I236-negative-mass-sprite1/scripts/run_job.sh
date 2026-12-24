#!/bin/bash
# usage: run_job.sh NAME args...   (log: raw/runs/NAME.log, last line "exit N")
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
R=~/out236/raw/I236-negative-mass-sprite1
name=$1; shift
cd ~/w236/notes/black_universe
echo "# $(date -u +%FT%TZ) bounce_complex.py $*" > $R/runs/$name.log
nice -n 10 ~/venv/bin/python bounce_complex.py "$@" >> $R/runs/$name.log 2>&1
echo "exit $?" >> $R/runs/$name.log
