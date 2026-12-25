#!/bin/bash
cd ~/out235/raw/I235-negative-mass-sprite2
export RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
date -u +%FT%TZ > run_01_pilot.start
nice -n 10 timeout -s TERM 7200 ~/out235/bin/tr.new.native arc eps=-1 omega=0.66 omega_to=0.45 dw=0.003 alphas=1.5,2.0,2.5,3.0,3.5 alpha_stop=3.7 chunk=10 ds=0.05 ds_max=5 verbose=1 dump=1 layout=1 tailbc=1 > run_01_pilot.jsonl 2> run_01_pilot.err
echo $? > run_01_pilot.rc
date -u +%FT%TZ > run_01_pilot.end
