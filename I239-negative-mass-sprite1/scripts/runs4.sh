#!/bin/zsh
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd ~/w239/notes/black_universe
R=~/out239/raw/I239-negative-mass-sprite1/runs
rec() { name=$1; shift; { echo "\$ python evolve_floor.py $*  # $(date -u +%FT%TZ)"; nice -n 10 ~/venv/bin/python evolve_floor.py "$@"; echo "rc=$?"; } > $R/$name.log 2> $R/$name.err; }
for tf in 9 12 14; do for w in "4 12" "2 8" "6 14"; do set -- ${=w}; rec T12_t${tf}_l$1-$2 est --h=0.01 --tfit=$tf --l0=$1 --l1=$2 --out=$R/T12.jsonl; done; done
