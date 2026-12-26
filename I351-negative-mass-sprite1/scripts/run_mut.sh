#!/bin/zsh
cd ~/w351/notes/wormhole_evolution
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
D=~/out351/raw/I351-negative-mass-sprite1
R289=~/raw351/r/I289-negative-mass-sprite1/cache
mkdir -p $D/logs/mut $D/cache_mut $D/cache_D5_mut
cp -n $D/cache/* $D/cache_mut/; 
mrun(){ # stage mutation extra args
  local st=$1 m=$2; shift 2
  nice -n 10 ~/venv/bin/python pulse_response_d6.py $st --mutate=$m "$@" > $D/logs/mut/${st}_$m.log 2>&1
  echo "exit $?" >> $D/logs/mut/${st}_$m.log
}
( mrun sym coef_n; for m in coef_n grad_sign no_projection no_match t2_sign rho_swap est_window pstar_scale sep_sign ray_B_sign chi_p; do mrun planted $m --cache=$D/cache_mut; done ) &
( for m in coef_n flip_source ghost_sign; do mrun nonlin $m --cache=$D/cache_mut; done; for m in flip_source flip_relative no_projection coef_n t2_sign; do mrun control5 $m --cache=$D/cache_D5 --match5=$R289; done ) &
( for m in coef_n flip_source flip_relative no_projection rho_swap est_window pstar_raw pstar_scale t2_sign; do mrun record $m --cache=$D/cache_mut; done ) &
( nice -n 10 ~/venv/bin/python pulse_response_d6.py match --D=5 --h=0.01 --mutate=grad_sign --cache=$D/cache_D5_mut > $D/logs/mut/match_D5_grad_sign.log 2>&1; echo "exit $?" >> $D/logs/mut/match_D5_grad_sign.log
  mrun control5 grad_sign --cache=$D/cache_D5_mut --match5=$R289 --data-only ) &
wait
echo done > $D/logs/MUT_DONE
