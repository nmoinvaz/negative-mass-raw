#!/bin/bash
# dev: default-path star solves at other zguess on base and new
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
for zg in 0.95 1.0; do
  for v in base new; do
    nice -n 19 ./target_$v/release/taylor_polar star zguess=$zg > bit2_${zg}_$v.out 2> bit2_${zg}_$v.err
    echo "exit $? zg=$zg $v" >> bit2.log
  done
done
echo "exit done" >> bit2.log
