#!/bin/bash
# S3q diagnosis at eps = -1, matched radius: r_norm 100 after run_04
R=$HOME/Source/negative-mass-raw/I234-dh610
BIN=$HOME/Source/negative-mass-i234-bin/taylor_radial.197d08e.native
export RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1
$(command -v wait-arriba) log -p '^exit queue' --timeout 900m $R/run_04_s3q_diag.pid > $R/run_04b_wait.log 2>&1
echo "start rnorm100_em $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> $R/run_04b_s3q_diag.pid
nice -n 19 $BIN qdstar eps=-1 omega=0.7603 order=30 s3q=1 stol=1e-62 rnorm=100 > $R/run_04b_rnorm100_em.jsonl 2> $R/run_04b_rnorm100_em.err
echo "exit rnorm100_em $? $(date -Is)" >> $R/run_04b_s3q_diag.pid
echo "exit queue 0 $(date -Is)" >> $R/run_04b_s3q_diag.pid
