#!/bin/bash
# Stage 3: the box counts on the own stars (#528's counter, unchanged), at most 3 processes. Starts only after stage 2.
. "$(dirname "$0")/lib.sh"
grep -q "stage2 done" $HERE/logs/exits.txt || { echo "stage 2 not done"; exit 2; }
S3=logs/stage3; M=$HERE/data/real; Z=$HERE/data/zeros
B130=5e-5,1.5e-4,0.018,0.020; B110=9.4e-5,1.94e-4,0.0518,0.0538
E130=5e-5,1.5e-4,0.021,0.023; E110=9.4e-5,1.94e-4,0.0558,0.0578
cnt() { tag=$1; want=$2; star=$3; shift 3
  run $S3 $tag $want env I501_SNAP=$M/$star.npz $PY indep_polar501_count.py --case t10 "$@" --tag $tag --csv $HERE/$S3/$tag.csv; }
# the two trace counts first, in parallel with the phase counts (3 processes)
cnt T130_L50_N451_trace 0 own130 --N 451 --L 50 --box $B130 --expect 1 --trace &
cnt T110_L50_N451_trace 0 own110 --N 451 --L 50 --box $B110 --expect 1 --trace &
cnt K130_L60_N541 0 own130 --N 541 --L 60 --box $B130 --expect 1 --lucheck 24
cnt K130_L50_N451 0 own130 --N 451 --L 50 --box $B130 --expect 1 --lucheck 24
cnt K110_L50_N451 0 own110 --N 451 --L 50 --box $B110 --expect 1 --lucheck 24
cnt K110_L60_N541 0 own110 --N 541 --L 60 --box $B110 --expect 1 --lucheck 24
# controls: a box of the same size above each, expected to hold no zero
cnt E130_L50_N451 0 own130 --N 451 --L 50 --box $E130 --expect 0 --lucheck 24
cnt E110_L50_N451 0 own110 --N 451 --L 50 --box $E110 --expect 0 --lucheck 24
# the counter's orientation mutation must fail on the real box
cnt K130_L60_N541_orient 1 own130 --N 541 --L 60 --box $B130 --expect 1 --lucheck 24 --mutate orient
# C3: each zero of stage 2 lies in its box
cmpz() { tag=$1; want=$2; shift 2; run $S3 $tag $want $OWN cmp "$@"; }
cmpz C3_130_L60_N541 0 --mode box --a $Z/z130_L60_N541.json --box $B130 --id C3_130_L60_N541
cmpz C3_130_L50_N451 0 --mode box --a $Z/z130_L50_N451.json --box $B130 --id C3_130_L50_N451
cmpz C3_110_L50_N451 0 --mode box --a $Z/z110_L50_N451.json --box $B110 --id C3_110_L50_N451
cmpz C3_110_L60_N541 0 --mode box --a $Z/z110_L60_N541.json --box $B110 --id C3_110_L60_N541
wait
echo "stage3 done" >> $HERE/logs/exits.txt
