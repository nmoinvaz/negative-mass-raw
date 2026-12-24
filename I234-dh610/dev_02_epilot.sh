#!/bin/bash
# E pilot (12.7): one eigensolve at alpha_0 = 3.0 in dd from the stored double, then the crate's D root; stop at 90 min
R=$HOME/Source/negative-mass-raw/I234-dh610
BIN=$HOME/Source/negative-mass-i234-bin/taylor_radial.33ff4b6.native
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/dev_02_epilot.pid
timeout 5400 nice -n 19 $BIN eigen restart=$R/ckpt/ckpt_3.txt s0=1.868508754613376e-2 ntol=1e-28 iters=25 > $R/dev_02_epilot.jsonl 2> $R/dev_02_epilot.err
echo "exit eigen $? $(date -Is)" >> $R/dev_02_epilot.pid
