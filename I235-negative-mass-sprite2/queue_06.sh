#!/bin/bash
# check D on the final binary (the source as committed to the worktree): arc to 1.10 against tr.main.native, and the #233 row
cd ~/out235/raw/I235-negative-mass-sprite2
export RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
C=$HOME/raw235/r/I233-dh610/ckpt/ckpt_3.4.txt
A="arc eps=-1 omega=0.66 omega_to=0.45 dw=0.003 alphas=1.10 alpha_stop=1.10 chunk=10 ds=0.05 ds_max=5 verbose=1 dump=1"
nice -n 10 ~/out235/bin/tr.final2.native $A > d1_final2.jsonl 2> d1_final2.err; echo $? > d1_final2.rc
nice -n 10 ~/out235/bin/tr.final2.native step eps=-1 layout=1 tailbc=1 hmax=0.05 dlnk=0.25 restart=$C alphas=3.5 verbose=1 > s1_final2.jsonl 2> s1_final2.err; echo $? > s1_final2.rc
