#!/bin/bash
# E1 pilot: layout=1 from the stall star (alpha_c 3.99371291302), h = 1e-4 to 3.9938, stopped by its unit after 10 min
R=$HOME/Source/negative-mass-raw/I233-dh610
C=$HOME/Source/negative-mass-i233-ckpt
BIN=$HOME/Source/negative-mass-i233-bin/taylor_radial.7f918bc.native
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/run_04_e1_pilot.pid
timeout 600 nice -n 19 $BIN step eps=-1 layout=1 restart=$R/ckpt/stall.ckpt alphas=3.9938 verbose=1 hmax=1e-4 dlnk=0.25 ckpt=$C/e1 ckpt_from=3.99 > $R/run_04_e1_pilot.jsonl 2> $R/run_04_e1_pilot.err
echo "exit $? $(date -Is)" >> $R/run_04_e1_pilot.pid
