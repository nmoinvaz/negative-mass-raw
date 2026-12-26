#!/bin/bash
# $1 = tag, rest = extra args
cd ~/out235/raw/I235-negative-mass-sprite2
export RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
T=$1; shift
date -u +%FT%TZ > dev_04_$T.start
nice -n 10 timeout -s TERM 3000 ~/out235/bin/tr.logp.native arc eps=-1 omega=0.66 omega_to=0.45 dw=0.003 alphas=1.5,2.0 alpha_stop=2.0 chunk=10 ds=0.05 ds_max=5 verbose=1 dump=1 layout=1 tailbc=1 arcdiag=1 arclogp=1 "$@" > dev_04_$T.jsonl 2> dev_04_$T.err
echo $? > dev_04_$T.rc
date -u +%FT%TZ > dev_04_$T.end
