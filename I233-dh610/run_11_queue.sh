#!/bin/bash
# final binary: C4 the gate_dsign mutation (G3 part a must refuse), S2 and S1 the gated scans with the second layout's scans (alt=1), K4 and K4L
R=$HOME/Source/negative-mass-raw/I233-dh610
C=$HOME/Source/negative-mass-i233-ckpt
W=$HOME/Source/negative-mass-i233/phase2/radial
BIN=$HOME/Source/negative-mass-i233-bin/taylor_radial.b863c48.native
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
O="eps=-1 layout=1 tailbc=1 hmax=0.05 dlnk=0.25"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/run_11_queue.pid
nice -n 19 $BIN step $O mutate=gate_dsign gate=star restart=$C/rows/ckpt_3.995.txt alphas=4.0 modes=4.0 verbose=1 > $R/run_11_c4.jsonl 2> $R/run_11_c4.err
echo "exit c4 $? $(date -Is)" >> $R/run_11_queue.pid
nice -n 19 $BIN step $O gate=star grid_lo=1 alt=1 restart=$C/rows/ckpt_3.995.txt alphas=4.0,4.015 modes=4.0,4.015 verbose=1 > $R/run_11_s2.jsonl 2> $R/run_11_s2.err
echo "exit s2 $? $(date -Is)" >> $R/run_11_queue.pid
nice -n 19 $BIN step $O gate=star grid_lo=1 alt=1 restart=$R/ckpt/ckpt_3.4.txt alphas=3.5,3.9 modes=3.5,3.9 verbose=1 > $R/run_11_s1.jsonl 2> $R/run_11_s1.err
echo "exit s1 $? $(date -Is)" >> $R/run_11_queue.pid
cd $W && TR_NICE=19 TR_BIN=$BIN $HOME/Source/negative-mass-venv314/bin/python -I taylor_radial.py --raw=$R --ckpt=$C/rows --rows=$R/run_07_r1.jsonl --only=K4,K4L > $R/run_11_k4.log 2>&1
echo "exit k4 $? $(date -Is)" >> $R/run_11_queue.pid
