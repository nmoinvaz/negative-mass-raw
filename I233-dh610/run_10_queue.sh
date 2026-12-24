#!/bin/bash
# C3: the gate_dskew mutation must make G3 refuse; S1, S2: the gated scans with G3 at one matching radius (A11)
R=$HOME/Source/negative-mass-raw/I233-dh610
C=$HOME/Source/negative-mass-i233-ckpt
BIN=$HOME/Source/negative-mass-i233-bin/taylor_radial.c5a10a4.native
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
O="eps=-1 layout=1 tailbc=1 hmax=0.05 dlnk=0.25"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/run_10_queue.pid
nice -n 19 $BIN step $O mutate=gate_dskew gate=star restart=$C/rows/ckpt_3.995.txt alphas=4.0 modes=4.0 verbose=1 > $R/run_10_c3.jsonl 2> $R/run_10_c3.err
echo "exit c3 $? $(date -Is)" >> $R/run_10_queue.pid
nice -n 19 $BIN step $O gate=star grid_lo=1 restart=$C/rows/ckpt_3.995.txt alphas=4.0,4.015 modes=4.0,4.015 verbose=1 > $R/run_10_s2.jsonl 2> $R/run_10_s2.err
echo "exit s2 $? $(date -Is)" >> $R/run_10_queue.pid
nice -n 19 $BIN step $O gate=star grid_lo=1 restart=$R/ckpt/ckpt_3.4.txt alphas=3.5,3.9 modes=3.5,3.9 verbose=1 > $R/run_10_s1.jsonl 2> $R/run_10_s1.err
echo "exit s1 $? $(date -Is)" >> $R/run_10_queue.pid
