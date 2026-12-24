#!/bin/zsh
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd ~/w239/notes/black_universe
P=~/out239/raw/I239-negative-mass-sprite1/post
r() { n=$1; shift; { echo "\$ python evolve_floor.py $* # $(date -u +%FT%TZ)"; nice -n 10 ~/venv/bin/python evolve_floor.py "$@"; echo "rc=$?"; } > $P/$n.log 2>&1; }
case $1 in
1) r check_plain check; r mut_xedge check --mutate=xedge ;;
2) r mut_defect_sign check --mutate=defect_sign; r mut_lam_off check --mutate=lam_off ;;
3) r mut_yhat_scale check --mutate=yhat_scale; r mut_noise_dead check --mutate=noise_dead ;;
4) r mut_ld_as_double check --mutate=ld_as_double; r mut_reorder_big check --mutate=reorder_big
   { echo "\$ python evolve.py check # $(date -u +%FT%TZ)"; nice -n 10 ~/venv/bin/python evolve.py check; echo "rc=$?"; } > $P/evolve_check.log 2>&1
   { echo "\$ python evolve.py check --mutate=vterm_sign # $(date -u +%FT%TZ)"; nice -n 10 ~/venv/bin/python evolve.py check --mutate=vterm_sign; echo "rc=$?"; } > $P/evolve_mut_vterm_sign.log 2>&1 ;;
esac
