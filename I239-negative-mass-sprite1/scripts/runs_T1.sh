#!/bin/zsh
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd ~/w239/notes/black_universe
R=~/out239/raw/I239-negative-mass-sprite1/runs
rm -rf $R/T1_bal_h0.01
{ echo "\$ python evolve_floor.py series --h=0.01 --variant=bal --out=$R/T1_bal_h0.01  # $(date -u +%FT%TZ)"; nice -n 10 ~/venv/bin/python evolve_floor.py series --h=0.01 --variant=bal --out=$R/T1_bal_h0.01; echo "rc=$?"; } > $R/T1_series_bal.log 2> $R/T1_series_bal.err
