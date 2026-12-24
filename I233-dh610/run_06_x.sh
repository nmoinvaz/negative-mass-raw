#!/bin/bash
# X1 to X3: re-solves of 3.9 and of the stall star with layout=1 and the local-decay right condition; E1b and E2: steps from the stall star
R=$HOME/Source/negative-mass-raw/I233-dh610
C=$HOME/Source/negative-mass-i233-ckpt
BIN=$HOME/Source/negative-mass-i233-bin/taylor_radial.7f918bc.native
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/run_06_x.pid
nice -n 19 $BIN resolve eps=-1 layout=1 tailbc=1 restart=$R/ckpt/ckpt_3.9.txt tails=40 > $R/run_06_x1.jsonl 2> $R/run_06_x1.err
echo "exit x1 $? $(date -Is)" >> $R/run_06_x.pid
nice -n 19 $BIN resolve eps=-1 layout=1 tailbc=1 restart=$R/ckpt/stall.ckpt tails=40 > $R/run_06_x2.jsonl 2> $R/run_06_x2.err
echo "exit x2 $? $(date -Is)" >> $R/run_06_x.pid
nice -n 19 $BIN resolve eps=-1 layout=1 restart=$R/ckpt/stall.ckpt tails=100 > $R/run_06_x3.jsonl 2> $R/run_06_x3.err
echo "exit x3 $? $(date -Is)" >> $R/run_06_x.pid
mkdir -p $C/e1b $C/e2
timeout 600 nice -n 19 $BIN step eps=-1 layout=1 tailbc=1 restart=$R/ckpt/stall.ckpt alphas=3.9938 verbose=1 hmax=1e-4 dlnk=0.25 ckpt=$C/e1b ckpt_from=3.99 > $R/run_06_e1b.jsonl 2> $R/run_06_e1b.err
echo "exit e1b $? $(date -Is)" >> $R/run_06_x.pid
timeout 600 nice -n 19 $BIN step eps=-1 layout=0 tailbc=1 restart=$R/ckpt/stall.ckpt alphas=3.9938 verbose=1 hmax=1e-4 dlnk=0.25 ckpt=$C/e2 ckpt_from=3.99 > $R/run_06_e2.jsonl 2> $R/run_06_e2.err
echo "exit e2 $? $(date -Is)" >> $R/run_06_x.pid
