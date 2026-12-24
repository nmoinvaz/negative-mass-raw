#!/bin/bash
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
for m in anchor_step anchor_root late_off; do
  s=$(date +%s)
  nice -n 19 ~/scratch355/bin_dev3 star starlane=qd mutate=$m zguess=0.5917159763313609 rnorm=67.65203419733598 rclass=84.29139483402705 omega=0.4328271212979357 eps=-1 lam=10240 mu=21845333.333333332 > mut_$m.out 2> mut_$m.err
  echo "exit $? seconds $(( $(date +%s) - s ))" >> mut_$m.err
done
echo done > mut.done
