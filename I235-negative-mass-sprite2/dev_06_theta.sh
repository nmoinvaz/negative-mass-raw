#!/bin/bash
cd ~/out235/raw/I235-negative-mass-sprite2
export RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
date -u +%FT%TZ > dev_06_theta.start
nice -n 10 timeout -s TERM 3000 ~/out235/bin/tr.theta.native arc eps=-1 omega=0.66 omega_to=0.45 dw=0.003 alphas=1.2 alpha_stop=1.3 chunk=10 ds=0.05 ds_max=5 verbose=1 dump=1 layout=1 tailbc=1 arcdiag=2 > dev_06_theta.jsonl 2> dev_06_theta.err
echo $? > dev_06_theta.rc
date -u +%FT%TZ > dev_06_theta.end
