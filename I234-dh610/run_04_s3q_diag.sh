#!/bin/bash
# S3q diagnosis at eps = +1: the shooting's normalization radius r_norm moved (the BVP normalizes at its far node)
R=$HOME/Source/negative-mass-raw/I234-dh610
BIN=$HOME/Source/negative-mass-i234-bin/taylor_radial.197d08e.native
export RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1
W=$(command -v wait-arriba)
$W log -p '^exit queue' --timeout 600m $R/run_03_queue.pid > $R/run_04_wait.log 2>&1
run() { # name args...
  local name=$1; shift
  echo "start $name $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> $R/run_04_s3q_diag.pid
  nice -n 19 $BIN qdstar eps=1 omega=0.75 order=30 s3q=1 stol=1e-62 "$@" > $R/run_04_$name.jsonl 2> $R/run_04_$name.err
  echo "exit $name $? $(date -Is)" >> $R/run_04_s3q_diag.pid
}
run rnorm100 rnorm=100
run rnorm80 rnorm=80
run rnorm50 rnorm=50
run rnorm40 rnorm=40
echo "exit queue 0 $(date -Is)" >> $R/run_04_s3q_diag.pid
