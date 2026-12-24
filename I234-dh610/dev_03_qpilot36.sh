#!/bin/bash
# Q pilot, retry at order 36: order 56 overflows f64 at x = rs = 1e-8 (dev_01); stop at 60 min
R=$HOME/Source/negative-mass-raw/I234-dh610
BIN=$HOME/Source/negative-mass-i234-bin/taylor_radial.33ff4b6.native
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/dev_03_qpilot36.pid
timeout 3600 nice -n 19 $BIN qdstar eps=1 omega=0.9258444557595977278577 order=36 ptol=1e-62 ntol=1e-56 iters=8 tail=80 jac=chord verbose=1 > $R/dev_03_qpilot36.jsonl 2> $R/dev_03_qpilot36.err
echo "exit qdstar $? $(date -Is)" >> $R/dev_03_qpilot36.pid
