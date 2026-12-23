#!/bin/zsh
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd ~/w239/notes/black_universe
R=~/out239/raw/I239-negative-mass-sprite1/runs
rec() { name=$1; shift; { echo "\$ python evolve_floor.py $*  # $(date -u +%FT%TZ)"; nice -n 10 ~/venv/bin/python evolve_floor.py "$@"; echo "rc=$?"; } > $R/$name.log 2> $R/$name.err; }
rec T15_est_h0.005_y5e-5 est --h=0.005 --yext=5e-5 --out=$R/T15.jsonl
rec T15_even_h0.005_y5e-5 even --h=0.005 --lam=1 --a=1e-7,3e-7 --yext=5e-5 --out=$R/T15.jsonl
