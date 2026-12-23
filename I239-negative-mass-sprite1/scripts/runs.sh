#!/bin/zsh
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd ~/w239/notes/black_universe
R=~/out239/raw/I239-negative-mass-sprite1/runs
rec() { name=$1; shift; { echo "\$ python evolve_floor.py $*  # $(date -u +%FT%TZ)"; nice -n 10 ~/venv/bin/python evolve_floor.py "$@"; echo "rc=$?"; } > $R/$name.log 2> $R/$name.err; }
chain=$1
case $chain in
A) for l in 0 0.5 1 1.5 2; do rec T2_lam$l est --h=0.01 --lam=$l --out=$R/T2.jsonl; done
   for r in 't<3' '3<=t<9' 't>=9' 'l<-3' '|l|<=3' 'l>3'; do n=$(echo $r | tr -d '<>=|' | tr '-' 'm'); rec T3_$n est --h=0.01 --lam=1 --region="$r" --out=$R/T3.jsonl; done ;;
B) rec T4_noise noise --h=0.01 --eps=1e-15,1e-13,1e-11,1e-9,1e-8,1e-7 --out=$R/T4.jsonl
   rec T9_quad quad --h=0.01 --out=$R/T9.jsonl
   rec T5_ld_h0.02 est --h=0.02 --ld=1 --out=$R/T5.jsonl
   rec T5_ld_h0.01 est --h=0.01 --ld=1 --out=$R/T5.jsonl ;;
C) rec T1_series_bal series --h=0.01 --variant=bal --out=$R/T1_bal_h0.01
   rec T6_series_reorder series --h=0.01 --variant=reorder --out=$R/T6_reorder_h0.01 ;;
D) for h in 0.02 0.005 0.0025; do rec T8_h$h est --h=$h --out=$R/T8.jsonl; done
   for e in 1e-13 1e-11 1e-9 1e-7; do rec T7_eps$e depart --h=0.01 --eps=$e --out=$R/T7.jsonl; done ;;
esac
