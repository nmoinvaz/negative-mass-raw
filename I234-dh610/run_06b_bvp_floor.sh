#!/bin/bash
# A18: the qd BVP star's own Z_c spread over its settings, then the A15 series
R=$HOME/Source/negative-mass-raw/I234-dh610
BIN=$HOME/Source/negative-mass-i234-bin/taylor_radial.197d08e.native
export RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1
$(command -v wait-arriba) log -p '^exit queue' --timeout 1200m $R/run_05_queue.pid > $R/run_06b_wait.log 2>&1
run() { # name args...
  local name=$1; shift
  echo "start $name $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> $R/run_06b_bvp_floor.pid
  nice -n 19 $BIN qdstar eps=1 omega=0.75 order=30 ptol=1e-62 "$@" > $R/run_06_bvp_$name.jsonl 2> $R/run_06_bvp_$name.err
  echo "exit $name $? $(date -Is)" >> $R/run_06b_bvp_floor.pid
}
run decl
run tail100 tail=100
run tail120 tail=120
run ntol60 ntol=1e-60 iters=16
run ptol58 ptol=1e-58
echo "exit queue 0 $(date -Is)" >> $R/run_06b_bvp_floor.pid
exec $R/run_06_s3q_series.sh
