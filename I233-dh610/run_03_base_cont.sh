#!/bin/bash
# the base run continued from the last checkpoint of run_01 (alpha_c 3.803313) with the build for the host CPU (target-cpu=native)
R=$HOME/Source/negative-mass-raw/I233-dh610
C=$HOME/Source/negative-mass-i233-ckpt/base
BIN=$HOME/Source/negative-mass-i233-bin/taylor_radial.7f918bc.native
T=3.9,4.0,4.015,4.017906
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/run_03_base_cont.pid
nice -n 19 $BIN step eps=-1 restart=$C/restart_3.803313.ckpt alphas=$T verbose=1 hmax=0.05 dlnk=0.25 ckpt=$C ckpt_from=3.4 > $R/run_03_base_cont.jsonl 2> $R/run_03_base_cont.err
echo "exit $? $(date -Is)" >> $R/run_03_base_cont.pid
