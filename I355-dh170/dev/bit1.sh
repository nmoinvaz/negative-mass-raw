#!/bin/bash
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
for v in base new; do
  s=$(date +%s)
  nice -n 19 ~/scratch355/target_$v/release/taylor_polar star > bit1_star_$v.out 2> bit1_star_$v.err
  echo "exit $? seconds $(( $(date +%s) - s ))" >> bit1_star_$v.err
done
echo done > bit1.done
