#!/bin/zsh
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd ~/w239/notes/black_universe
R=~/out239/raw/I239-negative-mass-sprite1/runs
rec() { name=$1; shift; { echo "\$ python evolve_floor.py $*  # $(date -u +%FT%TZ)"; nice -n 10 ~/venv/bin/python evolve_floor.py "$@"; echo "rc=$?"; } > $R/$name.log 2> $R/$name.err; }
for l in 0 0.25 0.5 0.75 1 1.25 1.5 2; do rec T2_lam$l est --h=0.01 --lam=$l --out=$R/T2.jsonl; done
for r in 't<3' '3<=t<9' 't>=9' 'l<-3' '|l|<=3' 'l>3'; do n=$(echo $r | tr -d '<>=|' | tr '-' 'm'); rec T3_$n est --h=0.01 --lam=1 --region="$r" --out=$R/T3.jsonl; done
