#!/bin/bash
# E3: the tail grown from 40/k in steps of 20/k, each solve from the one before, from the star at 3.9; arm a the base rule, arm b layout=1
R=$HOME/Source/negative-mass-raw/I233-dh610
BIN=$HOME/Source/negative-mass-i233-bin/taylor_radial.7f918bc.native
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/run_05_e3.pid
TA=$(seq -s, 40 20 280)
TB=$(seq -s, 40 20 340)
nice -n 19 $BIN resolve eps=-1 restart=$R/ckpt/ckpt_3.9.txt tails=$TA > $R/run_05_e3a.jsonl 2> $R/run_05_e3a.err
echo "exit a $? $(date -Is)" >> $R/run_05_e3.pid
nice -n 19 $BIN resolve eps=-1 layout=1 restart=$R/ckpt/ckpt_3.9.txt tails=$TB > $R/run_05_e3b.jsonl 2> $R/run_05_e3b.err
echo "exit b $? $(date -Is)" >> $R/run_05_e3.pid
