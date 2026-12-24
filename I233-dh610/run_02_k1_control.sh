#!/bin/bash
# K1 with the mutation ckpt_lo through the driver: must FAIL
R=$HOME/Source/negative-mass-raw/I233-dh610
cd $HOME/Source/negative-mass-i233/phase2/radial
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 TR_NICE=19 TR_BIN=$HOME/Source/negative-mass-i233-bin/taylor_radial.7f918bc.native
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/run_02_k1_control.pid
$HOME/Source/negative-mass-venv314/bin/python -I taylor_radial.py --raw=$R --only=K1 --mutate=ckpt_lo > $R/run_02_k1_control.log 2>&1
echo "exit $? $(date -Is)" >> $R/run_02_k1_control.pid
