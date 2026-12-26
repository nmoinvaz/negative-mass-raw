#!/bin/bash
# checks D (the #233 row, the mutations) after the sweep has freed its processes
cd ~/out235/raw/I235-negative-mass-sprite2
export RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
C=$HOME/raw235/r/I233-dh610/ckpt/ckpt_3.4.txt
S="step eps=-1 layout=1 tailbc=1 hmax=0.05 dlnk=0.25 restart=$C alphas=3.5 verbose=1"
A="arc eps=-1 omega=0.66 omega_to=0.45 dw=0.003 alphas=1.10 alpha_stop=1.10 chunk=10 ds=0.05 ds_max=5 verbose=1 dump=1"
nice -n 10 ~/out235/bin/tr.main.native $S > s1_main.jsonl 2> s1_main.err; echo $? > s1_main.rc
nice -n 10 ~/out235/bin/tr.new.native $S > s1_new.jsonl 2> s1_new.err; echo $? > s1_new.rc
nice -n 10 ~/out235/bin/tr.new.native $S mutate=arcrows_skew > s1_skew.jsonl 2> s1_skew.err; echo $? > s1_skew.rc
nice -n 10 ~/out235/bin/tr.new.native $A mutate=arcdefault_perturb > d1_perturb.jsonl 2> d1_perturb.err; echo $? > d1_perturb.rc
