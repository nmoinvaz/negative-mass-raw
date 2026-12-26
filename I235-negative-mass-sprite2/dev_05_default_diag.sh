#!/bin/bash
cd ~/out235/raw/I235-negative-mass-sprite2
export RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
date -u +%FT%TZ > dev_05_default_diag.start
nice -n 10 timeout -s TERM 3000 ~/out235/bin/tr.logp.native arc eps=-1 omega=0.66 omega_to=0.45 dw=0.003 alphas=1.5,2.0 alpha_stop=2.0 chunk=10 ds=0.05 ds_max=5 verbose=1 dump=1 layout=1 tailbc=1 arcdiag=1 > dev_05_default_diag.jsonl 2> dev_05_default_diag.err
echo $? > dev_05_default_diag.rc
date -u +%FT%TZ > dev_05_default_diag.end
