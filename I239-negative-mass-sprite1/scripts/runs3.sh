#!/bin/zsh
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd ~/w239/notes/black_universe
R=~/out239/raw/I239-negative-mass-sprite1/runs
rec() { name=$1; shift; { echo "\$ python evolve_floor.py $*  # $(date -u +%FT%TZ)"; nice -n 10 ~/venv/bin/python evolve_floor.py "$@"; echo "rc=$?"; } > $R/$name.log 2> $R/$name.err; }
for c in r f p; do rec T10_comp$c est --h=0.01 --lam=1 --comp=$c --out=$R/T10.jsonl; done
for r in 't<0.3' '0.3<=t<1' '1<=t<3' '|l|<=3&t>=3'; do n=$(echo $r | tr -d '<>=|&' | tr '-' 'm'); rec T3b_$n est --h=0.01 --lam=1 --region="$r" --out=$R/T3.jsonl; done
