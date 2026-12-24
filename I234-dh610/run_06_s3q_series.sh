#!/bin/bash
# S3q: the rs and r_class series (A15) at eps = +1, after run_05
R=$HOME/Source/negative-mass-raw/I234-dh610
BIN=$HOME/Source/negative-mass-i234-bin/taylor_radial.197d08e.native
export RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1
$(command -v wait-arriba) log -p '^exit queue' --timeout 1200m $R/run_05_queue.pid > $R/run_06_wait.log 2>&1
run() { # name args...
  local name=$1; shift
  echo "start $name $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> $R/run_06_s3q_series.pid
  nice -n 19 $BIN qdstar eps=1 omega=0.75 order=30 s3q=1 stol=1e-62 "$@" > $R/run_06_$name.jsonl 2> $R/run_06_$name.err
  echo "exit $name $? $(date -Is)" >> $R/run_06_s3q_series.pid
}
run n100_rs1e-7 rnorm=100 rs=1e-7
run n100_rs3e-8 rnorm=100 rs=3e-8
run n100_rs3e-9 rnorm=100 rs=3e-9
run n100_rclass160 rnorm=100 rclass=160
run n100_rclass190 rnorm=100 rclass=190
run n60_rs1e-7 rnorm=60 rs=1e-7
run n60_rclass120 rnorm=60 rclass=120
echo "exit queue 0 $(date -Is)" >> $R/run_06_s3q_series.pid
