#!/bin/bash
# the stars of 5.6 at alpha_c = 2.0 and 3.0 (layout 0, #194's stage stepB ladder) with a checkpoint at each, for the eigen runs
# binary: built at 3623222 before its last edit (the eigR guard in eigen.rs); the step path is unchanged from main
R=$HOME/Source/negative-mass-raw/I234-dh610
BIN=$HOME/Source/negative-mass-i234-bin/taylor_radial.3623222.native.pre
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/run_01_ckpt.pid
nice -n 19 $BIN step eps=-1 omega=0.66 omega_to=0.45 dw=0.003 alphas=2.0,3.0 hmax=0.05 dlnk=0.25 verbose=1 ckpt=$R/ckpt > $R/run_01_ckpt.jsonl 2> $R/run_01_ckpt.err
echo "exit step $? $(date -Is)" >> $R/run_01_ckpt.pid
