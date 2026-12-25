#!/bin/bash
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
start=$(date +%s)
nice -n 19 ~/scratch355/target_new/release/taylor_polar star verbose=1 zguess=0.5917159763313609 rnorm=67.65203419733598 rclass=84.29139483402705 omega=0.4328271212979357 eps=-1 lam=10240 mu=21845333.333333332 > a130.out 2> a130.err
echo "exit $? seconds $(( $(date +%s) - start ))" >> a130.err
