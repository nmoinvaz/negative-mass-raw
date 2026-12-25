#!/bin/bash
# diag run, and check D (default path): main and the change on the same arc run, default layout
cd ~/out235/raw/I235-negative-mass-sprite2
export RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
A="arc eps=-1 omega=0.66 omega_to=0.45 dw=0.003 alphas=1.10 alpha_stop=1.10 chunk=10 ds=0.05 ds_max=5 verbose=1 dump=1"
D="arc eps=-1 omega=0.66 omega_to=0.45 dw=0.003 alphas=1.5 alpha_stop=1.6 chunk=10 ds=0.05 ds_max=5 verbose=1 dump=1 layout=1 tailbc=1 arcdiag=1"
( nice -n 10 ~/out235/bin/tr.diag.native $D > dev_02_diag.jsonl 2> dev_02_diag.err; echo $? > dev_02_diag.rc ) &
( nice -n 10 ~/out235/bin/tr.main.native $A > d1_main.jsonl 2> d1_main.err; echo $? > d1_main.rc ) &
( nice -n 10 ~/out235/bin/tr.new.native $A > d1_new.jsonl 2> d1_new.err; echo $? > d1_new.rc ) &
wait
