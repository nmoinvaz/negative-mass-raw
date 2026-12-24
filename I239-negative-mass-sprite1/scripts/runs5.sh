#!/bin/zsh
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd ~/w239/notes/black_universe
R=~/out239/raw/I239-negative-mass-sprite1/runs
rec() { name=$1; shift; { echo "\$ python evolve_floor.py $*  # $(date -u +%FT%TZ)"; nice -n 10 ~/venv/bin/python evolve_floor.py "$@"; echo "rc=$?"; } > $R/$name.log 2> $R/$name.err; }
for y in $@; do
  rec T14_est_y$y est --h=0.01 --yext=$y --out=$R/T14.jsonl
  rec T14_even_y$y even --h=0.01 --lam=1 --a=3e-7 --yext=$y --out=$R/T14.jsonl
done
