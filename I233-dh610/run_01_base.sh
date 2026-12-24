#!/bin/bash
# the base run: #194's stepA (the rule of the crate as it was, defaults of every new option) with checkpoints from alpha_c 3.4
R=$HOME/Source/negative-mass-raw/I233-dh610
C=$HOME/Source/negative-mass-i233-ckpt/base
BIN=$HOME/Source/negative-mass-i233-bin/taylor_radial.7f918bc
T=2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3.0,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4.0,4.015,4.017906
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/run_01_base.pid
nice -n 19 $BIN step eps=-1 omega=0.66 omega_to=0.45 dw=0.003 alphas=$T verbose=1 hmax=0.05 dlnk=0.25 ckpt=$C ckpt_from=3.4 > $R/run_01_base.jsonl 2> $R/run_01_base.err
echo "exit $? $(date -Is)" >> $R/run_01_base.pid
