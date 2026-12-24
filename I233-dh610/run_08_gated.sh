#!/bin/bash
# the gate with the D values of both stars printed (gate_d) at 3.5, 4.0 and 4.015, from the checkpoints of run 07
R=$HOME/Source/negative-mass-raw/I233-dh610
C=$HOME/Source/negative-mass-i233-ckpt
BIN=$HOME/Source/negative-mass-i233-bin/taylor_radial.8d60308.native
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
O="eps=-1 layout=1 tailbc=1 hmax=0.05 dlnk=0.25 gate=star"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/run_08_gated.pid
nice -n 19 $BIN step $O restart=$R/ckpt/ckpt_3.4.txt alphas=3.5 modes=3.5 verbose=1 > $R/run_08_g35.jsonl 2> $R/run_08_g35.err
echo "exit g35 $? $(date -Is)" >> $R/run_08_gated.pid
nice -n 19 $BIN step $O restart=$C/rows/ckpt_3.995.txt alphas=4.0 modes=4.0 verbose=1 > $R/run_08_g40.jsonl 2> $R/run_08_g40.err
echo "exit g40 $? $(date -Is)" >> $R/run_08_gated.pid
nice -n 19 $BIN step $O restart=$C/rows/ckpt_4.01.txt alphas=4.015 modes=4.015 verbose=1 > $R/run_08_g4015.jsonl 2> $R/run_08_g4015.err
echo "exit g4015 $? $(date -Is)" >> $R/run_08_gated.pid
