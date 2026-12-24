#!/bin/bash
# C1, C2: the mutations of the layout rule and the gate; R1: the rows to 4.017906; S1, S2: the gated scans
R=$HOME/Source/negative-mass-raw/I233-dh610
C=$HOME/Source/negative-mass-i233-ckpt
BIN=$HOME/Source/negative-mass-i233-bin/taylor_radial.7f918bc.native
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
O="eps=-1 layout=1 tailbc=1 hmax=0.05 dlnk=0.25"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/run_07_queue.pid
timeout 600 nice -n 19 $BIN step $O mutate=layout_off hmax=1e-4 restart=$R/ckpt/stall.ckpt alphas=3.9938 verbose=1 > $R/run_07_c1.jsonl 2> $R/run_07_c1.err
echo "exit c1 $? $(date -Is)" >> $R/run_07_queue.pid
nice -n 19 $BIN step $O mutate=gate_skew gate=star restart=$R/ckpt/ckpt_3.4.txt alphas=3.5 modes=3.5 verbose=1 > $R/run_07_c2.jsonl 2> $R/run_07_c2.err
echo "exit c2 $? $(date -Is)" >> $R/run_07_queue.pid
nice -n 19 $BIN step $O restart=$R/ckpt/stall.ckpt alphas=3.995,4.0,4.01,4.015,4.017906 verbose=1 ckpt=$C/rows ckpt_from=3.99 > $R/run_07_r1.jsonl 2> $R/run_07_r1.err
echo "exit r1 $? $(date -Is)" >> $R/run_07_queue.pid
nice -n 19 $BIN step $O gate=star grid_lo=1 restart=$R/ckpt/ckpt_3.4.txt alphas=3.5,3.9 modes=3.5,3.9 verbose=1 > $R/run_07_s1.jsonl 2> $R/run_07_s1.err
echo "exit s1 $? $(date -Is)" >> $R/run_07_queue.pid
nice -n 19 $BIN step $O gate=star grid_lo=1 restart=$C/rows/ckpt_3.995.txt alphas=4.0,4.015 modes=4.0,4.015 verbose=1 > $R/run_07_s2.jsonl 2> $R/run_07_s2.err
echo "exit s2 $? $(date -Is)" >> $R/run_07_queue.pid
