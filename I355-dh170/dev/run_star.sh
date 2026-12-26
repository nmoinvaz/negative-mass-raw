#!/bin/bash
# run_star.sh TAG ZGUESS RNORM RCLASS OMEGA [extra args]
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
tag=$1; zg=$2; rn=$3; rc=$4; om=$5; shift 5
s=$(date +%s)
nice -n 19 ~/scratch355/bin_dev2 star starlane=qd verbose=1 zguess=$zg rnorm=$rn rclass=$rc omega=$om eps=-1 lam=10240 mu=21845333.333333332 "$@" > qs_$tag.out 2> qs_$tag.err
echo "exit $? seconds $(( $(date +%s) - s ))" >> qs_$tag.err
